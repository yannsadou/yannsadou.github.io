from pathlib import Path
from html import escape
from lunar import home_flight, affiliations, research_case
from photos import photography_page
from letterbox import letterbox
import sys
import json,re,math
from PIL import Image
from content import PROJECTS,PUBS,PRESS,ART
OUT=Path(__file__).resolve().parents[1]
M=OUT/'assets/media'
HOME='https://yannsadou.github.io/'
EMAIL='yann.sadou@polimi.it'
ORCID='https://orcid.org/0009-0004-6736-5677'
def esc(v): return escape(str(v),quote=True)
def media(n): return 'assets/media/'+n+'.webp'
def img(n,alt='',cls='',lazy=True,small=False,priority=False):
    path=M/(n+'.webp')
    with Image.open(path) as x:w,h=x.size
    src=media(n)
    ss=''
    if small and (M/(n+'-small.webp')).exists():
        with Image.open(M/(n+'-small.webp')) as thumb: sw=thumb.width
        if sw<w:ss=f' srcset="{media(n+"-small")} {sw}w, {src} {w}w" sizes="(max-width: 700px) 100vw, (max-width: 1120px) 50vw, 42vw"' 
    return f'<img src="{src}"{ss} alt="{esc(alt)}" width="{w}" height="{h}" class="{esc(cls)}"'+(' loading="lazy" decoding="async"' if lazy else (' fetchpriority="high"' if priority else ' decoding="async"'))+'>'
def link(t,u,cls='text-link',extra=''):
    external=u.startswith('http')
    return f'<a class="{cls}" href="{esc(u)}"'+(' target="_blank" rel="noopener noreferrer"' if external else '')+(' '+extra if extra else '')+f'>{esc(t)}</a>'
def btn(t,u,style='',extra=''): return link(t,u,'btn'+(' '+style if style else ''),extra)
def eyebrow(text):return f'<p class="eyebrow">{esc(text)}</p>'
def sect(title,desc='',tag='',id='',cls='section'):
    return f'<section class="{cls}"'+(f' id="{id}"' if id else '')+'><div class="wrap"><div class="section-head reveal"><div>'+eyebrow(tag)+f'<h2>{title}</h2></div>'+ (f'<p class="lede">{desc}</p>' if desc else '<span></span>')+'</div>'
def endsect():return '</div></section>'
def nav(active):
    items=[('projects.html','Work','work'),('research.html','Research','research'),('index.html#about','About','about'),('teaching.html','Teaching','teaching'),('paintings.html','Art','art'),('photography.html','Photography','photos'),('index.html#contact','Contact','contact'),('cv.html','CV','cv')]
    return '''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div><header class="site-header"><div class="nav-wrap"><a class="brand" href="index.html" aria-label="Yann Sadou, homepage"><img class="brand-mark" src="assets/mark.svg" width="36" height="36" alt=""><span>Yann Sadou<small>Space systems engineer</small></span></a><button type="button" class="menu-toggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="site-nav">Menu</button><nav class="nav-links" id="site-nav" aria-label="Main navigation">'''+''.join(f'<a href="{u}"'+(' class="nav-cv"' if k=='cv' else '')+(' aria-current="page"' if k==active else '')+f'>{t}</a>' for u,t,k in items)+'''</nav></div></header>'''
def footer():
    return f'''<footer class="site-footer" id="contact"><div class="wrap"><div class="footer-main"><div>{eyebrow("Get in touch")}<h2>Let's talk about<br>what comes next.</h2><p>If you work on space infrastructure, power systems or mission architecture — or if you are a student trying to find your way into aerospace — I would genuinely enjoy hearing from you.</p><a class="contact-link" href="mailto:{EMAIL}">{EMAIL}</a><p class="muted" style="font-size:.85rem;margin-top:8px">Based in Milan, Italy · Open to research and engineering collaborations</p></div><div class="footer-column"><strong>Explore</strong><a href="projects.html">Project portfolio</a><a href="research.html">Research & publications</a><a href="cv.html">CV & background</a><a href="teaching.html">Teaching & mentoring</a><a href="paintings.html">Art & paintings</a><a href="photography.html">Photography</a><a href="index.html#letterbox">Adventurer’s letterbox</a></div><div class="footer-column"><strong>Elsewhere</strong>{link('ORCID',ORCID,'')}{link('Download CV','assets/documents/Yann-Sadou-CV.pdf','', 'download')}<a href="index.html#medias">Interviews & media</a></div></div><div class="footer-bottom"><span>© 2026 Yann Sadou. Built for the curious.</span><span>Per aspera ad astra · <a href="index.html">Home</a></span></div></div></footer><button class="back-top" type="button" hidden>Back to top</button>'''
def dialog():
    return '''<dialog class="lightbox" aria-label="Image gallery"><div class="lb-top"><strong class="lb-title">Image</strong><div class="lb-controls"><button type="button" data-lb-prev aria-label="Previous image">Prev</button><button type="button" data-lb-next aria-label="Next image">Next</button><button type="button" data-lb-close aria-label="Close image gallery">Close</button></div></div><div class="lb-body"><img class="lb-image" alt=""></div><div class="lb-caption" aria-live="polite"></div></dialog>'''
