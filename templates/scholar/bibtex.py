"""Embed a self-contained BibTeX dialog. No network access at runtime."""
import re, json
from urllib.parse import urlsplit

def tex(value):
    symbols = {'\\':r'\textbackslash{}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','–':'--','—':'---'}
    return ''.join(symbols.get(c, '\\'+c if c in r'&%$_#{}' else c) for c in str(value))

def title_tex(text):
    # Preserve math delimiters and LaTeX commands; escape ordinary prose.
    parts = re.split(r'(\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|\$[^$]+\$)', text, flags=re.S)
    return ''.join((part if part.startswith('$') else '$'+part[2:-2]+'$') if i%2 else tex(part)
                   for i,part in enumerate(parts))

def entry(p):
    if p.get('bibtex'):
        return p['bibtex'].strip()
    links = p.get('links',{})
    urls = [s for s in links.values() if s]
    doi = next((urlsplit(s).path.lstrip('/') for s in urls if urlsplit(s).hostname in ('doi.org','dx.doi.org')),None)
    arxiv = next((s.split('/abs/')[-1] for s in urls if 'arxiv.org/abs/' in s),None)
    pre = p['venue'].lower().strip()=='preprint'
    authors = p['authors']
    if ', ' in authors and ' and ' in authors and ', ' not in authors.split(' and ')[-1]:
        authors = re.sub(r', (?:and )?', ' and ', authors)
    key = re.sub('[^A-Za-z0-9]','',authors.split(' and ')[0].split(',')[0].split()[-1]) or 'Paper'
    fields = dict(author=authors,title=p['title'],year=p['year'])
    if not pre: fields['journal']=p['venue']
    if doi: fields['doi']=doi
    if arxiv: fields.update(eprint=arxiv,archivePrefix='arXiv')
    if pre and not arxiv: fields['note']='Preprint'
    if urls: fields['url']=urls[0]
    lines = ['  '+k+' = {'+('{'+title_tex(v)+'}' if k=='title' else tex(v))+'}' for k,v in fields.items()]
    return '@'+('misc' if pre else 'article')+'{'+key+str(p['year'])+'p'+str(p['id'])+',\n'+',\n'.join(lines)+'\n}'

def embed(page, papers, design):
    entries = {str(p['id']):entry(p) for p in papers}
    if not entries: return page
    payload = json.dumps(entries, ensure_ascii=False).replace('<',r'\u003c')
    markup = WIDGET.replace('DESIGN',design).replace('ENTRIES',payload)
    return page.replace('</head>',STYLE+'</head>',1).replace('</body>',markup+'</body>',1)

