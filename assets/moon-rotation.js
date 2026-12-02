/* One full revolution per film, with matching motion across the loop boundary. */
(() => {
  'use strict';
  const movie = document.querySelector('[data-moon-movie]');
  const button = document.querySelector('[data-moon-control]');
  if (!movie || !button) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  let inView = true;
  let play = !reduce.matches && !navigator.connection?.saveData;
  let broken = false;

  const label = () => {
    button.hidden = broken || reduce.matches;
    button.textContent = movie.paused ? 'Play rotation' : 'Pause rotation';
  };
  const sync = () => {
    if (broken || !play || reduce.matches || !inView || document.hidden) {
      movie.pause();
      if (reduce.matches) movie.classList.remove('is-playing');
      label();
      return;
    }
    if (!movie.getAttribute('src')) movie.src = movie.dataset.source;
    movie.play().then(label).catch(label);
  };
  button.addEventListener('click', () => {
    play = movie.paused;
    sync();
  });
  movie.addEventListener('playing', () => {
    movie.classList.add('is-playing');
    label();
  });
  movie.addEventListener('pause', label);
  movie.addEventListener('error', () => {
    broken = true;
    movie.classList.remove('is-playing');
    label();
  });
  document.addEventListener('visibilitychange', sync);
  reduce.addEventListener('change', sync);
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(([entry]) => {
      inView = entry.isIntersecting;
      sync();
    }, { threshold: .12 });
    observer.observe(movie.closest('.flight'));
  } else {
    sync();
  }
})();