def page(filename,title,desc,active,body,og='moon-horizon',canonical=None):
    canonical=canonical or (HOME if filename=='index.html' else HOME+filename)
    lunar_assets = ''
    if filename in ('index.html', 'moonexploration.html'):
        lunar_assets = '<link rel="stylesheet" href="assets/lunar.css">'
    if filename == 'index.html':
        lunar_assets += ('<link rel="stylesheet" href="assets/letterbox.css">'
                         '<script defer src="assets/moon-rotation.js"></script>'
                         '<script defer src="assets/letterbox-config.js"></script>'
                         '<script defer src="assets/letterbox.js"></script>')
    elif filename == 'moonexploration.html':
        lunar_assets += '<script defer src="assets/luna-figures.js"></script>'
    elif filename == 'photography.html':
        lunar_assets = '<link rel="stylesheet" href="assets/photography.css"><script defer src="assets/photography.js"></script>'
    person={'@context':'https://schema.org','@type':'Person','name':'Yann Sadou','url':HOME,'jobTitle':'PhD Researcher in Aerospace Engineering','affiliation':{'@type':'Organization','name':'Politecnico di Milano'},'sameAs':[ORCID],'image':HOME+media('portrait')}
    html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#090f17"><meta name="description" content="{esc(desc)}"><meta name="author" content="Yann Sadou"><title>{esc(title)}</title><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{HOME+media(og)}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" type="image/svg+xml" href="assets/mark.svg"><link rel="stylesheet" href="assets/site.css"><script defer src="assets/site.js"></script>{lunar_assets}<script type="application/ld+json">{json.dumps(person,ensure_ascii=False)}</script><noscript><style>.menu-toggle{{display:none!important}}@media(max-width:850px){{.site-header{{height:auto;position:relative;margin:0}}.nav-wrap{{flex-wrap:wrap;padding:10px 0}}.nav-links{{position:static;display:flex;flex-direction:row;flex-wrap:wrap;padding:0;gap:6px;max-height:none}}.nav-links a{{font-size:.8rem;border:0;padding:4px}}.hero,.page-hero{{padding-top:55px}}}}.lab-tabs,.filter-bar,.search-box{{display:none}}</style></noscript></head><body id="top">{nav(active)}<main id="main">{body}</main>{footer()}{dialog()}</body></html>'''
    html=re.sub(r'(</(?:section|article|figure|nav|header|footer|main|aside|h[1-4]|p|ul|li|head|body)>)(?=<)',r'\1\n',html)
    OUT.joinpath(filename).write_text(html,encoding='utf-8')
def pagehero(ey,title,desc,image=None,meta='',actions='',breadcrumb=''):
    s=f'<section class="page-hero'+(' image-hero' if image else '')+'">'
    if image:s+=img(image,'','page-hero-image',lazy=False,priority=True)
    s+='<div class="wrap">'
    if breadcrumb:s+=f'<div class="breadcrumb"><a href="index.html">Home</a><span>/</span>{breadcrumb}</div>'
    s+=eyebrow(ey)+f'<h1>{title}</h1><p class="lede">{desc}</p>'
    if meta:s+=f'<p class="meta">{meta}</p>'
    if actions:s+=f'<div class="actions">{actions}</div>'
    return s+'</div></section>'
