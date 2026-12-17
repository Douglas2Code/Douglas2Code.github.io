from pathlib import Path
from html import escape as e
import json
import re
from urllib.parse import quote_plus

ROOT = Path(__file__).resolve().parent
papers = json.loads((ROOT/'publications.json').read_text())
projects = json.loads((ROOT/'projects.json').read_text())
projects_by_paper = {p['paper_match']:p for p in projects}
SCHOLAR = 'https://scholar.google.com/citations?user=Lq_tHEsAAAAJ&hl=en'
LINKEDIN = 'https://www.linkedin.com/in/zhongliang-douglas-zhou-ph-d-330449192'
GITHUB = 'https://github.com/Douglas2Code'
old = ''  # Contact links are maintained here.
def a(label, url, cls=''):
    return f'<a href="{e(url, quote=True)}"'+(f' class="{cls}"' if cls else '')+f'>{e(label)}</a>'

def page(title, heading, active, body, desc=''):
    nav = [('about','/'),('publications','/publications/'),('research','/research/'),('cv','/cv/')]
    links = ''.join(f'<li class="nav-item{" active" if active==label else ""}"><a class="nav-link" href="{url}"'+(' aria-current="page"' if active==label else '')+f'>{label}</a></li>' for label,url in nav)
    name = '<span class="font-weight-bold">Zhongliang</span> Zhou' if active=='about' else e(heading)
    return f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Zhongliang Douglas Zhou — Senior Scientist, Merck Research Laboratories. Research in computational pathology, foundation models and trustworthy AI.">
