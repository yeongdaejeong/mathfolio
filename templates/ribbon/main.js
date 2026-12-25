(() => {
  const root = document.documentElement;
  const buttons = document.querySelectorAll('.theme-switch button');
  function apply(mode) {
    root.dataset.theme = mode;
    for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.mode === mode));
  }
  apply(root.dataset.theme || 'light');
  for (const b of buttons) b.addEventListener('click', () => {
    apply(b.dataset.mode);
    try { localStorage.setItem('mathfolio.ribbon.theme', b.dataset.mode); } catch {}
  });
})();
const $ = s => document.querySelector(s);
function route(){
  const current = [...document.querySelectorAll('nav a')].find(a=>a.hash===location.hash)||$('nav a');
  document.querySelectorAll('nav a').forEach(a=>a.removeAttribute('aria-current'));
  current.setAttribute('aria-current','page');
  document.querySelectorAll('main section').forEach(el=>el.hidden='#'+el.id!==current.hash);
  document.title=$('#home h1').textContent+' | '+current.textContent;
  drawWaves(current.hash.slice(1));
  window.scrollTo(0,0);
}
window.addEventListener('hashchange',route);
route();
function drawWaves(section){
  const svg=$('#waves');
  svg.dataset.section=section;
  const lines=document.createDocumentFragment();
  if(section==='publications'){
    const fade=document.createElementNS(svg.namespaceURI,'linearGradient');
    fade.id='publication-fade';
    fade.setAttribute('gradientUnits','userSpaceOnUse');
    fade.setAttribute('x2','0');
    fade.setAttribute('y2','260');
    for(const [offset,opacity] of [[0,0],[0.32,0.24],[1,1]]){
      const stop=document.createElementNS(svg.namespaceURI,'stop');
      stop.setAttribute('offset',offset);
      stop.setAttribute('stop-color','#5086ad');
      stop.setAttribute('stop-opacity',opacity);
      fade.append(stop);
    }
    lines.append(fade);
  }
  for(let i=0;i<32;i++){
    const path=document.createElementNS('http://www.w3.org/2000/svg','path');
    const t=i/31;
    let d;
    switch(section){
      case 'research':
        // Continue the crest behind the panel, then spread the same lines outward.
        d=`M-40 ${425-315*t}
           C${230-160*t} ${460-180*t} ${310-164*t} ${26+160*t} ${136-32*t} ${64+112*t}
           C${25+48*t} ${89+82*t} ${114-18*t} ${358-24*t} 460 ${232+202*t}
           S815 ${342+43*t} 980 ${283+101*t}
           C1145 ${224+159*t} 1260 ${-70+512*t} 1510 ${-20+512*t}`;
        break;
      case 'publications': {
        // A tight rising bundle, then a broad descent from the upper edge.
        const rise=document.createElementNS('http://www.w3.org/2000/svg','path');
        rise.setAttribute('d',`M-30 ${264-98*t}
           C${136-70*t} ${258-145*t} ${96+174*t} ${62+61*t} ${152+182*t} -42`);
        const scale=1.78;
        rise.setAttribute('transform',`scale(${scale})`);
        rise.setAttribute('stroke-width',0.82/scale);
        lines.append(rise);
        path.setAttribute('stroke','url(#publication-fade)');
        d=`M${604+455*t} -48
           C${711+418*t} ${238-100*t} ${1340+6*t} ${-12+40*t} 1480 ${478-165*t}`;
        break;
      }
      case 'more': {
        // Closed figure eights cross behind the biography.
        const a=26+245*t, b=1490-296*t;
        const y=152+198*t, z=304-206*t;
        path.setAttribute('stroke','#326d9c');
        path.setAttribute('stroke-width',1.12);
        d=`M720 230
          C420 ${-60+132*t} ${a} ${-68+310*t} ${a} ${y}
          C${a} ${340+204*t} 420 ${470-64*t} 720 230
          C1020 ${-10+64*t} ${b} ${141-218*t} ${b} ${z}
          C${b} ${641-464*t} 1020 ${520-132*t} 720 230Z`;
        break;
      }
      default:
        d=`M-50 ${240+i*7} C240 ${480-i*5} 380 ${510-i*3} 680 ${415+i*4} S1150 ${-100+i*14} 1510 ${145+i*7}`;
    }
    path.setAttribute('d',d);
    lines.append(path);
  }
  svg.replaceChildren(lines);
}
const papers=JSON.parse($('#library').textContent).sort((a,b)=>b.year-a.year);
const input=$('#publications input'), results=$('.results'), browse=$('#browse');
const yearFilter=$('#year');
for(const year of new Set(papers.map(p=>p.year))){
  yearFilter.add(new Option(year,year));
}
function normalize(s){
  return s.normalize('NFKD').toLowerCase().replace(/\p{M}/gu,'').replace(/[–—-]/g,' ');
}
function element(tag,txt){
  const el=document.createElement(tag);
  el.textContent=txt;
  return el;
}
function search(show){
  const terms=normalize(input.value.trim()).split(/\s+/);
  results.replaceChildren();
  results.hidden=!show;
  browse.textContent=show?'Reset':'View all publications ('+papers.length+')';
  $('output').textContent='';
  if(!show){
    document.getElementById('bib')?.setResults?.(papers.map(p=>p.id));
    return;
  }
  const hits=papers.filter(p=>{
    if(yearFilter.value && String(p.year)!==yearFilter.value)return false;
    const text=normalize([p.year,p.title,p.authors,p.venue,...Object.values(p.links)].join(' '));
    return terms.every(t=>text.includes(t));
  });
  document.getElementById('bib')?.setResults?.(hits.map(p=>p.id));
  $('output').textContent=hits.length+(hits.length===1?' publication':' publications');
  if(!hits.length)results.append(element('p','No matches. Try a different title, author or year.'));
  for(const p of hits){
    const row=element('article','');
    const info=element('div','');
    info.append(element('h3',p.title),element('div',p.authors),element('em',p.venue));
    for(const [name,url] of Object.entries(p.links)){
      const link=element('a',name+' ↗');
      link.href=url;
      link.target='_blank';
      link.rel='noopener';
      info.append(link);
    }
    window.attachBibTeX(info,p.id,p.title);
    row.append(element('time',p.year),info);
    results.append(row);
  }
  window.renderFolioMath(results);
  results.scrollTop=0;
}
$('form').onsubmit=e=>{e.preventDefault();search(true)};
input.oninput=()=>search(Boolean(input.value.trim() || yearFilter.value));
yearFilter.onchange=()=>search(true);
browse.onclick=()=>{input.value='';yearFilter.value='';search(results.hidden)};
search(false);
const viewer=$('dialog');
document.querySelectorAll('.zoom').forEach(button=>button.onclick=()=>{
  $('dialog img').src=button.firstElementChild.src;
  $('dialog img').alt=button.firstElementChild.alt;
  viewer.showModal();
  viewer.scrollTop=0;
});
viewer.onclick=()=>viewer.close();
const tabs=[...document.querySelectorAll('.topics button')];
function selectTopic(index){
  tabs.forEach((tab,i)=>{
    tab.setAttribute('aria-selected',i===index);
    tab.tabIndex=i===index?0:-1;
    document.getElementById(tab.getAttribute('aria-controls')).hidden=i!==index;
  });
  const jumps=$('.section-jumps'), panel=$('.finding:not([hidden])');
  jumps.replaceChildren();
  panel.querySelectorAll('.research-heading').forEach((heading,i)=>{
    const button=element('button',heading.textContent);
    button.onclick=()=>{panel.scrollTop=i?panel.scrollTop+heading.getBoundingClientRect().top-panel.getBoundingClientRect().top-14:0};
    jumps.append(button);
  });
}
tabs.forEach((tab,index)=>{
  tab.onclick=()=>selectTopic(index);
  tab.onkeydown=e=>{
    const n=tabs.length;
    const next={ArrowLeft:(index+n-1)%n,ArrowRight:(index+1)%n,Home:0,End:n-1}[e.key];
    if(next!==undefined){e.preventDefault();selectTopic(next);tabs[next].focus()}
  };
});
selectTopic(0);
const visibility=new IntersectionObserver(entries=>{
  entries.forEach(({target,isIntersecting})=>{
    if(!isIntersecting)target.pause();
  });
});
document.querySelectorAll('video').forEach(video=>visibility.observe(video));
document.querySelectorAll('.mode').forEach(box=>{
  const mode=box.querySelector('select'),play=box.querySelector('.play');
  let t=0,frame=0,prev=0;
  function draw(){
    const n=+mode.value;
    const wave=amplitude=>Array.from({length:181},(_,i)=>
      (i?'L':'M')+(12+376*i/180).toFixed(1)+' '+(55-44*amplitude*Math.sin(n*Math.PI*i/180)).toFixed(2)).join('');
    box.querySelector('.curve').setAttribute('d',wave(Math.cos(n*t)));
    if(!t){
      box.querySelector('.envelope').setAttribute('d',wave(1)+wave(-1));
      box.querySelector('g').innerHTML=Array.from({length:n+1},(_,i)=>'<circle cx="'+(12+376*i/n)+'" cy="55" r="3.6"/>').join('');
    }
  }
  function tick(now){
    t+=(now-prev)/1800;prev=now;draw();frame=requestAnimationFrame(tick);
  }
  box.pause=()=>{cancelAnimationFrame(frame);frame=0;play.textContent='▶ Play'};
  play.onclick=()=>{
    if(frame){box.pause();return}
    play.textContent='Ⅱ Pause';prev=performance.now();frame=requestAnimationFrame(tick);
  };
  mode.onchange=()=>{t=0;draw()};
  draw();visibility.observe(box);
});
document.addEventListener('visibilitychange',()=>{
  if(document.hidden)document.querySelectorAll('.mode,video').forEach(el=>el.pause());
});