def lunar_svg(prefix="map"):
    # A hand-drawn system schematic with procedurally generated, decorative contour lines.
    cs=''
    for i in range(13):
        r=20+i*20
        pts=[]
        for j in range(75):
            a=2*math.pi*j/74
            k=1+.10*math.sin(3*a+i*.25)+.07*math.cos(5*a-i*.22)
            pts.append(f'{250+math.cos(a)*r*k:.1f},{220+math.sin(a)*r*.69*k:.1f}')
        cs+=f'<polygon points="{" ".join(pts)}" fill="none" stroke="#90b5c3" stroke-opacity="{.34 if i%3==0 else .19}" stroke-width="{1.15 if i%3==0 else .75}"/>'
    for i in range(8):
        r=24+i*21
        pts=[]
        for j in range(75):
            a=2*math.pi*j/74;k=1+.11*math.sin(3*a+i*.25)+.07*math.cos(5*a-i*.22)
            pts.append(f'{422+math.cos(a)*r*k:.1f},{118+math.sin(a)*r*.65*k:.1f}')
        cs+=f'<polygon points="{" ".join(pts)}" fill="none" stroke="#90b5c3" stroke-opacity=".19" stroke-width=".8"/>'
    svg=f'''<svg viewBox="0 0 540 400" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="map-title map-desc"><title id="map-title">Illustrative lunar power system map</title><desc id="map-desc">Decorative contour lines, solar generation, storage and habitat connected by cables, with an uncertainty overlay. Not to scale and not a real lunar site.</desc><defs><pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#688295" stroke-opacity=".15" stroke-width="1"/></pattern><radialGradient id="risk-shade"><stop offset="0" stop-color="#f2a66f" stop-opacity=".45"/><stop offset="1" stop-color="#e6a14e" stop-opacity="0"/></radialGradient><clipPath id="frame"><rect x="24" y="24" width="492" height="342" rx="4"/></clipPath></defs><rect x="24" y="24" width="492" height="342" fill="url(#grid)" stroke="#526a79" stroke-width="1" rx="4"/><g clip-path="url(#frame)"><g class="map-layer layer-site">{cs}<path d="M49 90 132 46 217 50 287 97 268 141 182 136 106 140 44 185Z" fill="#d9a770" opacity=".11"/><path d="M48 90 132 46 217 50 287 97" fill="none" stroke="#d9a770" stroke-width="1.5" stroke-dasharray="4 5"/><g fill="#e5b685" font-family="system-ui,sans-serif" font-size="12" font-weight="650"><text x="54" y="76">SUNLIT RIDGE</text><text x="314" y="322" fill="#afd2dd">TERRAIN / SLOPE</text></g></g><g class="map-layer layer-architecture"><path d="M137 110 175 163 262 190 342 239 420 258 M175 163 223 97 M262 190 190 263 M342 239 365 129" fill="none" stroke="#9cd0d6" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/><g stroke="#efc693" stroke-width="2" fill="#263643"><rect x="128" y="101" width="18" height="18" rx="2" transform="rotate(45 137 110)"/><rect x="214" y="88" width="18" height="18" rx="2" transform="rotate(45 223 97)"/><rect x="356" y="120" width="18" height="18" rx="2" transform="rotate(45 365 129)"/></g><g fill="#85c4cd" stroke="#c0e8e7" stroke-width="1.4"><circle cx="175" cy="163" r="7"/><circle cx="262" cy="190" r="8"/><rect x="332" y="229" width="20" height="20" rx="4"/><circle cx="190" cy="263" r="8"/><rect x="410" y="248" width="20" height="20" rx="4"/></g><g fill="#dcecf0" font-family="system-ui,sans-serif" font-size="11.5" font-weight="650"><text x="145" y="99">SOLAR</text><text x="252" y="174">PMAD</text><text x="151" y="289">STORAGE</text><text x="352" y="228">HABITAT</text><text x="404" y="283">LOADS</text></g></g><g class="map-layer layer-risk"><circle cx="342" cy="239" r="86" fill="url(#risk-shade)"/><circle cx="342" cy="239" r="51" fill="none" stroke="#efb17f" stroke-dasharray="5 5" stroke-width="1.2"/><path d="M262 190 290 207" fill="none" stroke="#f0a476" stroke-width="5" stroke-dasharray="7 8"/><circle cx="290" cy="207" r="10" stroke="#efb17f" fill="#15222b" stroke-width="1.5"/><path d="M285 202l10 10m0-10-10 10" stroke="#efb17f" stroke-width="1.8"/><text x="306" y="192" fill="#f3bd9a" font-family="system-ui,sans-serif" font-size="12" font-weight="650">FAULT SCENARIO</text></g></g><g fill="none" stroke="#b5c8d3" stroke-width="1.1"><path d="M478 64v28m-8-20 8-8 8 8"/><path d="M40 350h52m-52-4v8m52-8v8"/></g><text x="474" y="56" fill="#b5c8d3" font-family="system-ui,sans-serif" font-size="10">N</text><g fill="#9ab1bf" font-family="system-ui,sans-serif" font-size="10"><text x="40" y="338">SCHEMATIC</text><text x="34" y="17">LUNAR SURFACE / CONCEPT LAYER</text><text x="414" y="17">NOT TO SCALE</text></g></svg>'''
    for name in ['map-title','map-desc','grid','risk-shade','frame']:
        svg=re.sub(r'(?<![A-Za-z0-9_-])'+name+r'(?![A-Za-z0-9_-])',prefix+'-'+name,svg)
    return svg
def explorer():
    layer=[('site','Site','Where can we build?','Lunar terrain is not a flat map. The model uses elevation and long-duration solar visibility to connect local geography to the practical siting of solar masts, habitation and landing infrastructure.',['Topography and remote horizon','Time-dependent Sun visibility','Site placement and accessibility']),
    ('architecture','Architecture','How do we get power there?','A design must connect generation, storage and critical loads through a distribution network. The chosen sites, generation capacities and routing decisions are optimized together.',['Hybrid sources and energy storage','PMAD and cable routing','Scalable load and infrastructure layout']),
    ('risk','Resilience','What happens when something fails?','The operational model replays candidate architectures over time and under uncertainty, including contingencies. A tail-risk metric captures the most consequential critical energy deficits, not just average performance.',['Chronological energy balance','Uncertainty and fault scenarios','Critical energy unserved · CVaR'])]
    return '''<div class="research-lab reveal" data-active="site"><div class="lab-visual">'''+lunar_svg()+'''<div class="lab-caption"><span>Conceptual architecture schematic</span><span>Not simulation data</span></div></div><div class="lab-right"><div class="lab-tabs" role="tablist" aria-label="Research layers">'''+''.join(f'<button type="button" role="tab" id="tab-{k}" data-layer="{k}" aria-controls="panel-{k}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}">{label}</button>' for i,(k,label,*_) in enumerate(layer))+'''</div>'''+''.join(f'<div class="lab-panel" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}" tabindex="0"><p class="indicator">{label}</p><h3>{head}</h3><p>{text}</p><ul>'+''.join(f'<li>{s}</li>' for s in bullets)+'</ul></div>' for k,label,head,text,bullets in layer)+'''</div></div>'''
def publication(p):
    return f'<article class="publication"><time datetime="{p["year"]}">{p["year"]}</time><div><h3>{esc(p["title"])}</h3><p>{esc(p["detail"])}</p></div><div class="pub-links">'+''.join(link(t,u,'mini-btn') for t,u in p['links'])+'</div></article>'
