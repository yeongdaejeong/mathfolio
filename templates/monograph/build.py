"""Run python build.py to update the one-page site."""
VERSION='MathFolio Monograph v1.3'
from pathlib import Path
from datetime import date
from html import escape
from urllib.parse import urlsplit
import json, re, runpy

root = Path(__file__).resolve().parent
site = root / 'site'
d = json.loads((root / 'profile.json').read_text(encoding='utf-8-sig'))
if d['template'] != VERSION:
    raise ValueError('Wrong template or version. Check profile.json.')
if type(d['demo']) is not bool:
    raise ValueError('demo must be true or false')
if not d['demo'] and re.search(r'example\.(org|edu|com)|Sample Institute|Theo Linden|\[Sample\]',json.dumps(d),re.I):
    raise ValueError('Replace the sample content before publishing.')

def t(s):
    return escape(str(s))

def link(url, label):
    if not url:
        return t(label)
    parts = urlsplit(url)
    if parts.scheme not in ('https','http') or not parts.hostname or re.search(r'\s',url):
        raise ValueError('Expected a complete web URL: '+url)
    return f'<a href="{t(url)}">{t(label)}</a>'

def dates(rows):
    return '<dl>'+''.join(f'<dt>{t(date)}</dt><dd>{t(item)}</dd>' for date,item in rows)+'</dl>'

def event_rows(events):
    return '<dl>'+''.join(f'<dt>{t(date)}</dt><dd>{link(url,title)}<small>{t(place)}</small></dd>' for date,title,place,url in events)+'</dl>'

def papers_for(preprint):
    return sorted((p for p in papers.values() if (p['venue']=='Preprint')==preprint),
                  key=lambda p:-p['year'])

def links(p):
    return ' · '.join(link(url,label+' ↗') for label,url in p['links'].items() if url)

papers = {}
for p in d['papers']:
    n = p['id']
    if type(n) is not int or n<1 or n in papers:
        raise ValueError('Invalid or duplicate paper id: '+str(n))
    if type(p['year']) is not int or not 1000<=p['year']<=9999:
        raise ValueError('Invalid year for paper '+str(n))
    papers[n]=p
if not d['topics']:
    raise ValueError('Add at least one topic.')
for topic in d['topics']:
    for n in topic['papers']:
        if type(n) is not int or n not in papers:
            raise ValueError('Unknown paper id: '+str(n))

name=t(d['name'])
if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',d['email']):
    raise ValueError('Check email')
email=t(d['email'])
mail=f'<a href="mailto:{email}">{email}</a>'
phone = d.get('phone','').strip()
contact = mail
if phone:
    number = re.sub('[^0-9+]', '', phone)
    contact += f' · <a href="tel:{number}">{t(phone)}</a>'
profiles=''.join(link(url,label+' ↗') for label,url in d['profiles'].items() if url)
education=dates(d['education'])
positions=dates(d['positions'])
role=t(d['role'])
institution=t(d['institution'])
address=t(d['address'])
years=''.join(f'<option>{y}</option>' for y in sorted({p['year'] for p in papers.values()},reverse=True))
demo='<meta name="robots" content="noindex,nofollow">' if d['demo'] else ''
notice='<div style="text-align:center;font-size:14px;padding:12px">Demo · Fictional profile and publications</div>' if d['demo'] else ''
head=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">{demo}
<meta name="generator" content="{VERSION}"><link rel="stylesheet" href="style.css?v=1.3">'''

def picture(file,alt):
    if not file:
        return ''
    if not re.fullmatch(r'[\w.-]+\.(png|jpg|jpeg|webp|svg)',file,re.I) or not (site/'media'/file).is_file():
        raise ValueError('Check site/media/ and the image filename: '+file)
    return f'<img src="media/{t(file)}" alt="{t(alt)}">'

edition = d.get('edition', 'auto')
year_tag = (f'<span data-current-year>{date.today().year}</span>' if edition == 'auto'
            else f'<span>{t(edition)}</span>')
photo=picture(d['portrait'],d['name'])
if not photo:
    photo='<div class="monogram">'+t(''.join(w[0] for w in d['name'].split()[:3]))+'</div>'
first=next((link(url,label) for label,url in d['profiles'].items() if url),'')
html=head+f'''<title>{name} | Home</title></head><body class="h" id="home">
<div class="running"><span>{t(d['short'])}</span><span>{t(d['field'])}</span>{year_tag}</div>
<header><div><div class="label">{t(d['department'])}</div><a class="name" href="#home">{name}</a>
<div class="role">{role} · {institution}</div></div><span class="sample">{t(d['short'])}</span></header>
<nav aria-label="Main"><a href="#home">Home</a><a href="#research">Research</a><a href="#publications">Publications</a><a href="#events">Events</a><a href="#contact">Contact</a></nav>
<main><div class="intro"><aside><figure>{photo}</figure></aside><section><h1 id="about">About Me</h1><p>{t(d['about'])}</p>
<p class="quick-links">{mail}{' · '+first if first else ''}</p></section></div>
<section id="research"><h1>Research Interests</h1><div class="topics" role="tablist" aria-label="Research interests">'''
panels=''
for i,topic in enumerate(d['topics']):
    html+=f'''<button type="button" role="tab" id="topic-{i}" aria-selected="{str(i==0).lower()}" tabindex="{-1 if i else 0}" aria-controls="result-{i}">{t(topic['title'])}</button>'''
    panels+=f'''<div class="finding" role="tabpanel" id="result-{i}" aria-labelledby="topic-{i}" tabindex="0"{' hidden' if i else ''}>
