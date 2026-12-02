(() => {
  'use strict';
  const comparison = document.querySelector('[data-luna-comparison]');
  if (!comparison) return;
  const controls = comparison.querySelector('.luna-switch');
  const buttons = Array.from(controls.querySelectorAll('[data-map]'));
  const figures = Array.from(comparison.querySelectorAll('[data-layer]'));
  const select = key => {
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.map === key));
    for (const figure of figures) figure.hidden = figure.dataset.layer !== key;
  };
  buttons.forEach(button => button.addEventListener('click', () => select(button.dataset.map)));
  comparison.dataset.enhanced = '';
  controls.hidden = false;
  select('reference');
})();