def bibliography(search=False,indices=None):
    out='<div data-bibliography>'
    if search:out+='''<label class="search-box"><svg viewBox="0 0 24 24" fill="none" stroke="#526270" stroke-width="1.8" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.8"/><path d="m15.7 15.7 5 5"/></svg><input type="search" data-search placeholder="Search title, year, topic…" aria-label="Search publications"></label><p class="meta" data-search-status aria-live="polite">4 publications</p>'''
    out+='<div class="publication-list">'+''.join(publication(PUBS[i]) for i in (indices if indices is not None else range(len(PUBS))))+'</div><p class="no-results" hidden>No matching publications. Try a different keyword.</p></div>'
    return out
def cards(projects,filter=True):
    out='<div data-filter-scope>'
    if filter:
        out+='<div class="filter-bar" aria-label="Filter projects">'+''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{label}</button>' for k,label in [('all','All projects'),('exploration','Human exploration'),('research','Research'),('instrumentation','Scientific instrumentation')])+f'<span class="filter-count" aria-live="polite">{len(projects)} projects</span></div>'
    out+='<div class="cards">'
    for p in projects:
        u=p['slug']+'.html'
        out+=f'''<article class="project-card reveal" data-category="{p["category"]}"><a class="card-img" href="{u}" aria-label="Explore {esc(p["short"])}"><span class="card-label">{esc(p["tag"])}</span>{img(p["image"],p["image_alt"],small=True)}</a><div class="card-info"><div class="meta">{esc(p["date"])}<span class="separator"></span>{esc(p["org"])}</div><h3><a href="{u}">{esc(p["short"])}</a></h3><p>{esc(p["card"])}</p>{link("Explore the project",u)}</div></article>'''
    return out+'</div></div>'
def stats():
    return '''<div class="stats reveal"><div><strong>13</strong><span>south-polar candidate regions</span></div><div><strong>20 yr</strong><span>mission simulation horizon</span></div><div><strong>5</strong><span>design objectives under study</span></div></div>'''
def feature():
    return '''<section class="section" id="current"><div class="wrap"><div class="feature"><div class="reveal"><div class="chapter-line"><span class="live-dot"></span> Current doctoral research</div><h2>How do we keep the lights on <span>on the Moon?</span></h2><p class="lede">A permanent lunar presence needs more than a lander and a handful of solar panels. Where we build, how much power we generate and how the infrastructure responds to failures are all deeply connected.</p><p class="muted">I am developing <strong>LUNA-AEGIS</strong>, a modelling and optimisation framework for designing resilient lunar power architectures. The goal is to make those decisions together, before the hardware is ever built.</p><div class="actions">'''+btn('Discover my PhD research','moonexploration.html')+btn('Research overview','research.html','outline')+'''</div></div><a class="feature-visual reveal" href="moonexploration.html" aria-label="Discover LUNA-AEGIS">'''+img('lunar-base','Conceptual view of a lunar outpost with solar power infrastructure',lazy=True,small=True)+'''<div class="feature-overlay"><div class="top"><span>Politecnico di Milano</span><span>Research in progress</span></div><div><strong>LUNA-AEGIS</strong><small>Conceptual lunar infrastructure visual · not a simulation result</small></div></div></a></div>'''+stats()+'''</div></section>'''
def bio():
    return f'''<section class="section dark2" id="about"><div class="wrap"><div class="bio-grid"><figure class="portrait-frame reveal">{img('jpl-selfie','Yann Sadou taking a selfie in front of the NASA sign at the Jet Propulsion Laboratory',small=True)}<figcaption><span>Yann Sadou</span><span>NASA Jet Propulsion Laboratory</span></figcaption></figure><div class="reveal">{eyebrow("A little about me")}<h2>Curiosity took me<br>quite a long way.</h2><p class="lede">I am French, originally from the Pyrenees, and space has been part of my imagination for as long as I can remember.</p><p>I studied mechanical engineering at Arts et Métiers, energy engineering in Madrid, and space systems at ISAE-SUPAERO. None of those was quite enough on its own: I wanted to understand how the hardware works, how energy flows through it, and how all the pieces fit together in a mission.</p><p>SEEDS took me on a journey through three European universities, working on a human Mars lander and a commercial space station. Then came Caltech, where I spent much of 2024 and 2025 in the laboratory: building optical setups, designing cryogenic hardware, and integrating detectors for the BICEP Array experiment. I learned a lot from the people who actually make those extraordinary instruments work.</p><p>Today, in Milan, I am bringing the systems view and hands-on engineering together in a PhD on lunar surface power. The thing I like most about engineering is that you can start with an ambitious idea and work, detail by detail, until it becomes something real.</p><div class="actions">{btn("View my background & CV","cv.html")}{btn("Find me on ORCID",ORCID,"outline")}</div></div></div><div class="pathway reveal"><div><time>Engineering studies</time><strong>Arts et Métiers & UPM</strong><p>Mechanical and energy engineering · France and Spain</p></div><div><time>2023–2024</time><strong>ISAE-SUPAERO / SEEDS XV</strong><p>Space systems, collaborative mission design and exploration</p></div><div><time>2024–2025</time><strong>Caltech</strong><p>Experimental instrumentation · JPL collaborations</p></div><div><time>2025–present</time><strong>Politecnico di Milano</strong><p>Aerospace Engineering PhD · ASTRA · ABB</p></div></div></div></section>'''