<h2 class="research-heading">Main Results</h2><h3 class="result-title">{t(topic['heading'])}</h3><p>{t(topic['summary'])}</p>'''
    for file,alt in topic['images']:
        panels+=f'<figure class="excerpt"><a target="_blank" rel="noopener" href="media/{t(file)}">{picture(file,alt)}</a></figure>'
    if topic['statement']:
        panels+='<figure class="excerpt statement">'+t(topic['statement'])+'</figure>'
    if topic['citation']:
        panels+='<div class="source"><p class="reference">'+link(topic['url'],topic['citation'])+'</p></div>'
    if topic['papers']:
        panels+='<h2 class="research-heading">Related Work</h2><ul class="related">'
        for n in topic['papers']:
            p=papers[n]
            panels+=f'''<li><time>{p['year']}</time><div>{t(p['title'])}<div class="byline">{t(p['authors'])}　{links(p)}</div></div></li>'''
        panels+='</ul>'
    panels+='</div>'
html+=f'''</div>{panels}</section><section id="publications" class="publications"><h1>Publications</h1>
<div class="tools"><input type="search" aria-label="Search publications" placeholder="Title, author, journal or DOI"><select aria-label="Publication year"><option value="">All years</option>{years}</select><button>Reset</button><output aria-live="polite"></output></div>
<div class="links"><a href="#preprints">Preprints</a><a href="#published">Published papers</a></div>'''
for k,label in [('preprints','Preprints'),('published','Published papers')]:
    html+=f'<section id="{k}"><h2>{label}</h2>'
    for p in papers_for(k=='preprints'):
        html+=f'''<article id="paper-{p['id']}" data-year="{p['year']}"><h3>{t(p['title'])}</h3>
<div>{t(p['authors'])}</div><em>{t(p['venue'])} · {p['year']}</em>　{links(p)}</article>'''
    html+='</section>'
html+=f'''</section><section id="events"><h1>Events</h1>{event_rows(d['events'])}</section>
<section id="contact"><h1>Contact</h1><dl class="address"><dt>Contact</dt><dd>{contact}</dd><dt>Address</dt><dd>{address}</dd></dl>
<h2>Research Profiles</h2><div class="academic-links">{profiles}</div>
<h2>Education</h2>{education}<h2>Academic Appointments</h2>{positions}</section></main>
<footer>{link(d['institution_url'],institution)}{notice}</footer><script src="reading.js?v=bulk1"></script></body></html>'''
html=html.replace('</head>', '<style>@media screen and (max-width:760px){body.h nav.is-stuck{width:100%;margin-left:0;margin-right:0;box-sizing:border-box;padding-left:6vw;padding-right:6vw}}</style></head>', 1)
html = runpy.run_path(str(root/'bibtex.py'))['embed'](html, d['papers'], 'monograph')
html = html.replace('</body>', (root/'katex.html').read_text(encoding='utf8')+'</body>', 1)
(site/'index.html').write_text(html,encoding='utf8')
print('Updated site/index.html')
