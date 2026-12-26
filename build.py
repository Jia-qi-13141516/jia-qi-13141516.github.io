from pathlib import Path
from html import escape as e
root=Path(__file__).parent
source='https://rcn12o21on9d.feishu.cn/wiki/RwNCw7aJ8i55VgkVWjgcCtsRn0b'
css='''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:35px}body{margin:0;background:#fcfaf7;color:#30352f;font-family:Georgia,"Times New Roman","Songti SC",serif;font-size:16px;line-height:1.75}a{color:inherit;text-decoration-color:#9aa79c;text-underline-offset:4px}a:hover{color:#476a53}a:focus-visible,summary:focus-visible{outline:2px solid #476a53;outline-offset:5px}.page{max-width:1120px;margin:auto;padding:76px 48px 35px;display:grid;grid-template-columns:260px minmax(0,1fr);gap:95px}.profile{position:sticky;top:45px;align-self:start}.portrait{display:block;width:205px;height:273px;object-fit:cover;border-radius:5px}h1{font-weight:400;font-size:38px;line-height:1.2;margin:28px 0 6px}.chinese{font-size:19px;letter-spacing:.16em;color:#687268;margin:0 0 18px}.role,.links,nav,.meta,.eyebrow,footer,.lang,.note,.year,summary{font-family:Arial,"PingFang SC","Microsoft YaHei",sans-serif}.role{font-size:12px;letter-spacing:.05em;text-transform:uppercase;line-height:1.8;color:#697168}.links{display:grid;gap:8px;font-size:13px;margin-top:22px}.links a{text-decoration:none}.links a:before{content:'↗';display:inline-block;width:23px;color:#71816f}nav{border-top:1px solid #dedfd6;margin-top:25px;padding-top:16px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 10px}
nav a{text-decoration:none;display:flex;align-items:center;min-height:29px;font-size:13px}
.invitation a{white-space:nowrap}
nav a:hover,nav a:focus-visible,.links a:hover{text-decoration:underline}
@media(min-width:621px){.profile{top:min(40px,100vh - 810px)}}
@media(min-width:621px) and (max-height:875px){
 .page{padding-top:44px}
 .profile{top:min(24px,100vh - 666px)}
 .portrait{width:159px;height:212px}
 h1{margin:18px 0 2px;font-size:34px}
 .chinese{margin-bottom:10px}
 .links{gap:4px;margin-top:13px}
 nav{margin-top:16px;padding-top:12px}
}
@media(max-width:620px){nav a{min-height:37px}.links a{padding:5px 0}}
section:target h2{color:#345b45;border-color:#708a74}
.lang{display:flex;justify-content:flex-end;gap:11px;font-size:12px;margin-bottom:32px}.lang [aria-current]{color:#2e583f;text-decoration:none;font-weight:700}.eyebrow{color:#546b56;font-size:12px;letter-spacing:.18em;text-transform:uppercase;margin:0 0 15px}.intro p{margin:0 0 17px}.intro .lead{font-size:23px;line-height:1.5;margin-bottom:24px}.invitation{border-left:2px solid #899b80;padding-left:18px;color:#54634f;font-size:15px;margin-top:25px!important}section{margin-bottom:53px}h2{font-size:17px;font-weight:400;letter-spacing:.1em;text-transform:uppercase;margin:0 0 25px;padding-bottom:12px;border-bottom:1px solid #dedfd6}h3{font-size:18px;font-weight:400;line-height:1.45;margin:6px 0 8px}.row{display:grid;grid-template-columns:93px minmax(0,1fr);gap:17px;margin:0 0 23px}.year{font-size:12px;color:#596656;padding-top:4px}.row p{margin:0;font-size:14px}.meta{font-size:12px;color:#52684f;letter-spacing:.035em;line-height:1.6}.publication{margin-bottom:28px}.authors{font-size:14px;color:#596256;margin:0 0 8px}.paper-link{font:11px Arial,sans-serif;letter-spacing:.09em;text-decoration:none;border-bottom:1px solid #a4b09c;padding-bottom:3px}.note{font-size:12px;color:#596256;margin:-12px 0 25px}.topic{margin-bottom:20px}.topic h3{font-size:17px}.topic p{font-size:14px;margin:0;color:#656e61}.small-list{padding-left:18px;font-size:14px}.small-list li{margin-bottom:12px}summary{cursor:pointer;font-size:12px;color:#4f6d50;padding:9px 0}details[open] summary{margin-bottom:18px}footer{font-size:12px;color:#5e695a;border-top:1px solid #dedfd6;padding-top:18px;display:flex;justify-content:space-between;gap:15px}.skip{position:absolute;top:-100px}.skip:focus{top:10px;left:10px;background:white;padding:8px}.lang a{min-height:30px;display:inline-flex;align-items:center}@media(min-width:1500px){.page{padding-top:100px}}@media(max-width:800px){.page{grid-template-columns:210px minmax(0,1fr);gap:40px;padding:45px 28px}.portrait{width:180px;height:240px}h1{font-size:32px}.intro .lead{font-size:21px}}@media(max-width:620px){.page{display:block;padding:30px 24px}.profile{position:static;display:grid;grid-template-columns:115px minmax(0,1fr);gap:0 22px;margin-bottom:30px}.portrait{width:115px;height:153px;grid-row:1/4}h1{font-size:29px;margin:7px 0 4px}.chinese{font-size:16px;margin:0 0 8px}.role{font-size:10px}.links{grid-column:1/-1;grid-template-columns:1fr 1fr;font-size:12px;gap:8px;margin-top:22px}nav{grid-column:1/-1;margin-top:18px}.lang{margin-bottom:22px}.intro .lead{font-size:22px}.row{grid-template-columns:76px minmax(0,1fr);gap:12px}section{margin-bottom:40px}footer{flex-direction:column;gap:4px}}@media(max-width:365px){
 .page{padding:24px 17px}
 .profile{grid-template-columns:94px minmax(0,1fr);gap:0 15px}
 .portrait{width:94px;height:126px}
 h1{font-size:26px}
 .links{grid-template-columns:1.15fr 1fr;column-gap:4px}
 .links a:before{width:15px}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
pubs=[
('2026','中国健康心理学杂志','自闭特质对大学生助人行为的影响：有调节的中介效应','惠筱, 沈珂瑶 & 郭家奇*','1–14 · 网络首发',''),
('2026','Scientific Reports','Exercise intention, positive body image, and mental health and well-being among elite young adult athletes in china: a network analysis incorporating gender differences','Li, X.†, Guo, J.†*, Zhang, N., Li, Y., Zhong, T., Gao, Y., Mei, K.*, & Shi, M.',('Published online 7 July 2026 · Early version','2026年7月7日在线发表 · 早期版本'),'https://doi.org/10.1038/s41598-026-61338-4'),
('2026','大学','情景交际教学法在高校“心理学”教学中的应用研究','郭家奇* & 高雨薇','(02), 147–150',''),
('2025','BMC Psychology','The relationship between physical exercise and social anxiety: the mediating role of social comparison and emotion regulation','Hui, X., Li, X.*, Chen, X., Guo, J., & Liu, J.','13, 1194','https://doi.org/10.1186/s40359-025-03505-2'),
('2025','延安大学学报（医学科学版）','正念疗法在运动康复中的应用及机制研究进展','李晓路 & 郭家奇*','23(04), 95–102',''),
('2025','公关世界','ERG理论视域下高校心理健康教育的公共关系传播策略研究','郭家奇','(15), 40–42',''),
('2025','中国健康心理学杂志','大学生身体欣赏与社交焦虑的关系：特质正念的中介作用和运动意愿的调节作用','郭家奇, 李沁蕾, 刘子健, 姜继开 & 石梅*','33(11), 1744–1751',''),
('2025','公关世界','人工智能视域下高校大学生心理健康教育质量提升研究','郭家奇','(06), 40–42',''),
('2024','成才','积极心理学视角下高校大学生心理健康教育创新策略研究','高雨薇* & 郭家奇','(10), 58–59','')]
projects=[
('2026–2028','高校心理健康科普质量提升与大学生合理求助引导机制研究','Improving university mental-health communication and guiding appropriate help-seeking','陕西省教育厅科学研究计划项目 · No.299','Shaanxi Provincial Department of Education · No.299'),
('2026–2027','辅导员心理测量结果解读能力提升与应用机制构建研究','Strengthening university counsellors’ interpretation and use of psychological assessments','延安大学辅导员工作研究课题 · No.11','Yan’an University · No.11'),
('2025–2026','中英家庭正念教育投入差异与青少年早期情绪健康的关联机制研究','Family mindfulness education and early adolescent emotional health in China and the UK','教育部中外人文交流中心家庭教育专项课题 · No.76','Family education programme, China Center for International People-to-People Exchange, Ministry of Education · No.76'),
('2025–2027','基于心理测量学的延安精神量化指标构建与量表开发研究','Psychometric indicators and scale development for the Yan’an Spirit','延安大学中国共产党革命精神与文化资源研究中心 · 2025JD0010','Research Center for the Revolutionary Spirit and Cultural Resources of the Communist Party of China, Yan’an University · 2025JD0010'),
('2025–2026','运动员特质正念水平对竞技状态焦虑影响的心理机制研究','Trait mindfulness and competitive state anxiety in athletes','陕西省体育局 · 20250623','Sports Bureau of Shaanxi Province · 20250623')]
def section(id,title,body):return f'<section id="{id}"><h2>{title}</h2>{body}</section>'
def row(date,title,desc):return f'<div class="row"><div class="year">{date}</div><div><h3>{title}</h3><p>{desc}</p></div></div>'
for zh in (False,True):
 def t(en,cn):return cn if zh else en
 nav=[
  ('about',t('About','关于')), ('research',t('Research','研究方向')),
  ('news',t('News','近期动态')), ('publications',t('Publications','期刊论文')),
  ('projects',t('Projects','科研项目')), ('experience',t('Experience','工作经历')),
  ('education',t('Education','教育背景')), ('books',t('Books & thesis','学术著作')),
  ('mentoring',t('Mentoring','学生指导')), ('service',t('Service','学术服务'))
 ]
 body='<div class="lang"><a href="index.html" '+('' if zh else 'aria-current="page"')+'>EN</a><span>/</span><a href="zh.html" '+('aria-current="page"' if zh else '')+'>中文</a></div>'
 intro=t('''<p class="eyebrow">Psychology · Measurement · Mental Health</p><p class="lead">Understanding how young people make sense of themselves and their mental health.</p><p>I am a lecturer at the Psychological Center of Yan’an University. I received my master’s degree in Applied Psychology from Beijing Normal University, with training in psychological measurement.</p><p>My research grows out of frontline work in university mental-health education. I study how students interpret stress, body evaluation, self-concept, and mental-health information, and how these interpretations relate to help-seeking, adjustment, and self-regulation.</p><p>I aim to turn experience in teaching, assessment, counselling support, and public psychology communication into measurable, testable research questions, drawing on longitudinal research, experiments, text analysis, and computational methods.</p>''','''<p class="eyebrow">心理学 · 心理测量 · 心理健康</p><p class="lead">理解青年如何认识自我，<br>如何理解自己的心理健康。</p><p>我是郭家奇，现任延安大学心理中心讲师，硕士毕业于北京师范大学心理学部应用心理专业心理测量方向。</p><p>我的研究从高校青年心理健康一线出发，关注大学生如何理解压力、情绪、身体评价、自我概念和心理健康信息，以及这些理解如何影响求助、适应与自我调节。</p><p>我希望把高校场景中的课程、测评、咨询支持和公共心理传播经验，转化为可测量、可检验、可积累的心理学问题，并结合纵向研究、实验研究、文本分析和计算方法，发展适合中国青年心理健康与文化心理研究的证据。</p>''')
 intro+='<p class="invitation">'+t('Undergraduate and graduate students are welcome to join our group meetings and research projects. For academic exchange and collaboration, please <a href="mailto:guojq_psy@163.com">get in touch</a>.','欢迎本科生、研究生旁听组会、参与科研与实践项目，也欢迎学术交流与合作。请通过<a href="mailto:guojq_psy@163.com">邮件联系我</a>。')+'</p>'
 body+='<section id="about" class="intro">'+intro+'</section>'
 topics=[('Mental-health communication','心理健康传播与教育','Diagnostic language, self-labeling, overpathologising, and the benefits and potential risks of public mental-health education.','关注诊断化表达、自我标签化、过度病理化，以及心理健康科普与教育的传播效果和潜在风险。'),('Self-regulation & well-being','自我调节与心理健康','Mindfulness, physical activity, body appreciation, social evaluation, and adjustment among university students and young athletes.','关注大学生与青年运动员的正念、运动行为、身体欣赏、社交评价与心理适应。'),('Self, meaning & culture','自我、意义与文化','Self-concept, autobiographical memory, positive psychological resources, and mental-health mechanisms in Chinese cultural contexts.','关注中国文化背景下的自我概念、自传体记忆、意义感、积极心理资源与心理健康机制。')]
 body+=section('research',t('Research interests','研究方向'),''.join('<div class="topic"><h3>'+t(a,b)+'</h3><p>'+t(c,d)+'</p></div>' for a,b,c,d in topics)+'<p class="note" style="margin-top:20px">'+t('Further interests: human–AI relationships, AI agent training, and mind wandering.','其他研究兴趣：人机关系、AI 智能体训练与养育、心智游移。')+'</p>')
 body+=section('news',t('Recent updates','近期动态'),row('09 / 2026',t('New research project','新课题立项'),t('Leading a Shaanxi Provincial Department of Education project on mental-health communication and appropriate help-seeking.','主持陕西省教育厅项目，研究高校心理健康科普质量提升与大学生合理求助引导机制。'))+row('05 / 2026',t('“Yanhe Xinyu” studio','“延河心语”心理育人工作室'),t('Began leading the university’s mental-health education studio.','担任延安大学辅导员名师工作室——“延河心语”心理育人工作室负责人。')))
 cards=[]
 for yr,journal,title,authors,detail,url in pubs:
  if isinstance(detail,tuple):
   detail=t(*detail)
  authors=e(authors).replace('郭家奇','<strong>郭家奇</strong>').replace('Guo, J.','<strong>Guo, J.</strong>')
  cards.append(f'<article class="publication"><div class="meta">{e(journal)} · {yr} · {e(detail)}</div><h3>{e(title)}</h3><p class="authors">{authors}</p>'+ (f'<a class="paper-link" href="{url}">{t("PAPER ↗","论文 ↗")}</a>' if url else '')+'</article>')
 body+=section('publications',t('Publications','期刊论文'),'<p class="note">'+t('* Corresponding author. † Equal contribution (co-first authors). Titles are retained in their original publication language.','* 通讯作者；† 同等贡献（共同第一作者）；论文题名保留原始发表语言。')+'</p>'+''.join(cards))
 proj=''
 for i,(date,cn,en,orgcn,orgen) in enumerate(projects):
  proj+=row(date,t(en,cn),t(orgen,orgcn)+'<br><span class="meta">'+t('Principal investigator','主持')+' · '+(t('Completed','已结项') if i==4 else t('Ongoing','在研'))+'</span>')
 body+=section('projects',t('Selected projects','代表性科研项目'),proj)
 body+=section('experience',t('Experience','工作经历'),row(t('Dec 2025<br>– Present','2025.12<br>至今'),t('Lecturer','讲师'),t('Psychological Center, Yan’an University','延安大学心理中心'))+row('2022.09<br>– 2025.11',t('Teaching Assistant','助教'),t('Psychological Center, Yan’an University','延安大学心理中心')))
 body+=section('education',t('Education','教育背景'),row('2020–2022',t('Beijing Normal University','北京师范大学'),t('Master’s in Applied Psychology<br>Faculty of Psychology · Psychological measurement','应用心理硕士<br>心理学部 · 心理测量方向'))+row('2015–2019',t('Xi’an International Studies University','西安外国语大学'),t('Bachelor’s in Economics<br>School of Economics and Finance','经济学学士<br>经济与金融学院')))
 body+=section('books',t('Book & thesis','学术著作与学位论文'),row('2024','大学生劳动教育与实践',t('Deputy editor · China Water & Power Press','副主编 · 中国水利水电出版社'))+row('2022','母亲的教养风格与中学生抑郁、焦虑的关系：深层幸福感的中介作用',t('Master’s thesis · Beijing Normal University','硕士学位论文 · 北京师范大学')))
 body+=section('mentoring',t('Student mentoring & recognition','学生指导与获奖'),'<ul class="small-list">'+''.join('<li>'+s+'</li>' for s in [t('2026 · Supervised three teams receiving third prizes in the western region of the second Houcan Cup Psychological and Cognitive Intelligence Assessment Challenge.','2026 · 指导三支团队获第二届“厚粲杯”心理与认知智能测评挑战赛西部赛区三等奖。'),t('2025 · Supervised a team receiving a first prize in the western region of the inaugural Houcan Cup.','2025 · 指导团队获首届“厚粲杯”心理与认知智能测评挑战赛西部赛区一等奖。'),t('2026 · Third prize, Yan’an University mental-health education teaching competition.','2026 · 延安大学第三届大学生心理健康教育课程教学大赛三等奖。'),t('2024 · Recognition for digital psychological education in Shaanxi higher education.','2024 · 陕西省高校数字化心理教育先进个人。'),t('2023 · First prize for psychological drama in the Shaanxi provincial “Sunshine Escort” psychology education programme.','2023 · 第八届陕西高校阳光护航心理育人宣传季省级实践活动心理情景剧一等奖。')])+'</ul>')
 body+=section('service',t('Academic & community service','学术与社会服务'),row('2026–',t('Head, “Yanhe Xinyu” studio','“延河心语”心理育人工作室负责人'),t('Yan’an University','延安大学'))+row('2025–',t('Appointed expert','特聘专家'),t('Yan’an Obesity and Weight Management Engineering Technology Research Center','延安市肥胖与体重管理工程技术研究中心'))+row('2025–2028',t('Appointed expert','特聘专家'),t('Yan’an university–local integration expert think tank','延安市校地融合专家智库'))+row('2022–',t('Member','会员'),t('Chinese Psychological Society','中国心理学会')))
 body+='<footer><span>© 2026 Jiaqi Guo</span><a href="#about">'+t('Back to top ↑','返回顶部 ↑')+'</a></footer>'
 html=f'''<!doctype html><html lang="{t('en','zh-CN')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t('Jiaqi Guo | Psychology · Yan’an University','郭家奇 | 延安大学 · 心理学')}</title><meta name="description" content="{t('Jiaqi Guo, lecturer at Yan’an University. Research on mental-health communication, psychological measurement, self-regulation, and cultural psychology.','郭家奇，延安大学心理中心讲师。研究方向包括心理健康传播、心理测量、自我调节与文化心理。')}"><meta name="theme-color" content="#fcfaf7"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="alternate" hreflang="en" href="index.html"><link rel="alternate" hreflang="zh-CN" href="zh.html"><style>{css}</style></head><body><a class="skip" href="#main">{t('Skip to content','跳至正文')}</a><div class="page"><aside class="profile"><img class="portrait" src="portrait.jpg" alt="郭家奇 Jiaqi Guo" width="205" height="273"><h1>Jiaqi Guo</h1><p class="chinese">郭家奇</p><div class="role">{t('Lecturer · Psychology<br>Yan’an University','讲师 · 心理学<br>延安大学心理中心')}</div><div class="links"><a href="mailto:guojq_psy@163.com">guojq_psy@163.com</a><a href="https://orcid.org/0000-0002-6709-588X">ORCID</a><a href="https://github.com/Jia-qi-13141516">GitHub</a><a href="{source}">{t('Academic profile','完整学术资料')}</a></div><nav aria-label="{t('Sections','章节导航')}">{''.join(f'<a href="#{id}">{label}</a>' for id,label in nav)}</nav></aside><main id="main">{body}</main></div></body></html>'''
 (root/('zh.html' if zh else 'index.html')).write_text(html)
(root/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#fcfaf7"/><text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-size="39" fill="#476a53">G</text></svg>')
(root/'.nojekyll').touch()
(root/'README.md').write_text('# Jiaqi Guo · 郭家奇\n\n[English](https://jia-qi-13141516.github.io/) · [中文](https://jia-qi-13141516.github.io/zh.html)\n')
# A previous project URL was in use between the account and repository renames.
old = root / 'Jiaqi-Guo-0114.github.io'
old.mkdir(exist_ok=True)
for page, lang, label in [('index.html','en','Jiaqi Guo'), ('zh.html','zh-CN','郭家奇')]:
 target = '../' if lang=='en' else '../zh.html'
 (old/page).write_text(f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<title>{label}</title>
<link rel="canonical" href="https://jia-qi-13141516.github.io/{'' if lang=='en' else page}">
<script>location.replace('{target}'+location.search+location.hash)</script>
<noscript><meta http-equiv="refresh" content="0;url={target}"></noscript>
</head><body><a href="{target}">{label}</a></body></html>
""")
print('Generated English and Chinese pages; 9 publications, 5 selected projects.')
