// Work videos: load and play only when needed. Featured frames play when in view; tiles play on
// hover (or in view on touch screens). Nothing plays with reduced motion.
const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const hov = matchMedia('(hover: hover)').matches;
function play(v: HTMLVideoElement) {
  if (rm) return;
  if (!v.getAttribute('src')) v.src = v.dataset.src!;
  v.play()?.catch(() => {});
}
const io = new IntersectionObserver((es) => es.forEach((e) => {
  const v = e.target as HTMLVideoElement;
  if (e.isIntersecting) play(v); else v.pause();
}), { threshold: 0.5 });
document.querySelectorAll<HTMLVideoElement>('video[data-src]').forEach((v) => {
  v.addEventListener('playing', () => (v.parentNode as HTMLElement).classList.add('on'));
  if (v.hasAttribute('data-hover') && hov) {
    const t = v.closest('.tile')!;
    t.addEventListener('mouseenter', () => play(v));
    t.addEventListener('mouseleave', () => { v.pause(); (v.parentNode as HTMLElement).classList.remove('on'); });
  } else io.observe(v);
});
