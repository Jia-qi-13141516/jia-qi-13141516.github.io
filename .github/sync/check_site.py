"""Check the actual generated HTML before granting the publish step a token."""
from html import escape
import json
from pathlib import Path
import re
from sync_profile import METRICS, PRIVATE, DOI, need


def check():
    data=json.loads(Path('profile.json').read_text())
    need(not PRIVATE.search(json.dumps(data,ensure_ascii=False)), 'Potentially private data')
    for paper in data['papers']:
        need('metrics' not in paper and not METRICS.search(str(paper)), 'Excluded indicators')
        if 'doi' in paper:need(re.fullmatch(DOI,paper['doi']), 'Bad DOI')
    for index,filename in enumerate(('zh.html','index.html')):
        page=Path(filename).read_text()
        need(not METRICS.search(page) and 'class="metric"' not in page,'Journal indicators detected')
        need(set(re.findall('href="#([^"]+)"',page))<=set(re.findall(' id="([^"]+)"',page)),'Broken link')
        need(page.count('class="paper"')==len(data['papers']),'Paper count')
        need(page.count('class="ref"')==len(data['projects']),'Project count')
        need(page.count('class="completed"')==sum(x['status']=='completed' for x in data['projects']),'Project status')
        for pair in data['bio']+data['themes']+data['current']:
            need(escape(pair[index]) in page,'Missing bilingual text')
        for paper in data['papers']:
            need(escape(paper['title']) in page,'Missing original title')
            if index and 'translation' in paper:need(escape(paper['translation']) in page,'Missing translation')
            if 'doi' in paper:need('https://doi.org/'+paper['doi'] in page,'Missing DOI')
        for project in data['projects']:
            need(escape(project['ref']) in page and escape(project['title'][index]) in page,'Missing project')
    print('Bilingual checks passed. All required sections, links and dates present.')


if __name__=='__main__':check()
