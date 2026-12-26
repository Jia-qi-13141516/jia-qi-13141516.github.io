"""Read only the public profile as an anonymous visitor. No Feishu secrets."""
import json
import sys
from media import inspect_assets
from pathlib import Path
from playwright.sync_api import sync_playwright, Error

URL = 'https://rcn12o21on9d.feishu.cn/wiki/RwNCw7aJ8i55VgkVWjgcCtsRn0b'
SELECT = '.page-block-children .text-editor'
EXTRACT = r"""elements => elements.map(e => {
    const kind = [...e.closest('.block').classList].find(n=>n.startsWith('docx-'));
    const clean = s => s.replace(/[\u200b\ufeff]/g, '').trim();
    const text = clean(e.innerText);
    const roles = {};
    for(const span of e.querySelectorAll('span')) {
        const k = {'rgb(100, 37, 208)':'equal','rgb(222, 120, 2)':'undergraduate',
                   'rgb(46, 161, 33)':'graduate'}[getComputedStyle(span).color];
        if(k && !span.querySelector('span')) (roles[k] ||= []).push(clean(span.innerText));
    }
    const doi = [...e.querySelectorAll('a')].map(a=>a.href).find(u=>/^https?:\/\/(dx\.)?doi\.org\//i.test(u));
    return {kind, text, roles, doi};
}).filter(r=>r.text)"""


def read(browser, directory):
    ctx = browser.new_context(locale='zh-CN', viewport={'width': 1400, 'height': 12500},
                              accept_downloads=False, service_workers='block')
    try:
        page = ctx.new_page()
        page.goto(URL, wait_until='domcontentloaded', timeout=60000)
        page.wait_for_function("""selector=>[...document.querySelectorAll(selector)]
            .some(e=>e.innerText.includes('返回页首') && e.innerText.includes('GitHub'))""",
            arg=SELECT, timeout=55000)
        previous=None
        for _ in range(15):
            rows = page.locator(SELECT).evaluate_all(EXTRACT)
            if rows==previous and len(rows)>45:
                print('Anonymous read complete:',len(rows),'nonempty blocks')
                inspect_assets(page,directory)
                return rows
            previous=rows
            page.wait_for_timeout(1100)
        raise ValueError('Profile is incomplete or still changing')
    finally:
        ctx.close()


def fetch(directory):
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel='chrome',headless=True)
        for attempt in range(3):
            try:
                return read(browser,directory)
            except (Error,ValueError) as err:
                print('Read attempt',attempt+1,'failed:',type(err).__name__)
    raise SystemExit('Could not read the entire public profile. No files published.')


if __name__=='__main__':
    directory=Path(sys.argv[1])
    directory.mkdir()
    (directory/'rows.json').write_text(json.dumps(fetch(directory),ensure_ascii=False))
