"""Map the public Feishu CV into a bilingual profile without copying private blocks."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import sys
from translate import english

SECTIONS = ['个人简介','English profile','学术名片','工作经历','教育背景','期刊论文',
            '学术著作','科研项目','学生指导','获奖情况','学术兼职与社会兼职']
METRICS = re.compile(r'Journal\s+metrics|期刊信息（飞书资料）|影响系数|影响因子|Impact\s+Factor|CAS\s+(?:Tier|Zone)|中科院\s*(?:分区|[一二三四1-4]\s*区)|\b(?:SSCI|SCIE?|JCR)\s*(?:Q[1-4]|[一二三四1-4]区)|\b(?:JIF|IF)\s*[:：=]?\s*\d',re.I)
PRIVATE = re.compile(r'请勿公开|仅供内部|内部资料|不公开|未公开|待核实|暂不发布|草稿|身份证号|会员编号|密钥|密码|保密|(?<!\d)1[3-9]\d{9}(?!\d)|\d{17}[0-9Xx]|\b(?:private|confidential|draft)\b', re.I)
DATE=r'\d{4}(?:\.(?:0[1-9]|1[0-2]))?'
RANGE=rf'({DATE})\s*(?:[-–—~至]\s*)?({DATE}|至今)'
DOI=r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+'
HAN=re.compile('[一-鿿]')


def need(condition, message):
    if not condition: raise ValueError(message)


def parse(pattern, source, what):
    m=re.fullmatch(pattern,source,flags=re.S)
    need(m,'Unrecognized '+what+' record. Check the public template.')
    return m.groups()


def zh_compact(text):
    return re.sub(r'\s+','',text).replace('（','(').replace('）',')').replace('–','-')


def source_sections(rows):
    sections={}
    current=None
    need('延安大学' in rows[0]['text'] and '返回页首' in rows[-1]['text'],'Missing page boundaries')
    for row in rows[1:-1]:
        if row['kind']=='docx-heading2-block':
            current=row['text']
            need(current in SECTIONS and current not in sections,'New or repeated section')
            sections[current]=[]
        elif current:
            need(not PRIVATE.search(row['text']), 'Check potentially non-public content')
            sections[current].append(row)
    need(set(sections)==set(SECTIONS) and all(sections.values()),'Missing profile sections')
    return sections


class Editor:
    def __init__(self,old,translate):
        self.old=old
        self.data=deepcopy(old)
        self.translate=translate
        self.lexicon={}
        def learn(items):
            if isinstance(items,dict):
                for item in items.values():learn(item)
            elif isinstance(items,list):
                if len(items)==2 and all(isinstance(x,str) for x in items) and HAN.search(items[0]):
                    self.lexicon[items[0]]=items[1]
                else:
                    for item in items:learn(item)
        learn({k:v for k,v in old.items() if k not in ('papers','studentAuthors')})
        for p in old['papers']:
            if 'translation' in p:self.lexicon[p['title']]=p['translation']
            if 'note' in p:learn(p['note'])

    def pair(self,text):
        text=text.strip()
        need(text and len(text)<2500 and not PRIVATE.search(text),'Invalid public text')
        if text not in self.lexicon:
            self.lexicon[text]=self.translate(text) if HAN.search(text) else text
        return [text,self.lexicon[text]]

    def bio(self,zh,en):
        previous=self.old['bio']
        prior=self.old.get('sourceEnglish',[])
        signatures=[hashlib.sha256(t.encode()).hexdigest()[:20] for t in en]
        self.data['sourceEnglish']=signatures
        if not prior:
            need(zh==[v[0] for v in previous] and en==[v[1] for v in previous],'Bootstrap biography mismatch')
            return
        if prior==signatures:
            self.data['bio']=[self.pair(z) for z in zh]
            return
        need(len(zh)==len(en),'English and Chinese bios have different paragraph counts')
        pairs=[]
        for z,e,signature in zip(zh,en,signatures):
            pairs.append(self.pair(z) if signature in prior else [z,e])
        self.data['bio']=pairs

    def card(self,rows):
        fields={}
        key=None
        for text in rows:
            for line in text.splitlines():
                if not line.strip():continue
                match=re.match(r'^(研究方向|研究主题|当前研究|联络方式|其他说明)[：:]\s*(.*)',line)
                if match:
                    key,line=match.groups()
                    fields[key]=[]
                if line.strip():fields[key].append(line.strip())
        d=self.data
        d['interests']=self.pair('，'.join(fields['研究方向']))
        d['themes']=[self.pair(t) for t in fields['研究主题']]
        d['current']=[self.pair(t) for t in fields['当前研究']]
        d['email'],office=fields['联络方式']
        need(re.fullmatch(r'[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+\.[A-Za-z]+',d['email']),'Unexpected contact format')
        d['office']=self.pair(office)
        d['invitation']=self.pair(''.join(fields['其他说明']))

    def experience(self,rows,education=False):
        key='education' if education else 'positions'
        entries=[]
        for row in rows:
            start,end,org,role=parse(RANGE+r'\s+(\S+)\s+(.+)',row,key)
            if education:
                role=re.sub(r'\s+','',role)
                role=role.replace('学部应用','学部，应用').replace('学院经济','学院，经济')
                if role=='心理学部，应用心理硕士' and '心理测量方向' in self.data['bio'][0][0]:
                    role+='（心理测量方向）'
            pair=[self.pair(role),self.pair(org)]
            entries.append([start,None if end=='至今' else end,*(pair[::-1] if education else pair)])
        self.data[key]=entries

    def publications(self,rows):
        papers=[]
        students={'undergraduate':[],'graduate':[]}
        legend=next((r['roles'] for r in rows if r['text'].startswith('橙色字体表示')), {})
        need(all(legend.get(k) for k in ('undergraduate','graduate','equal')), 'Author colors unavailable')
        year=None
        for row in rows:
            text=row['text']
            if text.startswith('橙色字体表示'):continue
            if re.fullmatch(r'\d{4}',text):
                year=int(text)
                continue
            text=re.sub(r'\s*[（(][^()（）]*[)）]\s*$',lambda m:'' if METRICS.search(m[0]) else m[0],text)
            need(not METRICS.search(text),'Unrecognized journal information. Check citation format.')
            authors,y,rest=parse(r'(.+?)\s*[（(](\d{4})[)）][.。]?\s*(.+)',text,'article')
            need(year==int(y),'Article year mismatch')
            doi=re.search(DOI,text) or re.search(DOI,row.get('doi') or '')
            rest=re.split(r'\s*(?:https?://(?:dx\.)?doi\.org/|doi\s*[:：])',rest,flags=re.I)[0].strip()
            title,journal,details=parse(r'(.+?)[.。]\s*([^.,，。]+)[,，]\s*(.+)',rest,'citation')
            title=title.strip()
            journal=journal.strip().replace('(','（').replace(')','）') if HAN.search(journal) else journal.strip()
            info=re.split(r'[.。]\s*(?=[(（一-鿿A-Z])',details,maxsplit=1)
            detail=info[0].strip(' .。').replace('-','–')
            detail=re.sub(r'[,，]\s*',', ',detail)
            prior=next((p for p in self.old['papers'] if p['title']==title),{})
            if HAN.search(authors):
                names=[a.strip(' .') for a in re.split(r'[,，、&]',authors) if a.strip()]
            else:
                names=[a.strip() for a in re.split(r',\s*(?:&\s*)?(?=[A-Z][^,]*,\s*[A-Z]\.)|\s+&\s+',authors) if a.strip()]
                need(all(re.fullmatch(r"[^,]+,\s*(?:[A-Za-z-]+\.\s*)+[†*]*",n) for n in names),'Unknown author format')
            roles={k:zh_compact(''.join(v)) for k,v in row['roles'].items()}
            for i,a in enumerate(names):
                name=a.rstrip('†*')
                if zh_compact(name) in roles.get('equal',''):
                    names[i]=name+'†'+('*' if '*' in a else '')
                for k,v in students.items():
                    if zh_compact(name) in roles.get(k,'') and name not in v:v.append(name)
            need(names and all(names),'No authors')
            paper=dict(year=year,title=title,authors=names,journal=journal,detail=detail)
            if HAN.search(title):paper['translation']=self.pair(title)[1]
            matches=[p for p in self.old['papers'] if p['year']==year and p['journal']==journal and
                     p['detail']==detail and p['authors']==names]
            if not prior and len(matches)==1:
                prior=matches[0]
            if doi:paper['doi']=doi.group(0).rstrip('.')
            elif prior.get('doi') and prior['doi'].startswith('10.13342/'):paper['doi']=prior['doi']
            if len(info)>1:
                note=info[1].strip(' （）().。').removeprefix('该论文')
                note=re.sub(r'知网(\d{4})年(\d+)-(\d+)月高',r'知网 \1 年 \2–\3 月高',note)
                paper['note']=self.pair(note)
            papers.append(paper)
        need(len(set(p['title'] for p in papers))==len(papers),'Duplicate article')
        for level in students:
            if self.old['studentAuthors'].get(level) and not students[level]:
                raise ValueError('Student author colors disappeared')
        if any('†' in a for p in self.old['papers'] for a in p['authors']):
            need(any('†' in a for p in papers for a in p['authors']), 'Co-first author markers disappeared')
        self.data['papers']=papers
        self.data['studentAuthors']=students

    def books(self,rows):
        books=[]
        for row in rows:
            names,title,pub,y,m=parse(r'(.+?)[.。]\s*《(.+)》[,，]\s*(.+?)[,，]\s*(\d{4})\s*[（(](\d+)月[）)][.。]?',row,'book')
            desc=names.replace(',','、').replace('(主编)、',' 主编，').replace('(副主编)','副主编').replace('， ','，').strip()
            desc+=('，' if '论文' in pub else '。')+pub+'。'
            books.append([f'{y}.{int(m):02d}',self.pair(title),self.pair(desc)])
        self.data['books']=books

    def projects(self,rows):
        projects=[]
        state=None
        for row in rows:
            if row in ('在研项目','已结项项目'):
                state='active' if row=='在研项目' else 'completed'
                continue
            start,end,rest=parse(RANGE+r'[，,]\s*(.+)',row,'project period')
            first,second,role,stamp=[v.strip() for v in rest.split('，')]
            label,code=parse(r'(.+)[（(]([^()（）]+)[）)]',first,'project ID')
            if '基地管理中心' in second:
                title,funder=label,second
            else:
                title,funder=second,label
            need(state and (state=='active')==(stamp=='在研'),'Project status conflict')
            obj=dict(start=start,end=end,ref=code,title=self.pair(title),funder=self.pair(funder),
                     role=self.pair(role),status=state)
            if state=='completed':
                need(re.fullmatch(rf'(?:{DATE}\s*(?:结项|结题)(?:[（(]评定[^)）]+[)）])?|已(?:结项|结题)(?:[（(]项目止月\s*{DATE}[)）])?)',stamp),'Missing project status')
                dates=re.findall(DATE,stamp)
                need(len(dates)<=1,'Multiple completion dates')
                if dates and '项目止月' not in stamp:
                    obj['completed']=dates[0]
                else:
                    need(not dates or dates[0]==end,'Project end date conflict')
                    obj['usePeriodEnd']=True
                rating=re.search(r'[（(](评定[^）)]+)[）)]',stamp)
                if rating:obj['assessment']=self.pair(rating[1])
                prev=next((p for p in self.old['projects'] if p['ref']==code),{})
                if prev.get('notice') and prev.get('completed')==obj.get('completed'):
                    obj['notice']=prev['notice']
            projects.append(obj)
        self.data['projects']=projects

    def mentoring(self,rows):
        teams=[]
        level=None
        for row in rows:
            if row in ('本科生科研创新项目','研究生科研创新项目'):
                level='undergraduate' if row.startswith('本科') else 'graduate'
                continue
            event,y,award,students=parse(r'(.+)，(\d{4})年，(.+?)指导教师，学生[：:]\s*(.+)',row,'mentoring')
            need(level,'Unknown mentoring group')
            teams.append(dict(level=level,year=int(y),event=self.pair(event),award=self.pair(award),
                              students=[n.strip() for n in re.split(r'[、,，]',students)]))
        self.data['mentoring']=teams

    def honors(self,rows):
        awards=[]
        for row in rows:
            date,title,org=parse(rf'({DATE})[：:](.+)，([^，]+)',row,'award')
            awards.append([date,self.pair(title),self.pair(org)])
        self.data['awards']=sorted(awards,key=lambda a:a[0],reverse=True)

    def service(self,rows):
        entries=[]
        for row in rows:
            row=row.replace('工作室-“延河心语“','工作室“延河心语”')
            org,role,start,end=parse(rf'(.+?)(?:，| (?=审稿人))([^，]+)，({DATE})(?:[-–—]?({DATE}|至今))?',row,'service')
            entries.append([start,None if end=='至今' else end or start,self.pair(org),self.pair(role)])
        self.data['service']=entries

    def apply(self,rows):
        groups=source_sections(rows)
        texts=[[item['text'] for item in groups[k]] for k in SECTIONS]
        unit,position=parse(r'(.+?)\s*·\s*(.+)',rows[0]['text'].splitlines()[0],'appointment')
        self.data['unit']=self.pair(unit)
        self.data['position']=self.pair(position)
        self.bio(*texts[:2])
        self.card(texts[2])
        self.experience(texts[3])
        self.experience(texts[4],True)
        self.publications(groups['期刊论文'])
        self.books(texts[6])
        self.projects(texts[7])
        self.mentoring(texts[8])
        self.honors(texts[9])
        self.service(texts[10])
        for name in ['bio','themes','current','positions','education','papers','books','projects','mentoring','awards','service']:
            count=len(self.data[name])
            need(count and count>=len(self.old[name])-max(1,len(self.old[name])//4),'Large deletion in '+name)
        return self.data


if __name__=='__main__':
    file=Path('profile.json')
    before=json.loads(file.read_text())
    try:
        after=Editor(before,english).apply(json.loads(Path(sys.argv[1]).read_text()))
    except Exception as err:
        # Do not echo source material or credentials into public Actions logs.
        import traceback
        print('Profile mapping stopped:',type(err).__name__, 'at line',traceback.extract_tb(err.__traceback__)[-2].lineno)
        sys.exit(1)
    if 'sourceEnglish' not in before:
        changed=[k for k in before if before[k]!=after.get(k)]
        need(not changed,'First sync differs in '+', '.join(changed))
        print('First sync matches the reviewed bilingual profile in all fields.')
    if after!=before:
        file.write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
    print('Mapped:',len(after['papers']),'papers,',len(after['projects']),'projects')
