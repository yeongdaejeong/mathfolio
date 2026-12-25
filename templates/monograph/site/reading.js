

(() => {

 const tabs = [...document.querySelectorAll('#research [role=tab]')];

 function select(index) {

   tabs.forEach((tab,i) => {

     tab.setAttribute('aria-selected',i===index);

     tab.tabIndex = i===index ? 0 : -1;

     document.getElementById(tab.getAttribute('aria-controls')).hidden = i!==index;

   });

   tabs[index].focus({preventScroll:true});

 }

 tabs.forEach((tab,i)=>{

   tab.addEventListener('click',()=>select(i));

   tab.addEventListener('keydown',event=>{

     const n=tabs.length;

     const next={ArrowLeft:(i+n-1)%n,ArrowRight:(i+1)%n,Home:0,End:n-1}[event.key];

     if(next!==undefined){event.preventDefault();select(next);}

   });

 });

})();

;


const input=document.querySelector('input'),year=document.querySelector('select')

if(input){

 const list=[...document.querySelectorAll('article')];

 const terms=list.map(p=>(p.textContent+' '+p.dataset.year+' '+[...p.querySelectorAll('a')].map(a=>a.href).join(' ')).toLowerCase())

 const toggles=new Map()

 if(document.body.classList.contains('h')){

  for(const id of ['preprints','published']){

   const section=document.getElementById(id)

   const button=document.createElement('button')

   button.type='button'

   button.className='more'

   button.onclick=()=>{

    const opening=button.getAttribute('aria-expanded')!=='true'

    button.setAttribute('aria-expanded',String(opening))

    apply()

    if(!opening) section.scrollIntoView({block:'start'})

   }

   section.append(button)

   toggles.set(id,button)

  }

 }

 function apply(){

  const words=input.value.toLowerCase().trim().split(/\s+/)

  let n=0

  list.forEach((p,i)=>{p.hidden=!!(year.value&&year.value!==p.dataset.year)||!words.every(w=>terms[i].includes(w)); if(!p.hidden)n++})

  // Capture every match before the More control collapses the list.
  document.getElementById('bib')?.setResults?.(list.filter(p=>!p.hidden).map(p=>p.id.slice(6)))
  let shown=n

  for(const id of ['preprints','published']){

   const section=document.getElementById(id)

   section.hidden=!section.querySelector('article:not([hidden])')

   document.querySelector('a[href="#'+id+'"]').hidden=section.hidden

   const button=toggles.get(id)

   if(!button) continue

   const extra=[...section.querySelectorAll('article:not([hidden])')].slice(3)

   const expanded=button.getAttribute('aria-expanded')==='true'

   button.hidden=!extra.length

   button.textContent=expanded?'Show less':'More ('+extra.length+')'

   button.setAttribute('aria-label',button.textContent+' · '+section.querySelector('h2').textContent)

   if(!expanded){

    extra.forEach(p=>p.hidden=true)

    shown-=extra.length

   }

  }

  document.querySelector('output').textContent=n===0?'No matching papers':shown+' of '+(toggles.size?n:list.length)

 }

 function refresh(){

  toggles.forEach(b=>b.setAttribute('aria-expanded','false'))

  apply()

 }

 input.oninput=year.onchange=refresh

 document.querySelector('.tools button').onclick=()=>{input.value=year.value='';refresh();input.focus()}

 refresh()

}

if(document.querySelector('.h .intro')){

 const banner=document.querySelector('nav')

 const header=document.querySelector('header')

 const nav=[...document.querySelectorAll('nav a')].filter(a=>a.hash)

 const sections=nav.map(a=>document.querySelector(a.hash))

 function sync(){

  banner.classList.toggle('is-stuck',header.getBoundingClientRect().bottom<0)

  const active=sections.findLastIndex(el=>el.getBoundingClientRect().top<100)
  const title = header.querySelector('.name').textContent.trim() + ' | ' + nav[active].textContent.trim()
  if(document.title !== title) document.title = title

  nav.forEach((a,i)=>i===active?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'))

 }

 addEventListener('hashchange',sync)

 addEventListener('pageshow',sync)

 addEventListener('scroll',sync,{passive:true})

 addEventListener('resize',sync)

 new ResizeObserver(sync).observe(header)

}


;(() => {
  const year = document.querySelector('[data-current-year]');
  if (!year) return;
  let timer;
  function updateYear() {
    clearTimeout(timer);
    const now = new Date();
    const current = now.getFullYear();
    year.textContent = String(current);
    const next = new Date(current + 1, 0, 1);
    timer = setTimeout(updateYear, Math.min(next - now, 86400000));
  }
  updateYear();
  window.addEventListener('pageshow', updateYear);
  document.addEventListener('visibilitychange', updateYear);
})();
