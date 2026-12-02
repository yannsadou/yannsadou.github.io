(() => {
  'use strict';
  const lightbox = document.querySelector('.lightbox');
  if (typeof lightbox?.showModal !== 'function') return;

  // Keep the original URL available for opening a photograph in a new tab.
  document.querySelectorAll('.photo-tile[data-lightbox]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) {
        event.stopImmediatePropagation();
      } else {
        event.preventDefault();
      }
    }, {capture: true});
  });

  // Alongside the existing buttons, arrow keys and Escape, allow short swipes.
  const viewer = lightbox.querySelector('.lb-body');
  let start = null;
  viewer.addEventListener('touchstart', event => {
    start = event.touches.length === 1 ? event.touches[0] : null;
  }, {passive: true});
  viewer.addEventListener('touchcancel', () => { start = null; });
  viewer.addEventListener('touchend', event => {
    const end = event.changedTouches[0];
    if (start && end.identifier === start.identifier && event.touches.length === 0) {
      const dx = end.clientX - start.clientX;
      const dy = end.clientY - start.clientY;
      if (Math.abs(dx) >= 55 && Math.abs(dx) > Math.abs(dy) * 1.6) {
        lightbox.querySelector(dx < 0 ? '[data-lb-next]' : '[data-lb-prev]').click();
      }
    }
    start = null;
  }, {passive: true});
})();