def homepage():
    title='Yann Sadou — Space Systems Engineer & PhD Researcher'
    s=home_flight()+affiliations()
    s+=feature()
    s+=sect('Projects I have worked on.','A selection of the things I have helped design, build, test and study — from planetary exploration concepts to hardware for some of the most sensitive detectors in astronomy.','Selected work','projects')+cards(PROJECTS)+ '<div class="actions">'+btn('See the full portfolio','projects.html','outline')+'</div>'+endsect()
    s+=bio()
    s+=sect('Selected publications.','Conference and journal papers from my collaborations in space systems and astrophysical instrumentation.','Research outputs','publications')+bibliography()+f'<div class="actions">{btn("Research & publications","research.html","outline")}{btn("ORCID profile",ORCID,"outline")}</div>'+endsect()
    s+=sect('There is more to life<br>than engineering.','Two parts of my life that have stayed remarkably constant, even while the cities and projects changed.','Beyond research',cls='section light-alt')+f'''<div class="beyond-grid"><a class="story-tile reveal" href="teaching.html">{img("csef","California Science and Engineering Fair judge badge")}<div><p class="kicker">Teaching & outreach</p><h3>Passing it on.</h3><p>Teaching mathematics, mentoring engineers and supporting students as they discover what they are capable of.</p><span class="text-link">Teaching & mentoring</span></div></a><a class="story-tile reveal" href="paintings.html">{img("art-universe","Digital painting of a cat watching the Solar System through a window")}<div><p class="kicker">Personal work</p><h3>Drawing the things I love.</h3><p>A small collection of my digital paintings, from cats and the Pyrenees to astronauts and galaxies.</p><span class="text-link">Visit the gallery</span></div></a></div>'''+endsect()
    s+=sect('A few moments from 2026.','Some of the experiences that have shaped this year of doctoral research.','Recent notes',cls='section dark2 tight')+'''<div class="recent-notes"><article><time>2026</time><h3>LUNA-AEGIS pilot study</h3><p>A first integrated architecture search across 13 south-polar regions, bringing the terrain, infrastructure and mission simulation models together.</p></article><article><time>2026 · Estoril</time><h3>European Space Power Conference</h3><p>Attending ESPC was an opportunity to exchange ideas with people working on electricity and space infrastructure from very different perspectives.</p></article><article><time>2026 · Milan</time><h3>NASA Space Apps Challenge</h3><p>Mentoring student teams during a weekend of collaborative, hands-on space projects.</p></article></div>'''+endsect()
    s+=sect('In conversation.','A couple of opportunities to talk about the path that led me here.','Interviews & media','medias')+'<div class="press-grid">'+''.join(f'<article class="press-item reveal"><p class="kicker">{esc(date)}</p><h3>{esc(name)}</h3><p>{esc(text)}</p>{link("Read the interview",url)}</article>' for date,name,text,url in PRESS)+'</div>'+endsect()
    s+=letterbox()
    page('index.html',title,'Yann Sadou, French space systems engineer and PhD researcher at Politecnico di Milano. Lunar power architectures, mission design and scientific instrumentation.','',s,'moon-rotation-poster')
def gallery(items, group):
    out='<div class="gallery">'
    for n,cap,kind in items:
        if n=='lunar-node-map':
            out+=f'<figure><div style="background:#132431;border-radius:7px;overflow:hidden;padding:7px;color:white">{lunar_svg('gallery-map')}</div><figcaption>{esc(cap)}</figcaption></figure>'
        else:
            out+=f'<figure class="{"wide" if kind=="wide" else ""}"><button type="button" class="{"contain" if kind=="contain" else ""}" data-gallery="{group}" data-lightbox="{media(n)}" data-caption="{esc(cap)}" aria-label="Enlarge: {esc(cap)}">{img(n,cap)}</button><figcaption>{esc(cap)}</figcaption></figure>'
    return out+'</div>'
def workstreams(items):
    return '<div class="workstreams">'+''.join(f'<article class="stream"><p class="kicker">{esc(k)}</p><h3>{esc(t)}</h3><p>{esc(x)}</p></article>' for k,t,x in items)+'</div>'
def timeline(items):
    return '<div class="timeline">'+''.join(f'<article><time>{esc(d)}</time><h3>{esc(t)}</h3><p>{esc(x)}</p></article>' for d,t,x in items)+'</div>'
def downloads(items):
    return '<div class="download-grid">'+''.join(f'<a class="download-card" href="assets/documents/{esc(u)}" target="_blank" rel="noopener"><span><strong>{esc(t)}</strong><small>{esc(k)}</small></span><b>View PDF</b></a>' for t,u,k in items)+'</div>'
