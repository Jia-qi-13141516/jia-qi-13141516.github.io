(() => {
  const root = document.documentElement;
  const toggle = document.getElementById('toggle');
  const nav = document.getElementById('nav');
  const menus = [...nav.querySelectorAll('details')];
  const language = document.querySelector('.language');
  const isSmall = matchMedia('(max-width: 980px)');
  root.classList.add('interactive');
  const closeMenus = except => {
    for (const m of menus) if (m !== except) m.open = false;
  };
  function setNavigation(open) {
    nav.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', String(open));
    if (!open) closeMenus();
  }
  toggle.addEventListener('click', () => {
    const open = !nav.classList.contains('open');
    setNavigation(open);
    if (open) nav.querySelector('summary').focus({preventScroll:true});
  });
  for (const m of menus) m.addEventListener('toggle', () => {
    if (m.open) closeMenus(m);
  });
  document.addEventListener('click', event => {
    if (toggle.contains(event.target)) return;
    const anchor = event.target.closest('a');
    if (!nav.contains(event.target) || anchor) setNavigation(false);
    if (anchor && anchor.hash && anchor.pathname === location.pathname) {
      const target = document.getElementById(anchor.hash.slice(1));
      if (target) {
        target.setAttribute('tabindex','-1');
        target.focus({preventScroll:true});
        target.addEventListener('blur',()=>target.removeAttribute('tabindex'),{once:true});
      }
    }
  });
  document.addEventListener('focusin', event => {
    if (!nav.contains(event.target) && !toggle.contains(event.target)) setNavigation(false);
    else closeMenus(event.target.closest('details'));
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const m = menus.find(item=>item.open);
    if (m) { m.open=false; m.querySelector('summary').focus(); }
    else if (nav.classList.contains('open')) { setNavigation(false); toggle.focus(); }
  });
  isSmall.addEventListener('change',()=>setNavigation(false));

  const chapters=[...document.querySelectorAll('.chapter')];
  const currentLinks=[...nav.querySelectorAll('a')];
  const alt = language.getAttribute('href');
  const selected = new URLSearchParams();
  let current='', queued=false, lastFilter=null;
  function follow() {
    queued=false;
    const atEnd=window.innerHeight + window.scrollY >= root.scrollHeight-4;
    let id=atEnd?'contact':chapters.filter(s=>s.getBoundingClientRect().top <= Math.min(innerHeight*.33,220)).pop()?.id || '';
    if (lastFilter) {
      const rect = lastFilter.getBoundingClientRect();
      if (rect.bottom > 70 && rect.top < innerHeight) id = lastFilter.dataset.filter;
      else lastFilter = null;
    }
    const inNews=document.getElementById('news').getBoundingClientRect();
    const section = id==='research' && inNews.top<160 && inNews.bottom>100 ? 'news' : id;
    const href = alt + (selected.toString() ? '?' + selected : '') + (section ? '#' + section : '');
    if (language.getAttribute('href') !== href) language.setAttribute('href',href);
    if(current===id) return;
    current=id;
    currentLinks.forEach(a=>{
      if(a.hash==='#'+id) a.setAttribute('aria-current','location');
      else a.removeAttribute('aria-current');
    });
    for(const item of nav.children) {
      const summary=item.querySelector('summary');
      (summary || item).classList.toggle('current', summary ? !!item.querySelector('[aria-current]') : item.hasAttribute('aria-current'));
    }
  }
  function schedule(){ if(!queued){queued=true;requestAnimationFrame(follow);} }
  window.addEventListener('scroll',schedule,{passive:true});
  window.addEventListener('resize',schedule);
  window.addEventListener('pageshow',schedule);
  for(const filters of document.querySelectorAll('[data-filter]')){
    const groups=filters.parentElement.querySelectorAll('[data-set]');
    const buttons=[...filters.querySelectorAll('button')];
    filters.hidden=false;
    const name=filters.dataset.filter;
    function apply(b) {
      const next=b.dataset.option;
      if (next==='all') selected.delete(name);
      else selected.set(name,next);
      for(const btn of buttons) btn.setAttribute('aria-pressed',String(btn===b));
      for(const group of groups) group.hidden=next!=='all' && next!==group.dataset.set;
    }
    const requested = new URLSearchParams(location.search).get(name);
    const initial = buttons.find(btn => btn.dataset.option === requested);
    if (initial) apply(initial);
    for (const b of buttons) b.addEventListener('click',()=>{
      apply(b);
      lastFilter=filters;
      const url=new URL(location.href);
      if (selected.has(name)) url.searchParams.set(name,selected.get(name));
      else url.searchParams.delete(name);
      url.hash=name;
      history.replaceState(history.state,'',url);
      follow();
    });
  }
  follow();
})();
