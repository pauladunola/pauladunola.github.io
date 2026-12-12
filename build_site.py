#!/usr/bin/env python3
"""Build the static personal website from editable data files. Python 3, stdlib only."""
from pathlib import Path
from html import escape
import json, re
ROOT = Path(__file__).resolve().parent

def read(key):
    text=(ROOT/'data'/f'{key}.js').read_text(encoding='utf-8')
    return json.loads(text.split(f'window.PAUL_SITE_DATA.{key} = ',1)[1].strip().rstrip(';').strip())

def e(s):return escape(str(s),quote=True)
P=read('publications'); R=read('research'); L=read('latest'); POD=read('podcast'); E=read('edukids')
DIMS=json.loads((ROOT/'data/image-dimensions.json').read_text())
NAV=[('Home','index.html'),('Research','research.html'),('Publications','publications.html'),('Podcast','podcast.html'),('About','about.html'),('Service','service.html')]
SCHOLAR='https://scholar.google.com/citations?user=qVmeOGcAAAAJ&hl=en'
SOCIAL=[('Google Scholar',SCHOLAR),('GitHub','https://github.com/pauladunola'),('ORCID','https://orcid.org/0000-0003-1426-5248'),('LinkedIn','https://www.linkedin.com/in/paul-adunola-page/'),('ResearchGate','https://www.researchgate.net/profile/Paul-Adunola')]
CV='assets/docs/Paul_Adunola_CV.docx'

def link(label,url,cls=''):
    attr = ' class="' + e(cls) + '"' if cls else ''
    return f'<a{attr} href="{e(url)}">{e(label)}</a>'

def img(src,alt,cls='',lazy=True):
    w,h=DIMS[src];return f'<img src="{e(src)}" alt="{e(alt)}" width="{w}" height="{h}" class="{e(cls)}"'+(' loading="lazy"' if lazy else ' fetchpriority="high"')+' decoding="async">'

def photo(src,alt,caption='',cls='',lazy=True,open_image=False):
    im=img(src,alt,lazy=lazy)
    if open_image: im=f'<a href="{e(src)}">{im}</a>'
    return f'<figure class="{e(cls)}">{im}'+(f'<figcaption>{e(caption)}</figcaption>' if caption else '')+'</figure>'

def social():return '<div class="link-line">'+''.join(link(label,url) for label,url in SOCIAL)+'</div>'

def page(filename,title,description,body):
    nav=''.join(f'<a href="{url}"'+(' aria-current="page"' if filename==url else '')+f'>{label}</a>' for label,url in NAV)
    full='Paul Adunola | Plant breeding, phenomics and digital breeding' if filename=='index.html' else f'{title} | Paul Adunola'
    html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(description)}"><meta name="author" content="Paul Motunrayo Adunola"><meta name="theme-color" content="#f8f9f7"><meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(description)}"><meta property="og:image" content="https://pauladunola.github.io/assets/images/portrait.webp"><meta property="og:type" content="website"><title>{e(full)}</title><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/styles.css"></head>