def case(p,idx):
    if p['slug'] == 'moonexploration':
        page('moonexploration.html', 'LUNA-AEGIS | Yann Sadou',
             'Explore the terrain, electrical architectures and reliability modelling behind my doctoral work on lunar surface power.',
             'work', research_case(), 'moon-polar')
        return
    s=pagehero(p['tag'],esc(p['title']),esc(p['subtitle']),p['image'],f'{esc(p["date"])} &nbsp;·&nbsp; {esc(p["org"])}',breadcrumb='<a href="projects.html">Projects</a><span>/</span>'+esc(p['short']))
    s+='<div class="project-facts"><div class="wrap facts-grid">'+''.join(f'<div><span class="label">{esc(k)}</span><span class="value">{esc(v)}</span></div>' for k,v in p['facts'])+'</div></div>'
    blocks=[]
    for sectionid,t,paras in p['sections']:
        body=''.join(f'<p class="{"lede" if i==0 and sectionid=="question" else ""}">{esc(text)}</p>' for i,text in enumerate(paras))
        blocks.append((sectionid,t,body))
    if p.get('workstreams'):blocks.append(('workstreams','Main workstreams',workstreams(p['workstreams'])))
    if p.get('timeline'):blocks.append(('timeline','Project chronology',timeline(p['timeline'])))
    if p.get('gallery'):blocks.append(('gallery','From the project',gallery(p['gallery'],p['slug'])))
    if p['slug']=='mkids':
        vids=['ZemaxSimu','TestVideo']
        vv=''
        for v,cap in zip(vids,['Zemax optical path simulation','Laboratory optical alignment test']):
            if (M/(v+'.mp4')).exists():vv+=f'<figure><video controls playsinline preload="none" aria-label="{cap}"><source src="assets/media/{v}.mp4" type="video/mp4">Your browser does not support embedded video.</video><figcaption>{cap}</figcaption></figure>'
        if vv:blocks.append(('videos','In motion','<p>Two short clips from the original project: modelling the optical path and testing it in the laboratory.</p><div class="video-grid">'+vv+'</div>'))
    if p.get('downloads'):blocks.append(('documents','Technical documents','<p>The original end-of-studies report and presentation from the NEW-MUSIC optical design project.</p>'+downloads(p['downloads'])))
    if p.get('pubs') or p['slug']=='mkids':
        blocks.append(('publications','Related publications',bibliography(indices=p.get('pubs',[0,1]))))
    if p.get('links'):blocks.append(('links','Research affiliation','<p>Find out more about the department and university where this work is being carried out.</p><div class="actions">'+''.join(btn(t,u,'outline') for t,u in p['links'])+'</div>'))
    s+='<section class="section"><div class="wrap case-layout"><nav class="case-nav" aria-label="On this page"><p class="kicker">In this project</p>'+''.join(f'<a href="#{bid}">{esc(t)}</a>' for bid,t,_ in blocks)+'</nav><div class="case-content">'
    s+=''.join(f'<section class="case-section" id="{bid}"><h2>{esc(t)}</h2>{body}</section>' for bid,t,body in blocks)
    s+='</div></div></section>'
    nxt=PROJECTS[(idx+1)%len(PROJECTS)]
    s+=f'<section class="section tight light-alt"><div class="wrap next-project"><div>{eyebrow("Continue exploring")}<h3>{esc(nxt["title"])}</h3></div>{link("Next project: "+nxt["short"],nxt["slug"]+".html")}</div></section>'
    page(p['slug']+'.html',p['short']+' | Yann Sadou',p['card'],'work',s,p['image'])
def project_index():
    s=pagehero('Portfolio','Work across scales.','From the architecture of a lunar settlement to the microscopic connections inside a cryogenic detector: my projects have taken me from early mission studies to hands-on integration and testing.','orion',actions=btn('Explore selected projects','#portfolio'),breadcrumb='Projects')
    s+=sect('Selected engineering and research projects.','Use the filters to explore by discipline. Each project includes context, my contribution, and original images or documents where available.','Project portfolio','portfolio')+cards(PROJECTS)+endsect()
    s+=sect('A few other experiences.','Some of the projects that helped me develop my engineering fundamentals, before and alongside these major research programmes.','Earlier engineering',cls='section light-alt')+workstreams([
       ('CNES C’Space · 2020','Student rocket','Avionics, trajectory analysis and recovery support for an Arts et Métiers student mini-rocket project; successful launch.'),
       ('Universidad Politécnica de Madrid','Thermal energy storage','Thermal optimisation work involving phase-change materials during my energy engineering studies.'),
       ('ISAE-SUPAERO','Launcher control','Robust H∞ control study using an Ariane 5 launcher case.'),
       ('EUROAVIA Bordeaux','Student aerospace community','Helped establish a student association at Arts et Métiers to bring together students interested in aviation and space.')
    ])+endsect()
    page('projects.html','Projects | Yann Sadou','Selected aerospace engineering, mission architecture, instrumentation and research projects by Yann Sadou.','work',s,'orion')
    # Preserve the old public URL as a full, accessible alias with canonical metadata.
    page('projects2.html','Projects | Yann Sadou','Selected aerospace engineering and research projects by Yann Sadou.','work',s,'orion',HOME+'projects.html')
def research():
    s=pagehero('Research','Engineering for exploration.','My current research is about the resilient power infrastructure required for sustained human presence on the Moon. It draws on the systems engineering, energy modelling and hardware integration I learned in earlier projects.','lunar-base',actions=btn('LUNA-AEGIS project','moonexploration.html')+btn('Publications','#publications','outline'),breadcrumb='Research')
    s+=feature()
    s+=sect('My approach.','The framework ties physical constraints and mission-level decisions together. This interactive diagram gives a simplified view of the modelling layers.','Methodology',cls='section tight dark')+explorer()+endsect()
    s+=sect('Research themes.','I am particularly interested in the problems that sit at the intersection of several engineering disciplines.','Research interests')+workstreams([('Lunar infrastructure','Hybrid power architectures','Distributed power generation, storage, microgrids, power management and distribution (PMAD), and evolving ISRU-coupled loads.'),('Mission systems','Architecture and optimisation','Multi-objective design space exploration, mission feasibility and coupling decisions across subsystems.'),('Hardware','Instrument integration & validation','Electrical, mechanical and thermal interfaces; optical and RF characterization; and reliability-minded integration.'),('Operations','Autonomy and resilience','Uncertainty, failure recovery, critical-load availability, and infrastructure that adapts over time.')])+endsect()
    s+=sect('Publications & conference papers.','Selected co-authored publications, with stable DOI or preprint links where available.','Bibliography','publications',cls='section light-alt')+bibliography(True)+f'<div class="actions">{btn("Visit ORCID",ORCID,"outline")}</div>'+endsect()
    page('research.html','Research & Publications | Yann Sadou','Research on hybrid lunar surface power, design-space exploration, space systems and scientific instrumentation.','research',s,'lunar-base')
