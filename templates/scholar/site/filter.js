const query = document.querySelector('#query');
const year = document.querySelector('#year');
const sections = [...document.querySelectorAll('main section')];
const papers = [...document.querySelectorAll('li[data-year]')];
const reading = document.querySelector('.reading');
const normalize = s => s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[^\p{L}\p{N}]/gu,'');
const index = papers.map(p => normalize([p.dataset.title,p.textContent,p.dataset.year].join(' ')));

let selected = null;
function filter(changed = false) {
  const words = query.value.split(/\s+/).map(normalize).filter(Boolean);
  let count = 0;
  papers.forEach((p,i) => {
    p.hidden = (year.value && p.dataset.year !== year.value) || !words.every(w => index[i].includes(w));
    if (!p.hidden) count++;
  });
  document.getElementById('bib')?.setResults?.(papers.filter(p=>!p.hidden).map(p=>p.id.slice(6)));
  for (const section of sections) {
    section.hidden = !section.querySelector('li:not([hidden])');
    for (const link of document.querySelectorAll('a[href="#'+section.id+'"]')) link.hidden = section.hidden;
  }
  document.querySelector('output').textContent = count ? count + (count===1?' paper':' papers') : 'No matching papers';
  if (changed) {
    reading.scrollTop = 0;
    if (location.hash) history.replaceState(null,'',location.pathname+location.search);
  }
}
function highlight(item) {
  selected = item;
  for (const p of papers) {
    const active = p === item;
    p.classList.toggle('selected',active);
    const title = p.querySelector('.paper-toggle');
    title.setAttribute('aria-pressed',String(active));
    title.title = active ? 'Clear highlight' : 'Highlight this paper';
  }
}
function clearPaperHash() {
  if (location.hash.startsWith('#paper-')) history.replaceState(null,'',location.pathname+location.search);
}
for (const p of papers) {
  p.onclick = e => {
    if (e.target.closest('a,.source span') || (!e.target.closest('button') && !window.getSelection().isCollapsed)) return;
    clearPaperHash();
    highlight(selected === p ? null : p);
  };
}
function clearHighlight() {
  if (!selected) return;
  clearPaperHash();
  highlight(null);
}
document.addEventListener('click', e => {
  if (e.target.closest('li[data-year], a, button, input, select, label, [popover]')) return;
  clearHighlight();
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') clearHighlight();
});
for (const field of document.querySelectorAll('.source span')) {
  field.onclick = field.onfocus = () => window.getSelection().selectAllChildren(field);
  field.onkeydown = e => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      field.click();
    }
  };
}
query.oninput = year.onchange = () => { highlight(null); filter(true); };
document.querySelector('#clear').onclick = () => {
  highlight(null);
  year.value = query.value = '';
  filter(true);
  query.focus();
};
function followPaperLink() {
  const item = document.getElementById(location.hash.slice(1));
  if (!papers.includes(item)) {
    highlight(null);
    return;
  }
  year.value = query.value = '';
  filter();
  highlight(item);
  item.scrollIntoView({block:'center'});
}
window.addEventListener('pageshow', () => {
  filter();
  followPaperLink();
});
window.addEventListener('hashchange',followPaperLink);
filter();