<body><a class="skip-link" href="#main">Skip to content</a><header class="site-header" id="top"><div class="shell header-inner"><a class="wordmark" href="/index.html">Paul Adunola<span>Plant breeding &amp; phenomics</span></a><nav aria-label="Main navigation">{nav}</nav></div></header><main class="shell" id="main">{body}</main><footer class="site-footer" id="contact"><div class="shell footer-inner"><div><a class="wordmark" href="/index.html">Paul Adunola</a><p>University of Florida<br>Gainesville, Florida, USA</p></div><div><a href="mailto:paul.adunola@ufl.edu">paul.adunola@ufl.edu</a>{social()}</div><p class="copyright">© Paul Motunrayo Adunola</p></div></footer><script src="/script.js" defer></script></body></html>'''
    # Relative URLs keep ordinary pages working from a locally opened folder too.
    if filename!='404.html':html=html.replace('href="/','href="').replace('src="/script.js"','src="script.js"')
    else:
        for _,url in NAV:html=html.replace(f'href="{url}"',f'href="/{url}"')
    (ROOT/filename).write_text(html,encoding='utf-8')

def heading(title,desc=''):
    return f'<div class="page-title"><h1>{e(title)}</h1>'+ (f'<p class="lead">{e(desc)}</p>' if desc else '')+'</div>'

def paper(p):
    authors=re.sub(r'(Adunola, P\.(?: M\.)?)',r'<strong>\1</strong>',e(p['authors']))
    title=link(p['title'],p['url'],'paper-title') if p.get('url') else f'<span class="paper-title">{e(p["title"])}</span>'
    status='' if p['status']=='Published' else ' — '+e(p['status'])
    doi=p.get('url','').removeprefix('https://doi.org/')
    return f'<article class="paper" data-year="{p["year"]}"><h3>{title}</h3><p>{authors}</p><p class="paper-meta"><em>{e(p["journal"])}</em>{status}'+(f' <span class="doi">{link("DOI",p["url"])}</span>' if doi else '')+'</p></article>'

def latest_item(a):
    return f'<article class="news-row"><time datetime="{e(a["date"])}">{e(a["displayDate"])}</time><div><h3>{link(a["title"],a["url"])}</h3><p>{e(a["summary"])}</p></div></article>'

intro=f'''<section class="intro" id="about"><div class="intro-copy"><h1>Paul Motunrayo <br>Adunola, <span>Ph.D.</span></h1><p class="role">Research Assistant Scientist, University of Florida<br>Phenomics &amp; Digital Breeding Team Leader</p><p class="lead">I study how we can measure plants more effectively and use those measurements to make better breeding decisions.</p><p>My research in the Blueberry Breeding &amp; Genomics Lab brings together field phenotyping, computer vision, robotics, genomics and quantitative genetics.</p><div class="actions">{link('Explore my research','research.html','button')}{link('Download CV (DOCX)',CV,'text-link')}</div>{social()}</div>{photo('assets/images/portrait.webp','Paul Motunrayo Adunola','',cls='portrait',lazy=False)}</section>'''
featured=f'''<section class="section home-research" id="research"><div class="section-top"><h2>Research</h2>{link('All research projects','research.html','text-link')}</div><div class="research-feature">{photo(R[0]['image'],R[0]['alt'],'Autonomous image collection in blueberry breeding plots.',cls='field-photo',open_image=True)}<div><h3>Measuring plants at field scale</h3><p>We use ground robots and imaging to collect consistent observations across breeding trials, then turn those images into traits that can inform selection.</p>{link('Field robotics and automation','research.html#robotic-yield-phenotyping','text-link')}<h3>From phenotypes to predictions</h3><p>Computer vision, genomic information and environmental data help us predict yield and identify promising genotypes.</p>{link('Multi-domain yield prediction','research.html#multi-domain-yield-prediction','text-link')}</div></div></section>'''
news='<section class="section" id="latest"><h2>Recent updates</h2><div class="news-list">'+''.join(latest_item(a) for a in sorted(L,key=lambda a:a['date'],reverse=True)[:4])+'</div><details class="news-archive"><summary>Earlier updates</summary>'+''.join(latest_item(a) for a in sorted(L,key=lambda a:a['date'],reverse=True)[4:])+'</details></section>'
sel='<section class="section" id="publications"><div class="section-top"><h2>Selected publications</h2>'+link('Full publication list','publications.html','text-link')+'</div><div class="papers">'+''.join(paper(p) for p in sorted([p for p in P if p.get('homepage',False)],key=lambda p:p['year'],reverse=True))+'</div></section>'
promo=f'''<section class="section split-promo"><div class="promo">{photo(POD['series']['logo'],'PlantPhenomixPodcast logo',cls='promo-art')}<div><h2>PlantPhenomixPodcast</h2><p>A conversation series on plant phenomics, co-hosted with Gideon Olabode. Three episodes are now available on Spotify.</p>{link('Listen to the episodes','podcast.html','text-link')}</div></div><div class="promo">{photo('assets/images/edukids/ssp-report-cover.webp','Edu-Kids SSP Impact Report 2021–2026 cover',cls='promo-art')}<div><h2>Edu-Kids Foundation</h2><p>Supporting education and student welfare in Ondo State, Nigeria.</p>{link('Read the 2021–2026 impact report',E['report'],'text-link')}<br>{link('About the foundation','service.html','text-link')}</div></div></section>'''
page('index.html','Home','Paul Adunola, Research Assistant Scientist at the University of Florida. Plant breeding, phenomics, robotics and genomic prediction.',intro+featured+news+sel+promo)

research=heading('Research','My work connects practical breeding questions with field measurement, predictive models and digital tools.')
research+='<nav class="section-index" aria-label="Research topics">'+''.join(link(x['title'],'#'+x['slug']) for x in R)+'</nav>'
for i,x in enumerate(R):
    ls=''.join(link(a['label'],a['url'],'text-link') for a in x.get('links',[]))
    research+=f'<section class="research-row" id="{e(x["slug"])}">'+photo(x['image'],x['alt'],cls='research-photo',open_image=True)+f'<div><h2>{e(x["title"])}</h2><p class="lead">{e(x["summary"])}</p><p>{e(x["details"])}</p><div class="related-links">{ls}</div></div></section>'
research+='<section class="section"><h2>Related publications and code</h2>'+''.join(paper(p) for p in P[:2])+f'<p>{link("Full publication list","publications.html","text-link")} &nbsp; {link("GitHub repositories","https://github.com/pauladunola","text-link")}</p></section>'
page('research.html','Research','Research on robotics, computer vision, phenomics, genomic prediction, environment and blueberry breeding.',research)

pub=heading('Publications','Research articles in plant breeding, quantitative genetics, phenomics and crop improvement.')
pub+=f'<p class="external-profile">{link("Google Scholar profile",SCHOLAR,"text-link")} &nbsp; {link("ORCID profile",SOCIAL[2][1],"text-link")}</p>'
pub+='''<form class="publication-tools" id="publication-tools" role="search" hidden><div><label for="publication-search">Search publications</label><input id="publication-search" type="search" placeholder="Title, author or journal" autocomplete="off"></div><div><label for="publication-year">Year</label><select id="publication-year"><option value="">All years</option>'''+''.join(f'<option>{y}</option>' for y in sorted({p['year'] for p in P},reverse=True))+'''</select></div><button type="button" id="clear-search">Clear</button><p id="publication-count" aria-live="polite"></p></form>'''
for y in sorted({p['year'] for p in P},reverse=True):
    pub+=f'<section class="publication-year" data-publication-group><h2>{y}</h2><div class="papers">'+''.join(paper(p) for p in P if p['year']==y)+'</div></section>'
pub+='<p id="no-publications" hidden>No publications match your search.</p>'
page('publications.html','Publications','Publications by Paul Adunola, with DOI links and year and keyword filters.',pub)

pod=f'''<section class="podcast-intro"><div>{heading(POD['series']['name'],'Voices of the phenomics community')}<p>Conversations about how we observe, measure and understand plant phenotypes, and how that knowledge can inform crop improvement.</p><p>Hosted by Paul Adunola (University of Florida) and Gideon Olabode (Michigan State University).</p><p class="muted">Three episodes available on Spotify.</p></div>{photo(POD['series']['logo'],'PlantPhenomixPodcast logo',cls='podcast-cover',lazy=False)}</section><section class="section" id="episodes"><h2>Listen to the podcast</h2>'''
for a in POD['episodes']:
    label=f'Episode {a["episode"]}'
    title=a['title']; title_html=f'<p class="episode-no">{label}</p><h3>{e(title)}</h3>' if title!=label else f'<h3>{label}</h3>'
    art=photo(a['image'],a['imageAlt'],cls='episode-art',open_image=True) if a['image'] else ''
    pod+=f'<article class="episode-row {"has-art" if art else ""}">{art}<div>{title_html}'+(f'<p class="muted">Guest: {e(a["guest"])}</p>' if a['guest'] else '')+(f'<p>{e(a["description"])}</p>' if a['description'] else '')+link('Listen on Spotify',a['spotify'],'button')+'</div></article>'
pod+='</section>'
pod=pod.replace('<h1>PlantPhenomixPodcast</h1>','<h1>PlantPhenomix<wbr>Podcast</h1>')
page('podcast.html','Podcast','PlantPhenomixPodcast, a plant phenomics conversation series hosted by Paul Adunola and Gideon Olabode.',pod)

service=f'''<section class="service-intro"><div>{heading('Edu-Kids Foundation','Educational and psychosocial support for orphans and vulnerable children in Nigeria.')}<p>{e(E['summary'])}</p><p>My role: founder and fundraising and budgeting lead.</p><div class="actions">{link('Read the impact report (PDF)',E['report'],'button')}{link('Visit foundation website',E['url'],'text-link')}</div></div>{photo(E['logo'],'Edu-Kids Foundation logo',cls='foundation-logo',lazy=False)}</section><section class="section" id="impact"><h2>Student Support Programme, 2021–2026</h2><p class="lead">Six years of support across the three senatorial districts of Ondo State.</p><dl class="impact-metrics">'''
for m in E['metrics']:service+=f'<div><dt>{e(m["label"])}</dt><dd>{e(m["value"])}</dd></div>'
service+='''</dl><p class="muted note">Figures are reported by Edu-Kids Foundation. Support categories and other outreach activities may overlap; they should not be added to estimate unique beneficiaries.</p><div class="impact-detail"><div><h3>Annual school and examination support</h3><table><caption>SSP annual beneficiaries, Categories A and B</caption><thead><tr><th scope="col">Year</th><th scope="col">School support</th><th scope="col">NECO fees</th><th scope="col">Total</th></tr></thead><tbody>'''
for a in E['annual']:service+=f'<tr><th scope="row">{a["year"]}</th><td>{a["school"]}</td><td>{a["exam"]}</td><td>{a["school"]+a["exam"]}</td></tr>'
school_total=sum(a['school'] for a in E['annual']); exam_total=sum(a['exam'] for a in E['annual'])
service+=f'</tbody><tfoot><tr><th scope="row">Total</th><td>{school_total}</td><td>{exam_total}</td><td>{school_total+exam_total}</td></tr></tfoot></table><p class="note muted">Annual counts are programme records, not necessarily distinct individuals over six years.</p></div><div class="report-feature">'+photo('assets/images/edukids/ssp-report-cover.webp','Cover of the SSP Impact Report, 2021–2026',cls='report-cover')+link('Open the full seven-page report (PDF)',E['report'],'text-link')+'</div></div><h3>Food, hygiene and community outreach</h3><ul class="plain-list">'+''.join(f'<li>{e(x)}</li>' for x in E['highlights'])+'</ul></section>'
service+='<section class="section"><h2>Student support in practice</h2><div class="photo-gallery">'+''.join(photo(g['image'],g['alt'],g['caption'],open_image=True) for g in E['gallery'])+'</div></section><section class="section"><h2>Get involved</h2><p>For current programmes, partnerships and ways to support the foundation, visit its website.</p>'+link('Edu-Kids Foundation',E['url'],'text-link')+'</section>'
page('service.html','Service','Edu-Kids Foundation and the Student Support Programme impact report covering 2021–2026.',service)

about=f'''<section class="about-intro"><div>{heading('About me','Plant breeder and phenomics researcher at the University of Florida.')}<p>I lead the Phenomics &amp; Digital Breeding Team in the Blueberry Breeding &amp; Genomics Lab.</p>{link('Download CV (DOCX)',CV,'button')}{social()}</div>{photo('assets/images/conference-presentation.webp','Paul Adunola presenting research',cls='about-photo',lazy=False)}</section>'''+(ROOT/'data/about-content.html').read_text(encoding='utf-8')
about+='<section class="section" id="collaboration"><h2>Contact</h2><p>I welcome collaborations in plant breeding, phenomics, quantitative genetics and digital agriculture.</p>'+link('paul.adunola@ufl.edu','mailto:paul.adunola@ufl.edu','text-link')+'</section>'
page('about.html','About','Career, education, research interests and professional activities of Paul Motunrayo Adunola.',about)
page('404.html','Page not found','This page could not be found.', '<section class="page-title"><h1>Page not found</h1><p>The address may have changed. You can return to the homepage or browse the research and publication pages.</p><a class="button" href="/index.html">Return home</a></section>')