def teaching():
    s=pagehero('Teaching & outreach','Good engineering starts with curiosity.','I started tutoring while I was still a student myself. Years later, helping people understand something they did not think they could do is still one of my favourite things.','pyrenees',breadcrumb='Teaching & outreach')
    s+=sect('I learned as much<br>from teaching as I taught.','There is something incredibly rewarding about finding the right explanation for a student. The same skill matters in engineering: a complicated idea only becomes useful once other people understand it.','Education & mentoring')
    experiences=[
     ('Mathematics teacher','Sainte Claire Middle School · Dieupentale, France','I taught mathematics to seventh- and eighth-grade pupils for three months. Having responsibility for a real classroom was a completely different experience from tutoring one student: you have to understand where each person is starting from, maintain a sense of structure, and find ways to keep them engaged. It taught me patience and how important encouragement can be.'),
     ('Science fair judge and division representative','California Science & Engineering Fair · 2025','I evaluated projects in the senior Mechanical / Applied Structures division. It was genuinely exciting to see what the students had built, and to discuss the reasoning behind their designs. I contributed to the division deliberations and gave feedback on experimental validation and communication.'),
     ('STEM tutoring and academic mentoring','Mathematics, physics and engineering sciences','I have tutored students for many years, including engineering students and preparatory-class students. I try to find the intuition first, then build the mathematical rigour around it.'),
     ('Mentoring engineers heading abroad','American Friends of Arts et Métiers (AFAM) and students from my alma maters','I share lessons from my studies in different countries and my time at Caltech with students aiming for international aerospace and research opportunities. We discuss applications, internships, networking, interviews and how to find a direction that genuinely suits them.'),
     ('NASA Space Apps Challenge','Milan · 2026','I joined the Milan event as a mentor, supporting student teams as they turned ambitious concepts into functioning projects over a weekend. It was a wonderful reminder of how much a small team can accomplish in a short time when it shares a sense of purpose.')
    ]
    s+='<div class="experience-grid">'+''.join(f'<article class="experience-card reveal"><p class="meta">{esc(sub)}</p><h3>{esc(t)}</h3><p>{esc(x)}</p></article>' for t,sub,x in experiences)+'</div>'+endsect()
    s+='<section class="section tight light-alt"><div class="wrap feature"><div>'+eyebrow('Supporting the next generation')+'<h2>A small bit of advice can change a lot.</h2><p class="lede">If you are applying to an international programme, looking for a research internship, or need an outside view of a technical project, I remember how difficult it can be to know where to begin.</p><p class="muted">Feel free to reach out with a little context about yourself and what you are trying to do.</p><div class="actions">'+btn('Contact me','mailto:'+EMAIL)+btn('AFAM interview',PRESS[1][-1],'outline')+'</div></div><figure class="portrait-frame" style="max-width:none"><div class="gallery" style="grid-template-columns:1fr;margin:0"><figure><button data-gallery="outreach" data-lightbox="'+media('csef')+'" data-caption="My judge badge at the California Science & Engineering Fair, 2025." aria-label="Enlarge CSEF image">'+img('csef','California Science and Engineering Fair badge')+'</button><figcaption>California Science & Engineering Fair, 2025.</figcaption></figure></div></figure></div></section>'
    page('teaching.html','Teaching & Outreach | Yann Sadou','Teaching mathematics, research and engineering mentoring, student science fair judging, and aerospace outreach.','teaching',s,'csef')
def artcard(name,title,year,caption,group='personal'):
    return f'<article class="art-card reveal"><button class="art-button" type="button" data-gallery="{group}" data-lightbox="{media(name)}" data-caption="{esc(title+" · "+year+". "+caption)}" aria-label="Enlarge {esc(title)}">{img(name,title)}</button><h3>{esc(title)}</h3><p class="meta">{esc(year)} · Digital painting</p><p>{esc(caption)}</p></article>'
def paintings():
    s=pagehero('Art & paintings','A different kind of work.','I have always loved drawing and painting, although it is not something I do for a living. Here are some of my digital paintings and creative projects — a little collection of the things that catch my imagination.','art-galaxy',breadcrumb='Art & paintings')
    s+=sect('Personal paintings.','Most of these were made in Procreate. Some are inspired by space, some by home, and some just by cats being cats. Select an artwork to see it in full.','The gallery','gallery')+'<div class="art-grid">'+''.join(artcard('art-'+n,t,y,c) for n,t,y,c in ART)+'</div>'+endsect()
    s+=sect('Designing for a mission.','A visual identity can help a team communicate a project in a memorable way. I had a lot of fun turning the ideas behind our SEEDS work into logos.','Project artwork',cls='section light-alt')+'<div class="art-projects">'+artcard('seeds-logo','SEEDS XV','2023','I wanted the helmet of an astronaut to reflect both missions: the HEMERA lander in front and the ECLIPSE station behind. The flags represent the three host countries.','mission')+artcard('station-logo','ECLIPSE','2023','I chose a simple black-and-white eclipse motif inspired by the visual identity of the emerging commercial space sector.','mission')+'</div>'+endsect()
    page('paintings.html','Art & Paintings | Yann Sadou','Digital paintings by Yann Sadou, including space-inspired art, landscapes and mission identities.','art',s,'art-galaxy')
