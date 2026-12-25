const colorConfig = {"initial": window.startTheme || "A", "palettes": {"A": {"--ink": "#182E46", "--page": "#FBFAF6", "--accent": "#923C46", "--foot": "#EEE6E3", "--brown": "#612F3A", "--active": "#FCDCD7", "--trim": "#B7797D"}, "B": {"--ink": "#182942", "--page": "#FFFFFF", "--accent": "#2659B6", "--foot": "#EAF1FB", "--brown": "#163F82", "--active": "#BDDBFF", "--trim": "#598DE2"}, "C": {"--ink": "#123E39", "--page": "#FCFAF3", "--accent": "#974224", "--foot": "#F2E6D5", "--brown": "#663521", "--active": "#FFDFAC", "--trim": "#BF9567"}}, "template": "Mathfolio Scholar v1.2"};
(() => {
  const {initial, palettes} = colorConfig;
  const key = colorConfig.template + '.portable.' + location.pathname.replace(/[^/]*$/, '') + initial;
  const extras = [
    ['Forest','#224534','#F8FAF6','#34603C','#E5EFE3','#21432D','#DCECC8','#91AF80'],
    ['Plum','#492D49','#FCF9FC','#774074','#F2E7F2','#512B51','#FCDCF7','#BC91B8'],
    ['Slate','#323E4A','#FAFBFC','#475869','#E8ECF0','#293847','#E3EDF6','#93A6B9']
  ];
  const names = ['Classical','Modern','Scholar'];
  const choices = Object.values(palettes).map((p,i)=>[names[i],...['ink','page','accent','foot','brown','active','trim'].map(k=>p['--'+k])]).concat(extras);
  const groups = [
    ['Header',1,['ink','active','trim'],[1,6,7]],
    ['Links',3,['accent'],[3]],
    ['Background',2,['page'],[2]],
    ['Footer',4,['foot','brown'],[4,5]]
  ];
  let mode = initial, picks = groups.map(()=>initial.charCodeAt(0)-65);
  function load() {
    try {
      const data = JSON.parse(sessionStorage.getItem(key));
      if (data && ['A','B','C','Custom'].includes(data.mode) && data.picks.length===4 && data.picks.every(i=>Number.isInteger(i) && choices[i])) {
        mode=data.mode;
        picks=data.picks;
      }
    } catch {}
  }
  function apply() {
    const values = {...palettes[mode]};
    if (mode==='Custom') groups.forEach(([, ,keys,indices],g)=>{
      keys.forEach((name,j)=>values['--'+name]=choices[picks[g]][indices[j]]);
    });
    for (const [name,value] of Object.entries(values)) document.documentElement.style.setProperty(name,value);
  }
  load();
  apply();
  document.addEventListener('DOMContentLoaded',()=>{
    const panel=document.querySelector('#colors'), trigger=document.querySelector('#colors-toggle');
    panel.innerHTML='<div class="color-head">Theme<button type="button" popovertarget="colors" popovertargetaction="hide" aria-label="Close theme">×</button></div><div class="modes"></div><div class="swatches"></div>';
    const modes=panel.querySelector('.modes'), swatches=panel.querySelector('.swatches');
    const version = document.createElement('small');
    version.textContent = colorConfig.template;
    panel.append(version);
    function render() {
      trigger.textContent='Theme';
      trigger.hidden=false;
      swatches.hidden=mode!=='Custom';
      for (const b of modes.children) b.setAttribute('aria-pressed',String(b.value===mode));
      modes.lastElementChild.querySelectorAll('i').forEach((chip,g)=>{
        chip.style.backgroundColor=choices[picks[g]][groups[g][1]];
      });
      [...swatches.children].forEach((row,g)=>{
        row.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',String(picks[g]===i)));
      });
    }
    function update() {
      apply();
      render();
      try { sessionStorage.setItem(key,JSON.stringify({mode,picks})); } catch {}
    }
    for (const name of ['A','B','C','Custom']) {
      const b=document.createElement('button');
      b.value=name;
      const preset=choices[modes.children.length];
      b.textContent=name==='Custom' ? name : name+'. '+preset[0];
      const strip=document.createElement('span');
      strip.setAttribute('aria-hidden','true');
      for (const [label,index] of groups) {
        const chip=document.createElement('i');
        chip.title=label;
        chip.style.backgroundColor=preset[index];
        strip.append(chip);
      }
      b.append(strip);
      b.onclick=()=>{mode=name;update()};
      modes.append(b);
    }
    groups.forEach(([label,index],g)=>{
      const row=document.createElement('div');
      row.textContent=label;
      choices.forEach((choice,i)=>{
        const b=document.createElement('button');
        b.style.setProperty('--sample',choice[index]);
        b.title=label+' · '+choice[0];
        b.setAttribute('aria-label',b.title);
        b.onclick=()=>{picks[g]=i;update()};
        row.append(b);
      });
      swatches.append(row);
    });
    render();
    window.addEventListener('pageshow',()=>{load();apply();render()});
  });
})();
document.addEventListener('DOMContentLoaded', () => {
  const reading = document.querySelector('.reading');
  const contact = document.getElementById('contact');
  if (!reading || !contact || !window.IntersectionObserver) return;
  const observer = new IntersectionObserver(entries => {
    document.body.classList.toggle('contact-visible', entries[entries.length - 1].isIntersecting);
  }, {root: reading, rootMargin: '0px 0px -1px 0px'});
  observer.observe(contact);
});
