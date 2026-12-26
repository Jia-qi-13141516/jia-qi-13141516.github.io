"""Generate both public profiles from profile.json. Python 3.9+, standard library."""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))
URL = 'https://jia-qi-13141516.github.io/'
ORCID = 'https://orcid.org/0000-0002-6709-588X'
GITHUB = 'https://github.com/Jia-qi-13141516'
FEISHU = 'https://rcn12o21on9d.feishu.cn/wiki/RwNCw7aJ8i55VgkVWjgcCtsRn0b'
ICON = {
    'out': 'M4 16 16 4M5 4h11v11',
    'up': 'M10 18V2m-7 7 7-7 7 7',
    'down': 'm5 8 5 5 5-5',
    'mail': 'M1.5 4h17v12h-17z M2 5l8 6 8-6',
    'menu': 'M1 6H19M1 14H19',
    'close': 'M3 3l14 14M3 17 17 3'
}
SECTIONS = {
    'about': ['个人简介', 'Profile'], 'research':['学术名片','Research interests'],
    'experience':['工作经历','Appointments'], 'education':['教育背景','Education'],
    'publications':['期刊论文','Journal articles'], 'books':['学术著作','Book & thesis'],
    'projects':['科研项目','Research projects'], 'mentoring':['学生指导','Mentoring'],
    'awards':['获奖情况','Honors & awards'], 'service':['学术与社会兼职','Academic & public service'],
    'contact':['联系与合作','Contact'], 'news':['当前研究','Current research']
}


def icon(key):
    return f'<svg class="ico {key}" aria-hidden="true" viewBox="0 0 20 20"><path d="{ICON[key]}"/></svg>'


def link(label, href):
    return f'<a href="{escape(href)}">{escape(label)}{icon("out")}</a>'


def validate():
    for paper in DATA['papers']:
        allowed = {'title', 'translation', 'year', 'authors', 'journal', 'detail', 'doi', 'note'}
        if set(paper) - allowed:
            raise ValueError(f"Unexpected article fields for {paper['title']}")
    projects = DATA['projects']
    refs = {p['ref'] for p in projects}
    if len(refs) != len(projects):
        raise ValueError('Duplicate project identifier')
    for item in projects:
        status = item['status']
        dates = int('completed' in item) + int(item.get('usePeriodEnd', False))
        if status not in ('active', 'completed') or dates != int(status == 'completed'):
            raise ValueError(f"Inconsistent project status for {item['ref']}")
        for field in ('start', 'end', 'completed'):
            if field in item and not re.fullmatch(r'\d{4}(?:\.(?:0[1-9]|1[0-2]))?', item[field]):
                raise ValueError(f"Invalid {field} for {item['ref']}")
        if item['start'] > item['end'] or item.get('completed', item['end']) < item['start']:
            raise ValueError(f"Dates out of order for {item['ref']}")


def render(zh):
    data = DATA
    def local(pair):
        return escape(pair[0 if zh else 1])
    def tr(cn,en):
        return local([cn,en])
    def label(key):
        return local(SECTIONS[key])
    def anchor(key, short=None):
        return f'<a href="#{key}">{short or label(key)}</a>'
    def date(d):
        if not d:
            return tr('至今','Present')
        if zh or '.' not in d:
            return d
        year, month = d.split('.')
        return 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(month)-1]+' '+year
    def period(a,b):
        return date(a) if a==b else f'{date(a)} – {date(b)}'
    def section(key, content, side='', extra=''):
        return f"""
<section id="{key}" class="chapter {extra}" aria-labelledby="{key}-title">
  <div class="margin"><h2 id="{key}-title">{label(key)}</h2>{side}</div>
  <div class="content">{content}</div>
</section>"""
    def row(when,title,description,extra=''):
        return f'<article class="entry"><div class="date">{when}</div><div><h3>{title}</h3>{extra}<p>{description}</p></div></article>\n'
    def menu(group, keys):
        return f'<details class="dropdown"><summary>{group}{icon("down")}</summary><div>{"".join(anchor(k) for k in keys)}</div></details>'
    def filters(key, values):
        options=[('all',tr('全部','All'))]+values
        return f'<div hidden class="filters" role="group" aria-label="{label(key)}" data-filter="{key}">' + ''.join(
            f'<button type="button" data-option="{value}" aria-pressed="{str(value=="all").lower()}">{text}</button>'
            for value,text in options)+'</div>'

    lang='zh-CN' if zh else 'en'
    alternate='index.html' if zh else 'zh.html'
    canonical=URL+('zh.html' if zh else '')
    name=local(data['name'])
    other=escape(data['name'][1 if zh else 0])
    mail=escape(data['email'])
    page_title=name+' | '+local(data['unit'])
    description=(name+'，'+local(data['unit'])+local(data['position'])+'。研究方向包括'+local(data['interests']).rstrip('。')+'。'
                 if zh else name+' · '+local(data['position'])+', '+local(data['unit'])+'. '+local(data['interests']).rstrip('.')+'.')
    language=f'<a class="language" href="{alternate}" hreflang="{("en" if zh else "zh-CN")}" lang="{("en" if zh else "zh-CN")}" aria-label="{tr("English version","中文版")}">{tr("EN","中文")}</a>'
    nav=(menu(tr('个人资料','Profile'),['about','experience','education'])
          +anchor('research',tr('研究方向','Research'))
          +menu(tr('学术成果','Publications'),['publications','books'])
          +anchor('projects',tr('科研项目','Projects'))
          +menu(tr('指导与服务','Mentoring & service'),['mentoring','awards','service'])
          +anchor('contact',tr('联系','Contact')))
    identity=f'<a class="identity" href="#top"><img src="favicon.svg" width="46" height="36" alt=""/>{tr("延安大学","Yan’an University")}</a>'
    head=f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page_title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#faf9f4">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{URL}">