def cv():
    s=pagehero('Curriculum vitae','An engineer across disciplines.','A short overview of my academic and research background, along with my existing downloadable CV.','caltech-portrait',actions=btn('Download CV (PDF)','assets/documents/Yann-Sadou-CV.pdf',extra='download')+btn('View PDF','assets/documents/Yann-Sadou-CV.pdf','outline','target="_blank" rel="noopener"'),breadcrumb='CV & background')
    def rows(items):return ''.join(f'<div class="cv-row"><time>{esc(d)}</time><div><strong>{esc(t)}</strong><p>{esc(x)}</p></div></div>' for d,t,x in items)
    s+='<section class="section"><div class="wrap cv-layout"><aside class="cv-actions">'+img('portrait','Yann Sadou',lazy=True)+'<h3>Yann Sadou</h3><p>Space systems engineer<br>PhD researcher · Milan, Italy</p>'+btn('Download CV (PDF)','assets/documents/Yann-Sadou-CV.pdf',extra='download')+btn('View CV in browser','assets/documents/Yann-Sadou-CV.pdf','outline','target="_blank" rel="noopener"')+btn('ORCID',ORCID,'outline')+'<p style="font-size:.8rem;margin-top:16px">The downloadable PDF is the version included in my original portfolio. The overview on this page reflects my current research background.</p></aside><div><div class="cv-block"><h2>Research & experience</h2>'+rows([('Nov 2025–present','PhD Researcher · Politecnico di Milano','Aerospace Engineering, ASTRA group. Digital twins and optimisation of hybrid lunar surface power architectures with ABB.'),('2025','Research Assistant · Caltech, BICEP Array','Detector module testing, micro-wirebonding, optical and electrical characterization, focal-plane integration.'),('2024–2025','Researcher · Caltech, Golwala group','Cryogenic detector technology: dilution-fridge integration, optical reconstruction and MKID instrumentation.'),('Apr–Oct 2023','SEEDS XV · ESA / ASI / CNES programme','EDL and electrical power work for a crewed Mars lander; techno-economic study for a European commercial space station.'),('Earlier / ongoing','Mathematics teacher and STEM mentor','Classroom teaching, private tutoring, academic mentoring and outreach.')])+'</div><div class="cv-block"><h2>Education</h2>'+rows([('2025–present','PhD in Aerospace Engineering · Politecnico di Milano','Department of Aerospace Science and Technology · ASTRA.'),('2023–2024','Advanced Master · ISAE-SUPAERO','Space Systems Engineering · Toulouse; Excellence Award finalist.'),('Prior studies','MSc in Energy Engineering · Universidad Politécnica de Madrid','International double-degree with Arts et Métiers.'),('Prior studies','Diplôme d’ingénieur · Arts et Métiers ParisTech','Mechanical and energy engineering, following CPGE PCSI–PSI.')])+'</div><div class="cv-block"><h2>Areas of expertise</h2>'+workstreams([('Systems','Architecture & trade studies','Mission design, requirements, electrical power, PMAD, modelling and multi-objective optimisation.'),('Engineering','Hardware & integration','Mechanical CAD, thermal analysis, cryogenics, optics, RF interconnects and experimental test.'),('Software','Computational modelling','Python, MATLAB, numerical simulation, data analysis, SPICE and SysML/MBSE.'),('Languages','International communication','French, English, Spanish, Italian and Occitan.')])+'</div></div></div></section>'
    page('cv.html','CV & Academic Background | Yann Sadou','Academic background and engineering experience of Yann Sadou, space systems engineer and aerospace PhD researcher.','cv',s,'portrait')

def photography():
    page('photography.html', 'Photography & Astrophotography | Yann Sadou',
         'Travel photography and astrophotography by Yann Sadou. Explore the trip albums and night-sky photographs.',
         'photos', photography_page(OUT), 'photography-share')

if sys.argv[1:] == ['--photos-only']:
    photography()
    sys.exit(0)

homepage()
project_index()
research()
teaching()
paintings()
photography()
cv()
for i,p in enumerate(PROJECTS):case(p,i)
# Deliberate 404 page, full navigation and links, no external dependencies.
page('404.html','Page not found | Yann Sadou','Return to the Yann Sadou academic portfolio.','',pagehero('404 · Off trajectory','We seem to have lost the signal.','The page you were looking for may have moved. The main portfolio and current research are still here.',actions=btn('Back to homepage','index.html')+btn('Browse the projects','projects.html','outline')))
paths=['','projects.html','research.html','cv.html','teaching.html','paintings.html','photography.html']+[p['slug']+'.html' for p in PROJECTS]
OUT.joinpath('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+HOME+p+'</loc></url>\n' for p in paths)+'</urlset>\n')
OUT.joinpath('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+HOME+'sitemap.xml\n')
OUT.joinpath('.nojekyll').write_text('')