STYLE = """<style>
button.bib-open,#bib button{position:static;inset:auto;display:inline-flex;align-items:center;justify-content:center;border:0;box-shadow:none;cursor:pointer;margin:0;letter-spacing:normal;text-transform:none;line-height:1.3}
button.bib-open{font:inherit;font-size:.94em;color:var(--accent,var(--blue,currentColor));text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;background:transparent;padding:3px 0;min-height:28px;border-radius:0;margin-inline-start:12px;vertical-align:baseline}
button.bib-open:hover{text-decoration-thickness:2px}
.source button.bib-open{margin:0 0 0 auto;flex:none;align-self:flex-end;font:14px Arial,sans-serif}
.source:has(.bib-open){flex-wrap:wrap;row-gap:0}
.source:has(.bib-open) span{min-width:0;flex:1 1 auto;max-width:calc(100% - 65px)}
li[data-year]>button.bib-open{display:flex;margin:5px 0 0 auto;font:14px Arial,sans-serif}
#bib{--bc:var(--accent,var(--blue,#292825));--bg:var(--page,#fafafa);--fg:var(--ink,#232323);--bd:color-mix(in srgb,var(--fg) 24%,var(--bg));width:min(590px,calc(100vw - 28px));max-width:none;max-height:90vh;max-height:90dvh;overflow:auto;overscroll-behavior:contain;box-sizing:border-box;margin:auto;inset:0;position:fixed;border:1px solid var(--bd);border-radius:8px;box-shadow:0 20px 66px #0003;padding:clamp(16px,4vw,28px);background:var(--bg);color:var(--fg);text-align:left;font:15px/1.45 Arial,sans-serif}
#bib.monograph{border-radius:0;font-family:Edition,Georgia,serif;border-block:4px double var(--fg)}
#bib.ribbon{--bg:var(--panel,#fff);--fg:var(--ink);--bc:var(--blue)}
#bib::backdrop{background:#10182188}
#bib .bib-head,#bib .bib-actions{display:flex;gap:10px;align-items:center;justify-content:space-between}
#bib .bib-head{font:normal 27px Georgia,serif;margin-bottom:14px}
#bib.monograph .bib-head{font-family:Edition,Georgia,serif}
#bib button{background:transparent;color:var(--bc);border-radius:4px;font:inherit;padding:8px 14px;min-height:40px}
#bib button.bib-x{font:24px Arial;padding:0;width:38px;color:var(--fg)}
#bib textarea{box-sizing:border-box;display:block;width:100%;resize:vertical;height:min(282px,43vh);height:min(282px,43dvh);border:1px solid var(--bd);border-radius:3px;background:color-mix(in srgb,var(--fg) 4%,var(--bg));color:var(--fg);font:13px/1.6 Consolas,monospace;padding:13px;margin:0 0 16px;white-space:pre-wrap;overflow-wrap:anywhere;tab-size:2;user-select:text}
#bib .bib-actions{justify-content:flex-end;flex-wrap:wrap}
#bib .bib-save{border:1px solid var(--bd)}
#bib .bib-copy{background:var(--bc);color:var(--bg);min-width:84px}
#bib button:hover{box-shadow:inset 0 0 0 1px currentColor;text-decoration:none}
#bib [role=status]{font:14px/1.4 Arial,sans-serif;color:var(--fg);margin-right:auto}
#bib [role=status]:empty{display:none}
#bib :focus-visible,button.bib-open:focus-visible{outline:2px solid var(--bc,currentColor);outline-offset:2px}
button#bib-export{position:static;inset:auto;display:inline-flex;align-items:center;gap:5px;margin:0 0 0 auto;padding:5px 0;min-height:32px;box-shadow:none;border:0;border-radius:0;background:transparent;color:var(--accent,var(--blue,inherit));font:inherit;font-style:normal;line-height:1.35;white-space:nowrap;cursor:pointer}
#bib-export svg{width:15px;height:15px;flex:none}
#bib-export:enabled:hover{text-decoration:underline;text-underline-offset:3px}
#bib-export:disabled{opacity:.55;cursor:default}
#bib-export:focus-visible{outline:2px solid currentColor;outline-offset:3px}
.jump #bib-export{margin-left:0}
.jump:has(#bib-export),#publications .links:has(#bib-export){row-gap:3px}
#publications .tools:has(#bib-export){align-items:center;flex-wrap:wrap;gap:2px 12px}
#publications .tools:has(#bib-export) output:empty{display:none}
@media print{button#bib-export{display:none}}
@media print{button.bib-open,#bib{display:none!important}}
</style>"""
WIDGET = r"""
<dialog id="bib" class="DESIGN" aria-labelledby="bib-heading">
 <div class="bib-head"><strong id="bib-heading">BibTeX</strong><button class="bib-x" type="button" aria-label="Close BibTeX">×</button></div>
 <textarea aria-label="BibTeX citation" readonly spellcheck="false" dir="ltr"></textarea>
 <div class="bib-actions"><span role="status"></span><button class="bib-save" type="button">Download .bib</button><button type="button" class="bib-copy" autofocus>Copy</button></div>
</dialog>
<script type="application/json" id="bib-data">ENTRIES</script>
<script>
(() => {
 const entries=JSON.parse(document.getElementById('bib-data').textContent);
 const dialog=document.getElementById('bib'), field=dialog.querySelector('textarea');
 const status=dialog.querySelector('[role=status]');
 let filename, sequence=0;
 function attach(container,id,title) {
   const value=entries[id];
   if(!value || container.querySelector('.bib-open'))return;
   const btn=document.createElement('button');
   btn.type='button';btn.className='bib-open';btn.textContent='BibTeX';
   btn.setAttribute('aria-haspopup','dialog');
   btn.setAttribute('aria-label','BibTeX · '+title);
   btn.onclick=e=>{
     e.stopPropagation();
     sequence++;
     field.value=value+'\n';
     filename=((value.match(/@\w+\s*[{(]\s*([^,\s]+)/)||[])[1]||'paper-'+id).replace(/[^A-Za-z0-9_.-]/g,'-')+'.bib';
     status.textContent='';
     dialog.showModal();
     field.scrollTop=0;
   };
   container.append(btn);
 }
 if(dialog.classList.contains('ribbon')) window.attachBibTeX=attach;
 else for(const paper of document.querySelectorAll('main [id^="paper-"][data-year]')){
   attach(paper.querySelector('.source:last-child')||paper,paper.id.slice(6),paper.querySelector('h3,h4').textContent.trim());
 }
 dialog.querySelector('.bib-x').onclick=()=>dialog.close();
 dialog.onclick=e=>{
   e.stopPropagation();
   const r=dialog.getBoundingClientRect();
   if(e.target===dialog&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))dialog.close();
 };
 dialog.addEventListener('keydown',e=>e.stopPropagation());
 dialog.querySelector('.bib-copy').onclick=async()=>{
   const token=sequence;
   try {
     await navigator.clipboard.writeText(field.value);
   } catch {
     if(token!==sequence||!dialog.open)return;
     field.focus();field.select();field.setSelectionRange(0,field.value.length);
     let ok=false;
     try{ok=document.execCommand('copy')}catch{}
     if(!ok){status.textContent='Text selected. Use your device’s Copy command.';return}
   }
   if(token===sequence)status.textContent='Copied';
 };
 function download(text,name){
   const link=document.createElement('a');
   link.href=URL.createObjectURL(new Blob([text],{type:'application/x-bibtex;charset=utf-8'}));
   link.download=name;
   document.body.append(link);
   link.click();
   link.remove();
   setTimeout(()=>URL.revokeObjectURL(link.href),30000);
 }
 dialog.querySelector('.bib-save').onclick=()=>download(field.value,filename);
 const target=document.querySelector(dialog.classList.contains('scholar')?'.jump':dialog.classList.contains('monograph')?'#publications .links':'#publications .tools');
 const button=document.createElement('button');
 button.type='button';
 button.id='bib-export';
 button.innerHTML='<svg aria-hidden="true" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2v10m-4-4 4 4 4-4M3 13v4h14v-4"/></svg><span></span>';
 target.append(button);
 let matches=[];
 dialog.setResults=ids=>{
   matches=ids.map(id=>entries[id]);
   const count=matches.length;
   button.disabled=!count || matches.some(value=>!value);
   button.lastElementChild.textContent='BibTeX ('+count+')';
   button.title='Download BibTeX for '+count+' matching '+(count===1?'publication':'publications');
   button.setAttribute('aria-label',button.title);
 };
 dialog.setResults(Object.keys(entries));
 button.onclick=()=>download(matches.join('\n\n')+'\n','publications-'+matches.length+'.bib');
})();
</script>
"""