<link rel="alternate" hreflang="zh-CN" href="{URL}zh.html">
<link rel="alternate" hreflang="x-default" href="{URL}">
<meta property="og:title" content="{page_title}">
<meta property="og:image" content="{URL}portrait.jpg">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<link rel="icon" href="favicon.svg?v=20261226" type="image/svg+xml">
<link rel="preload" href="assets/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/song.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css?v=20261226b">
<script src="assets/site.js?v=20261226" defer></script>
</head>
<body id="top">
<a href="#main" class="skip">{tr('跳至正文','Skip to main content')}</a>
<header><div class="wrap mast">{identity}
  <nav id="nav" aria-label="{tr('主页导航','Main')}">{nav}</nav>
  {language}
  <button id="toggle" aria-expanded="false" aria-controls="nav" aria-label="{tr('导航菜单','Navigation menu')}">{icon("menu")}{icon("close")}</button>
</div></header>
<main id="main">
<div class="cover"><div class="wrap spread">
  <div class="byline">
    <h1>{name}<span lang="{('en' if zh else 'zh-CN')}">{other}</span></h1>
    <p class="position">{local(data['position'])}<span class="sep">·</span>{local(data['unit'])}</p>
    <div class="outlets"><a href="mailto:{mail}">{icon('mail')}{tr('邮件联系','Email')}</a>{link('ORCID',ORCID)}{link('GitHub',GITHUB)}{link(tr('飞书主页','Feishu'),FEISHU)}</div>
  </div>
  <figure><img src="portrait.jpg?v=20261226" alt="{name}" width="900" height="1200" fetchpriority="high"></figure>
