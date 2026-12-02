/* Progressive enhancement: content and links remain usable without scripting. */
(() => {
  'use strict';
  const $ = (s, root=document) => root.querySelector(s);
  const $$ = (s, root=document) => [...root.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const menu = $('.menu-toggle'), nav = $('.nav-links');
  const setMenu = open => {
    if (!menu || !nav) return;
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
    menu.textContent = open ? 'Close' : 'Menu';
  };
  menu?.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
  $$('a', nav || document).forEach(a => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu?.getAttribute('aria-expanded') === 'true') {setMenu(false); menu.focus();} });
  document.addEventListener('click', e => {
    if (nav?.classList.contains('open') && !e.target.closest('.site-header')) setMenu(false);
  });
  const progress = $('.progress'), top = $('.back-top'), scene = $('.page-hero.image-hero');
  let scheduled = false, pointer = {x: 0, y: 0};
  function renderScroll() {
    scheduled = false;
    const y = window.scrollY, max = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    if (progress) progress.style.width = (y / max * 100).toFixed(2) + '%';
    if (top) top.hidden = y < 1000;
    if (scene && !reduce.matches && y < scene.offsetHeight) {
      scene.style.setProperty('--scene-y', Math.min(115, y * .21) + pointer.y + 'px');
      scene.style.setProperty('--scene-x', pointer.x + 'px');
    }
  }
  function queue() { if (!scheduled) { scheduled = true; requestAnimationFrame(renderScroll); } }
  addEventListener('scroll', queue, {passive: true});
  addEventListener('resize', queue, {passive: true});
  top?.addEventListener('click', () => scrollTo({top: 0, behavior: reduce.matches ? 'instant' : 'smooth'}));
  if (scene && matchMedia('(pointer: fine)').matches) {
    scene.addEventListener('pointermove', e => {
      if (reduce.matches) return;
      const r = scene.getBoundingClientRect();
      pointer = {x: ((e.clientX-r.left)/r.width-.5)*18, y: ((e.clientY-r.top)/r.height-.5)*15};
      queue();
    }, {passive:true});
    scene.addEventListener('pointerleave', () => {pointer={x:0,y:0};queue();});
  }
  renderScroll();
  if ('IntersectionObserver' in window && !reduce.matches) {
    // Animate only elements safely below the initial viewport, never the main content on load.
    const extra = $$('.reveal').filter(el => el.getBoundingClientRect().top > innerHeight + 40);
    if (extra.length) {
      document.body.classList.add('reveal-ready');
      $$('.reveal').filter(el=>!extra.includes(el)).forEach(el=>el.classList.add('in-view'));
      const ob=new IntersectionObserver(entries=>{
        entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('in-view');ob.unobserve(entry.target);}});
      },{rootMargin:'0px 0px 50px 0px',threshold:.04});
      extra.forEach(el=>ob.observe(el));
    }
  }
  // Portfolio category filters.
  $$('[data-filter-scope]').forEach(scope => {
    const filters = $$('[data-filter]',scope), cards = $$('[data-category]',scope), count=$('.filter-count',scope);
    const apply = selected => {
      filters.forEach(btn=>btn.setAttribute('aria-pressed',String(btn.dataset.filter===selected)));
      cards.forEach(card => {card.hidden=selected!=='all' && !card.dataset.category.split(' ').includes(selected);});
      const n=cards.filter(c=>!c.hidden).length;
      if(count) count.textContent=n + (n===1?' project':' projects');
      cards.filter(c=>!c.hidden).forEach(c=>c.classList.add('in-view'));
    };
    filters.forEach(btn=>btn.addEventListener('click',()=>apply(btn.dataset.filter)));
    apply('all');
  });
  // Searchable bibliography, no network or tracking.
  const bib = $('[data-bibliography]');
  if(bib){
    const input=$('[data-search]',bib), rows=$$('.publication',bib), empty=$('.no-results',bib), status=$('[data-search-status]',bib);
    input?.addEventListener('input',()=>{
      const q=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      rows.forEach(row=>{row.hidden=!q.every(t=>row.textContent.toLowerCase().includes(t));});
      const n=rows.filter(r=>!r.hidden).length;
      if(empty)empty.hidden=!!n;
      if(status)status.textContent=n+' '+(n===1?'publication':'publications');
    });
  }
  // Research explorer: roving tabindex plus keyboard operations.
  $$('.research-lab').forEach(lab => {
    const tabs=$$('[role=tab]',lab), panels=$$('[role=tabpanel]',lab);
    function select(i,focus=false){
      const tab=tabs[i]; lab.dataset.active=tab.dataset.layer;
      tabs.forEach((t,k)=>{t.setAttribute('aria-selected',String(k===i));t.tabIndex=k===i?0:-1;});
      panels.forEach(p=>{p.hidden=p.id!==tab.getAttribute('aria-controls');});
      if(focus)tab.focus();
    }
    tabs.forEach((t,i)=>{
      t.addEventListener('click',()=>select(i));
      t.addEventListener('keydown',e=>{
        let next;
        if(e.key==='ArrowRight')next=(i+1)%tabs.length;
        else if(e.key==='ArrowLeft')next=(i-1+tabs.length)%tabs.length;
        else if(e.key==='Home')next=0;
        else if(e.key==='End')next=tabs.length-1;
        if(next!==undefined){e.preventDefault();select(next,true);}
      });
    });
    select(0);
  });
  // Case-study reading progress.
  const toc=$('.case-nav');
  if (toc && 'IntersectionObserver' in window){
    const links=$$('a[href^="#"]',toc), sections=links.map(a=>document.getElementById(a.hash.slice(1))).filter(Boolean);
    let queued=false;
    const sync=()=>{
      queued=false;
      const current=sections.filter(s=>s.getBoundingClientRect().top<innerHeight*.38).pop() || sections[0];
      links.forEach(a=>{if(a.hash==='#'+current?.id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});
    };
    addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(sync);}}, {passive:true});sync();
  }
  // Native dialog image gallery with keyboard controls and focus restoration.
  const thumbs=$$('[data-lightbox]');
  const dialog=$('.lightbox');
  if(dialog && thumbs.length){
    const pic=$('.lb-image',dialog), title=$('.lb-title',dialog), caption=$('.lb-caption',dialog), close=$('[data-lb-close]',dialog);
    let active=0, group=thumbs, opener=null;
    const show = i => {
      active=(i+group.length)%group.length;
      const item=group[active], image=$('img',item), text=item.dataset.caption || image?.alt || '';
      pic.src=(item.dataset.lightboxSmall && matchMedia('(max-width: 700px)').matches) ? item.dataset.lightboxSmall : item.dataset.lightbox;pic.alt=image?.alt || text; title.textContent=(active+1)+' / '+group.length;
      caption.textContent=text;
    };
    thumbs.forEach(btn=>btn.addEventListener('click',()=>{
      opener=btn;group=thumbs.filter(b=>b.dataset.gallery===btn.dataset.gallery);
      show(group.indexOf(btn));
      if(typeof dialog.showModal==='function'){dialog.showModal();close.focus();}
      else location.href=btn.dataset.lightbox;
    }));
    close?.addEventListener('click',()=>dialog.close());
    $('[data-lb-prev]',dialog)?.addEventListener('click',()=>show(active-1));
    $('[data-lb-next]',dialog)?.addEventListener('click',()=>show(active+1));
    dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
    dialog.addEventListener('close',()=>{pic.removeAttribute('src');opener?.focus();});
    dialog.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){e.preventDefault();show(active-1);}if(e.key==='ArrowRight'){e.preventDefault();show(active+1);}});
  }
})();
