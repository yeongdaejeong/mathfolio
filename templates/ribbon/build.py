"""Build the self-contained Ribbon website using only the Python standard library."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import base64, json, re, runpy

root = Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding="utf-8-sig")

d = json.loads(read("profile.json"))
def require(ok, message):
    if not ok:
        raise ValueError(message)

require(d["template"] == "Mathfolio Ribbon v1.2", "Check template version")
require(type(d["demo"]) is bool, "demo must be true or false")
if not d["demo"]:
    require(not re.search(r'example\.(org|com|edu)|Sample Institute|Mira Han|\[Sample\]|Journal of Sample Mathematics', json.dumps(d), re.I),
            "Replace the fictional profile, contact links, papers and citations before publishing.")
require(d["name"].strip() and d["topics"], "Enter a name and at least one research topic")
require(re.fullmatch(r"[^@\s?&#]+@[^@\s?&#]+\.[^@\s?&#]+", d["email"]), "Check email")

def txt(value):
    return escape(str(value))

def link(url, label):
    if not url:
        return txt(label)
    parts = urlsplit(url)
    require(parts.scheme in ("https","http") and parts.hostname and not re.search(r'[\s\\]',url), "Invalid URL: "+url)
    return f'<a href="{txt(url)}" target="_blank" rel="noopener">{txt(label)}</a>'

def media(filename, video=False):
    types = {"mp4":"video/mp4","webm":"video/webm"} if video else {
        "png":"image/png","jpg":"image/jpeg","jpeg":"image/jpeg","webp":"image/webp","svg":"image/svg+xml","gif":"image/gif"}
    ext = filename.rsplit(".",1)[-1].lower()
    path = root/"media"/filename
    require(ext in types and re.fullmatch(r'[\w .-]+', filename) and path.is_file() and not path.is_symlink(), "Check media file: "+filename)
    return "data:"+types[ext]+";base64,"+base64.b64encode(path.read_bytes()).decode()

papers = {}
for paper in d["papers"]:
    key=paper["id"]
    require(type(key) is int and key>0 and key not in papers, "Invalid or duplicate paper ID: "+str(key))
    require(type(paper["year"]) is int and 1000<=paper["year"]<=9999, "Check year: "+str(key))
    for field in ("title","authors","venue"):
        require(isinstance(paper[field],str) and paper[field].strip(), "Check "+field+" for paper "+str(key))
    paper["links"]={k:v for k,v in paper["links"].items() if v}
    for k,v in paper["links"].items():
        link(v,k)
    papers[key]=paper

def related(ids):
    if not ids:
        return ""
    rows=[]
    for key in ids:
        require(type(key) is int and key in papers, "Unknown topic paper ID: "+str(key))
        p=papers[key]
        title=link(next(iter(p["links"].values()),""),p["title"])
        rows.append(f'<li><time>{p["year"]}</time><div>{title}<div class="byline">{txt(p["authors"])} · {txt(p["venue"])}</div></div></li>')
    return '<h2 class="research-heading">Related Work</h2><ul class="related">'+''.join(rows)+'</ul>'

def topic_html(i,topic):
    parts=[f'<div role="tabpanel" id="result-{i}" aria-labelledby="topic-{i}" class="finding" tabindex="0"{" hidden" if i else ""}>',
           '<h2 class="research-heading">Main Results</h2>',
           f'<h3>{txt(topic["heading"])}</h3><p>{txt(topic["summary"])}</p>']
    anim=topic.get("animation","")
    require(anim in ("","standing-wave"), "Unknown animation: "+anim)
    if anim:
        parts.append(read("wave.html"))
    if topic.get("video"):
        parts.append(f'<video controls playsinline preload="metadata" aria-label="{txt(topic["heading"])}" src="{media(topic["video"],True)}"></video>')
    for filename,alt in topic.get("images",[]):
        parts.append(f'<button class="zoom" aria-label="Enlarge {txt(alt)}"><img src="{media(filename)}" alt="{txt(alt)}"></button>')
    if topic.get("statement"):
        parts.append(f'<p class="statement">{txt(topic["statement"])}</p>')
    if topic.get("citation"):
        parts.append('<p class="source">'+link(topic.get("url",""),topic["citation"])+'</p>')
    parts.extend([related(topic.get("papers",[])),"</div>"])
    return ''.join(parts)

tabs=''.join(f'<button role="tab" id="topic-{i}" aria-controls="result-{i}">{txt(topic["title"])}</button>' for i,topic in enumerate(d["topics"]))
research=f'<div class="research-tools"><div class="topics" role="tablist" aria-label="Research topics">{tabs}</div><div class="section-jumps"></div></div>'
research+=''.join(topic_html(i,row) for i,row in enumerate(d["topics"]))
role=' · '.join(filter(None,[txt(d["role"]),link(d.get("institution_url",""),d["institution"])]))
intro=f'<p class="intro">{role}</p>'+''.join(f'<p class="intro">{txt(line)}</p>' for line in d["about"].splitlines() if line.strip())
if d.get("portrait"):
    portrait=f'<img class="portrait" src="{media(d["portrait"])}" alt="{txt(d.get("portrait_alt") or d["name"])}">'
else:
    initials=''.join(word[0] for word in d["name"].split()[:2]).upper()
    portrait=f'<div class="portrait initials" aria-hidden="true">{txt(initials)}</div>'

bio=''
for field,heading in [('education','Education'),('positions','Academic Appointments')]:
    if d.get(field):
        bio+=f'<h2>{heading}</h2><dl>'+''.join(f'<dt>{txt(date)}</dt><dd>{txt(line)}</dd>' for date,line in d[field])+'</dl>'
if d.get("events"):
    bio+='<h2>Events</h2><dl>'+''.join(f'<dt>{txt(date)}</dt><dd>{link(url,title)}{" · "+txt(place) if place else ""}</dd>' for date,title,place,url in d["events"])+'</dl>'
email=txt(d["email"])
contact=f'<div class="direct"><a href="mailto:{email}">{email}</a>'
if d.get("phone"):
    number=re.sub('[^0-9+]','',d["phone"])
    contact+=f'<a href="tel:{number}">{txt(d["phone"])}</a>'
contact+='</div>'
address=' · '.join(filter(None,[link(d.get("department_url",""),d.get("department","")),txt(d["address"])]))
contact+=f'<address>{address}</address>'
profiles=''.join(link(url,label) for label,url in d["profiles"].items() if url)
if profiles:
    contact+='<div class="academic-links">'+profiles+'</div>'
values=dict(name=txt(d["name"]),intro=intro,portrait=portrait,research=research,bio=bio,contact=contact,
    papers=json.dumps(d["papers"],ensure_ascii=False).replace("<",r"\u003c"),
    style=read("style.css"),script=read("main.js"),
    robots='<meta name="robots" content="noindex,nofollow">' if d["demo"] else '',
    notice='<small>Demo · Fictional profile and publications</small>' if d["demo"] else '')
html=re.sub(r"\{\{(\w+)\}\}",lambda m:values[m[1]],read("layout.html.in"))
if not bio:
    html=html.replace('<a href="#more">More Info</a>','')
if not papers:
    html=html.replace('<a href="#publications">Publications</a>','')
html = runpy.run_path(str(root/'bibtex.py'))['embed'](html, d['papers'], 'ribbon')
html = html.replace('</body>', (root/'katex.html').read_text(encoding='utf8')+'</body>', 1)
(root/"site").mkdir(exist_ok=True)
(root/"site/index.html").write_bytes(html.encode("utf8"))
print("Built site/index.html",len(d["topics"]),"topics,",len(papers),"papers")