</div></div>
<div class="wrap body">
"""
    bio=''.join(f'<p>{local(p)}</p>' for p in data['bio'])
    parts=[section('about',bio,extra='bio')]
    def points(items):
        return '<ul>'+''.join(f'<li>{local(item)}</li>' for item in items)+'</ul>'
    topics=f'<p>{local(data["interests"])}</p><div class="topics"><div><h3>{tr("研究主题","Research themes")}</h3>{points(data["themes"])}</div><div id="news"><h3>{label("news")}</h3>{points(data["current"])}</div></div>'
    parts.append(section('research',topics))
    for k,source in [('experience','positions'),('education','education')]:
        parts.append(section(k,''.join(row(period(start,end),local(n),local(u)) for start,end,n,u in data[source])))

    def author(a):
        s=a.rstrip('*†')
        level=next((k for k,v in data['studentAuthors'].items() if s in v),'')
        value=escape(s)
        if s in ('郭家奇','Guo, J.'):
            value='<strong>'+value+'</strong>'
        if level:
            value=f'<span class="{level}">{value}</span>'
        if '†' in a:
            value=f'<span class="equal">{value}<sup>†</sup></span>'
        if '*' in a:
            value+='<sup>*</sup>'
        return value
    def paper(p):
        original=escape(p['title'])
        foreign='translation' in p and not zh
        display=p['translation'] if foreign else p['title']
        title=link(display,'https://doi.org/'+p['doi']) if 'doi' in p else escape(display)
        title_lang='zh-CN' if zh and 'translation' in p else 'en'
        authors=[author(a) for a in p['authors']]
        by=', '.join(authors[:-1])+(' &amp; ' if len(authors)>1 else '')+authors[-1]
        sub=f'<p class="original" lang="zh-CN">{original}</p>' if foreign else ''
        pub=f'<cite>{escape(p["journal"])}</cite> · {p["year"]} · {escape(p["detail"])}'
        if 'note' in p:pub+=' · '+local(p['note'])
        tail=''
        if 'doi' in p:
            tail=f'<a class="doi" href="https://doi.org/{p["doi"]}">DOI {p["doi"]}</a>'
        return f'<article class="paper"><h3 lang="{title_lang}">{title}</h3>{sub}<p class="authors">{by}</p><p class="citation">{pub}</p>{tail}</article>\n'

    years=sorted({p['year'] for p in data['papers']},reverse=True)
    key=f"""<div class="legend">
    <span><b>*</b> {tr('通讯作者','Corresponding author')}</span><span class="equal"><b>†</b> {tr('共同第一作者','Co-first author')}</span>
    <span class="undergraduate">{tr('本科生','Undergraduate')}</span><span class="graduate">{tr('研究生','Graduate student')}</span>
    </div>"""
    articles=filters('publications',[(year,year) for year in years])
    if not zh:articles+='<p class="translation">English translations of Chinese titles appear above the originals.</p>'
    for year in years:
        entries=''.join(paper(p) for p in data['papers'] if p['year']==year)
        articles+=f'<div class="group" data-set="{year}"><h3 class="period">{year}</h3>{entries}</div>'
    parts.append(section('publications',articles,key))
    books=''
    for when,title,desc in data['books']:
        original=f'<p class="original" lang="zh-CN">{escape(title[0])}</p>' if not zh else ''
        books+=row(date(when),local(title),local(desc),original)
    parts.append(section('books',books))
    states=[('active',tr('在研','Ongoing')),('completed',tr('已结项','Completed'))]
    proj=filters('projects',states)
    for state,caption in states:
        records=[p for p in data['projects'] if p['status']==state]
        proj+=f'<div class="group" data-set="{state}"><h3 class="period">{caption} <small>{len(records)}</small></h3>'
        for p in records:
            role=local(p['role'])
            if 'assessment' in p:role+=' · '+local(p['assessment'])
            meta=f'{local(p["funder"])} · <span class="ref">{escape(p["ref"])}</span>'
            if 'completed' in p:
                stamp=tr('结项于 ','Completed ')+date(p['completed'])
                if 'notice' in p:
                    stamp=link(stamp,p['notice'])
                meta+=f'<span class="completed">{stamp}</span>'
            elif p.get('usePeriodEnd'):
                stamp=tr(f"已结项（项目止月 {date(p['end'])}）", f"Completed (project end date {date(p['end'])})")
                meta+=f'<span class="completed">{stamp}</span>'
            proj+=row(period(p['start'],p['end'])+f'<span>{role}</span>',local(p['title']),meta)
        proj+='</div>'
    parts.append(section('projects',proj))
    mentor=''
    for level,caption in [('undergraduate',tr('本科生科研创新项目','Undergraduate teams')),('graduate',tr('研究生科研创新项目','Graduate teams'))]:
        mentor+=f'<div class="group"><h3 class="period">{caption}</h3>'
        for record in data['mentoring']:
            if record['level']!=level:continue
            students=tr('、',', ').join(map(escape,record['students']))
            mentor+=row(str(record['year']),local(record['event']),students,f'<p class="award">{local(record["award"])}</p>')
        mentor+='</div>'
    parts.append(section('mentoring',mentor))
    parts.append(section('awards',''.join(row(date(d),local(title),local(org)) for d,title,org in data['awards'])))
    parts.append(section('service',''.join(row(period(start,end),local(org),local(role)) for start,end,org,role in data['service'])))
    parts.append(section('contact',f'<p>{local(data["invitation"])}</p><a class="email" href="mailto:{mail}">{mail}{icon("out")}</a><p>{local(data["office"])}</p>'))
    return head+''.join(parts)+f"""
</div></main>
<footer><div class="wrap"><span>© {name}</span><div>{link('ORCID',ORCID)}{link('GitHub',GITHUB)}{link(tr('飞书主页','Feishu'),FEISHU)}</div><a href="#top">{tr('返回顶部','Back to top')}{icon("up")}</a></div></footer>
</body></html>
"""


if __name__=='__main__':
    validate()
    for zh, file in [(False,'index.html'),(True,'zh.html')]:
        html=render(zh)
        ids=re.findall(' id="([^"]+)"',html)
        assert len(ids)==len(set(ids))
        assert set(re.findall('href="#([^"]+)"',html))<=set(ids)
        assert set(SECTIONS)<=set(ids)
        (ROOT/file).write_text(html,encoding='utf-8')
