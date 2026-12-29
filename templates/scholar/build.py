"""Run python build.py to update the two pages in site/."""
VERSION='Mathfolio Scholar v1.4'
from pathlib import Path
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
if not d['demo'] and re.search(r'example\.(org|edu|com)|Example University|Sora Vale|\[Sample\]',json.dumps(d),re.I):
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
contact = f'<div class="direct"><a href="mailto:{email}"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="m3 6 9 7 9-7"/></svg>{email}</a>'
if phone:
    number = re.sub('[^0-9+]', '', phone)
    contact += f'<a href="tel:{number}"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><path d="M3 4Q3 2 5 2H8L10 8 7.5 10Q10 15 14 16.5L16 14 22 16V19Q22 22 19 22C10 21 3 13 3 4Z"/></svg>{t(phone)}</a>'
contact += '</div>'
profiles=''.join(link(url,label+' ↗') for label,url in d['profiles'].items() if url)
education=dates(d['education'])
positions=dates(d['positions'])
role=t(d['role'])
institution=t(d['institution'])
address=t(d['address'])
footer_address = '<address><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>'+address+'</address>' if address.strip() else ''
years=''.join(f'<option>{y}</option>' for y in sorted({p['year'] for p in papers.values()},reverse=True))
demo='<meta name="robots" content="noindex,nofollow">' if d['demo'] else ''
notice='<div style="text-align:center;font-size:14px;padding:12px">Demo · Fictional profile and publications</div>' if d['demo'] else ''
head=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">{demo}
<meta name="generator" content="{VERSION}"><link rel="stylesheet" href="style.css?v=1.4-contact">'''

theme=d['theme']
if theme not in ('A','B','C'):
    raise ValueError('Choose theme A, B or C.')
def record(p):
    sources=''
    for label,url in p['links'].items():
        if url:
            sources+=f'<div class="source">{link(url,label+" ↗")}<span tabindex="0">{t(url)}</span></div>'
    return f'''<li id="paper-{p['id']}" data-title="{t(p['title'])}" data-year="{p['year']}">
<h4><button class="paper-toggle" aria-pressed="false">{t(p['title'])}</button></h4>
{t(p['authors'])}<br><em>{t(p['venue'])} · {p['year']}</em>{sources}</li>'''

home=f'''<aside><h2>{role}</h2><p>{institution}</p><p>{address}</p>{mail}
</aside>
<div class="overview"><section id="research"><h2>Research interests</h2>'''
toc=[('research','Research interests')]
for i,topic in enumerate(d['topics']):
    title=t(topic['title'])
    home+=f'<section id="topic-{i}"><h3><span>{title}</span></h3>'
    if topic.get('summary'):
        home+=f'<p>{t(topic["summary"])}</p>'
    home+='<ul>'
    for n in sorted(topic['papers'], key=lambda n: papers[n]['year'], reverse=True):
        p=papers[n]
        stamp=str(p['year'])+(' · Preprint' if p['venue']=='Preprint' else '')
        home+=f'<li><a href="publications.html#paper-{n}">{t(p["title"])} <small>{stamp}</small></a></li>'
    home+='</ul></section>'
home+='<a class="more" href="publications.html">All publications →</a></section>'
if d['events']:
    toc.append(('events','Events'))
    home+='<section id="events"><h2>Events</h2>'
    for i,y in enumerate(sorted(d['events'],reverse=True)):
        home+='<details'+(' open' if i==0 else '')+'><summary>'+t(y)+' events</summary>'+event_rows(d['events'][y])+'</details>'
    home+='</section>'
home+=f'''</div><aside class="career"><section id="education"><h2>Education</h2>{education}</section>
<section id="positions"><h2>Academic Appointments</h2>{positions}</section></aside>'''
toc.extend([('education','Education'),('positions','Academic Appointments')])
groups=[('preprints','Preprints'),('published','Published papers')]
def jumps(rows):
    return ''.join(f'<a class="sub" href="#{key}">{label}</a>' for key,label in rows)
pub=f'''<h2>Publications</h2><div class="filters" role="search">
<input id="query" type="search" aria-label="Search" placeholder="Title, author, journal, year or DOI">
<select id="year" aria-label="Year"><option value="">All years</option>{years}</select>
<button id="clear">Reset</button></div><div class="jump">{jumps(groups)}<output aria-live="polite"></output></div>'''
for k,label in groups:
    pub+=f'<section id="{k}"><h3>{label}</h3><ol>'+''.join(map(record,papers_for(k=='preprints')))+'</ol></section>'
pub+='<script defer src="filter.js?v=1.4"></script>'
pages=[('index','Home',home,toc),('publications','Publications',pub,groups)]
for key,title,body,rows in pages:
    nav=menu=''
    for slug,label,_,_ in pages:
        flag=' aria-current="page"' if slug==key else ''
        a=f'<a href="{slug}.html"{flag}>{label}</a>'
        nav+=a
        menu+=a+(jumps(rows) if flag else '')
    html=head+f'''<title>{name} | {title}</title><script>window.startTheme="{theme}"</script>
<script src="colors.js?v=1.4"></script></head><body class="{key}">
<header><div class="mast"><h1><a href="index.html">{name}</a></h1><nav aria-label="Main">{nav}</nav></div></header>
<div class="reading" tabindex="0" role="region" aria-label="Page content"><main>{body}</main><div class="reading-strip" aria-hidden="true"></div>
<footer id="contact"><h2>Contact</h2>{contact}{footer_address}<div id="academic-links">{profiles}</div>{notice}</footer></div>
<button id="colors-toggle" popovertarget="colors" hidden></button><div id="colors" popover aria-label="Theme"></div>
<button class="contents-trigger" popovertarget="contents" aria-label="Contents"><span>☰　Contents</span><svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M2 4h14M2 9h14M2 14h14"/></svg></button><nav id="contents" popover aria-label="Contents">{menu}<a href="#contact">Contact</a></nav>
<script>const menu=document.querySelector('#contents');menu.onclick=e=>{{if(e.target.closest('a'))menu.hidePopover()}}</script>
</body></html>'''
    if key=='publications':
        html = runpy.run_path(str(root/'bibtex.py'))['embed'](html, d['papers'], 'scholar')
    html = html.replace('</body>', (root/'katex.html').read_text(encoding='utf8')+'</body>', 1)
    (site/(key+'.html')).write_text(html,encoding='utf8')
print('Updated site/index.html and site/publications.html')