<link rel="canonical" href="https://www.zhongliangzhou.com{dict(nav)[active]}">
<link rel="stylesheet" href="/assets/css/al-folio-tailwind.css">
<link rel="stylesheet" href="/assets/css/al-folio-main.css">
<link rel="stylesheet" href="/assets/css/site.css">
<script src="/assets/js/site.js" defer></script>
</head>
<body class="fixed-top-nav">
<header><nav class="navbar navbar-light navbar-expand-sm fixed-top" id="navbar" aria-label="Primary navigation"><div class="container nav-wrap">
<a class="navbar-brand title font-weight-lighter" href="/"><span class="font-weight-bold">Zhongliang</span> Zhou</a>
<ul class="navbar-nav navbar-menu-list">{links}
<li class="nav-item"><button id="theme-toggle" type="button" aria-label="Toggle dark mode" aria-pressed="false" title="Toggle dark mode">☾</button></li></ul>
</div></nav></header>
<main class="container mt-5" id="main"><div class="post">
<header class="post-header"><h1 class="post-title">{name}</h1>{f'<p class="desc">{desc}</p>' if desc else ''}</header>
<article>{body}</article></div></main>
<footer class="site-footer"><div class="container">© Zhongliang Zhou. Theme: {a('al-folio','https://github.com/alshedivat/al-folio')} · {a('MIT License','/LICENSE-al-folio.txt')}.</div></footer>
</body></html>'''

def figure(p, additional=False, thumbnail=False):
    prefix = 'additional_' if additional else ''
    img, alt, label, source = (p[prefix+k] for k in ('image','alt','figure','source'))
    return f'<figure class="project-figure{" small-figure" if thumbnail else ""}"><a class="figure-link" href="{e(img)}" title="Open full-size figure"><img loading="lazy" decoding="async" src="{e(img)}" alt="{e(alt)}"></a><figcaption>{a(label,source)} · {a(p["license"],p["license_url"]) if p.get("license_url") else e(p["license"])}</figcaption></figure>'

def project_card(p, details=False):
    heading = a(p['name'],p['paper'])
    secondary = figure(p,additional=True) if details and p.get('additional_image') else ''
    return f'<article class="research-project" id="{e(p["key"])}">{figure(p)}<h3>{heading}</h3><p class="project-venue">{e(p["venue"])}</p><p class="project-description">{e(p["description"])}</p>{secondary}</article>'

def project_grid(details=False):
    return '<div class="research-grid">'+''.join(project_card(p,details) for p in projects)+'</div>'

def pub(p, thumbnails=False):
    title = e(p['title'])
    authors = re.sub(r'(?i)\bZhongliang Zhou\b', '<strong>Zhongliang Zhou</strong>',e(p['authors']))
    url = p['paper_url'] or 'https://scholar.google.com/scholar?q='+quote_plus(p['title'])
    label = 'Paper' if p['paper_url'] else 'Scholar'
    extra = a('Preprint',p['preprint_url'],'btn btn-sm z-depth-0') if p.get('preprint_url') and p['preprint_url']!=url else ''
    project = projects_by_paper.get(p['title']) if thumbnails else None
    preview = figure(project,thumbnail=True) if project else ''
    return f'<li class="pub-entry"><div class="pub-layout{" with-preview" if project else ""}">{preview}<div class="pub-text"><div class="title">{title}</div><div class="author">{authors}</div><div class="periodical"><em>{e(p["venue"])}</em>, {p["year"]}.</div><div class="links">{a(label,url,"btn btn-sm z-depth-0")} {extra}</div></div></div></li>'

def bibliography(items, thumbnails=False):
    return '<div class="publications"><ol class="bibliography">'+''.join(pub(p,thumbnails) for p in items)+'</ol></div>'

news = [
('2026', 'Our data leakage audit of whole-slide image multimodal benchmarks was accepted to '+a('WACV 2027','https://wacv.thecvf.com/Conferences/2027/AcceptedPapers')+'.'),
('Oct 2026', 'PathoSuite was featured at '+a('Pathology Visions 2026','https://digitalpathologyassociation.org/speakers/show/id/221/agenda/6')+'.'),
('Sep 2026', 'New preprint: '+a('Contamination, Prior, or Evidence?','https://arxiv.org/abs/2609.32185')+'.'),
('Jul 2026', 'New preprint: '+a('Auditing Data Leakage in Whole-Slide Image Multimodal Benchmarks','https://arxiv.org/abs/2607.12278')+'.'),
('2026', 'Two computational pathology papers accepted to ISBI 2026.'),
('2025', 'Research published at NeurIPS, ICLR, AAAI, and TMLR.'),
('2024', 'Received the Best Ph.D. Dissertation Award, University of Georgia School of Computing.')]
research = [
('Computational pathology', 'Scalable whole-slide image analysis, tissue representation learning, artifact detection, and quantitative pathology.'),
('Foundation and multimodal models', 'Vision-language learning, efficient high-resolution inference, and image-grounded reasoning for biomedical applications.'),
('Trustworthy and explainable AI', 'Robust evaluation, data leakage auditing, causal inference, and interpretable learning.'),
('AI for biological discovery', 'Protein language models, kinase-substrate prediction, and machine learning for molecular understanding.')]
social = ' &nbsp;·&nbsp; '.join([a('Google Scholar',SCHOLAR),a('LinkedIn',LINKEDIN),a('GitHub',GITHUB),a('ORCID','https://orcid.org/0000-0003-4471-6759')])
portrait = '''<div class="profile float-right" id="portrait" hidden><figure><img class="img-fluid rounded z-depth-1" src="/assets/img/profile.jpg" alt="Zhongliang Zhou" loading="eager"></figure></div>'''
intro = f'''<div class="about-overview"><section class="bio">{portrait}<div class="clearfix">
<p>I develop machine learning methods for biomedical discovery, with a current focus on <strong>digital pathology, vision-language foundation models, and reliable, interpretable AI</strong>. My goal is to translate advances in AI into practical tools that address important questions in healthcare and life sciences.</p>
<p>I am a Senior Scientist at Merck Research Laboratories. I received my Ph.D. in Computer Science from the University of Georgia, advised by {a('Natarajan Kannan','https://www.bmb.uga.edu/')} and {a('Sheng Li','https://sheng-li.org/')}.</p>
<p>I previously worked at Microsoft Research, Norfolk Southern, and BASF. I received the Best Ph.D. Dissertation Award from the University of Georgia School of Computing.</p>
<p class="social-links">{social}</p></div></section>
<section class="news-panel"><h2>news</h2><div class="news"><div class="table-responsive"><table class="table table-sm table-borderless"><tbody>'''+''.join(f'<tr><th scope="row">{e(date)}</th><td>{description}</td></tr>' for date,description in news)+'''</tbody></table></div></div></section></div>'''
intro += '<section class="featured-research"><div class="section-heading"><h2>selected research</h2>'+a('All research →','/research/')+'</div>'+project_grid()+'</section>'
intro += '<h2>selected publications</h2>'+bibliography([p for p in papers if p.get('selected')])+'<p>'+a('View all publications →','/publications/')+'</p>'
write = lambda path,content: ((ROOT/path).parent.mkdir(parents=True,exist_ok=True),(ROOT/path).write_text(content,encoding='utf-8'))
write('index.html',page('Zhongliang Zhou','Zhongliang Zhou','about',intro,'Senior Scientist · Merck Research Laboratories'))
pubs = f'<p>A list of research publications. For the latest citation information, see my {a("Google Scholar profile",SCHOLAR)}.</p><label for="pub-filter" class="sr-only">Search publications</label><input type="search" id="pub-filter" placeholder="Search papers, authors, venues…" autocomplete="off"><p id="filter-status" role="status" hidden></p>'
for year in sorted({p['year'] for p in papers},reverse=True):
    pubs += f'<section class="pub-year"><h2 class="year">{year}</h2>'+bibliography([p for p in papers if p['year']==year], thumbnails=True)+'</section>'
write('publications/index.html',page('Publications | Zhongliang Zhou','publications','publications',pubs))
r = '<p>My research focuses on machine learning at the intersection of computer vision, biomedicine, and reliable AI.</p><h2>research projects</h2>'+project_grid(details=True)+'<h2>research interests</h2><div class="research-interests">'+''.join(f'<section><h3>{e(t)}</h3><p>{e(d)}</p></section>' for t,d in research)+'</div><p>See my '+a('publications','/publications/')+' for the complete publication list.</p>'
write('research/index.html',page('Research | Zhongliang Zhou','research','research',r))
cv = '''<p class="cv-links"><button class="print-button" id="print-page">Print / Save as PDF</button></p>
<h2>Education</h2><p><strong>Ph.D. in Computer Science</strong><br>University of Georgia</p>
<h2>Professional experience</h2><ul><li><strong>Senior Scientist</strong>, Merck Research Laboratories</li><li>Research Intern, Microsoft Research</li><li>Machine Learning Intern, Norfolk Southern</li><li>Data Scientist Intern, BASF</li></ul>
<h2>Honors and awards</h2><ul><li>Best Ph.D. Dissertation Award, University of Georgia School of Computing (2024)</li><li>Outstanding Graduate Student (2022)</li><li>UGA Sustainable Grant</li></ul>
<h2>Academic service</h2><p>Program committee: AAAI, SDM, ECAI. Reviewer for CVPR, ICCV, IEEE Transactions on Circuits and Systems for Video Technology, IEEE Computational Intelligence Magazine, Bioinformatics, Briefings in Bioinformatics, PLOS ONE, and other venues.</p>
<h2>Teaching</h2><ul><li>Teaching assistant, Algorithmic Design I</li><li>Guest lecturer, Data Science</li></ul>
<h2>Publications</h2><p>See the <a href="/publications/">publication list</a> and <a href="'''+SCHOLAR.replace('&','&amp;')+'''">Google Scholar</a>.</p>'''
write('cv/index.html',page('CV | Zhongliang Zhou','cv','cv',cv))
