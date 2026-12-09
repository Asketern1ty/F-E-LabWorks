const slides = [
  'We Are <strong>Leading Industry</strong> of Engineers',
  'Building <strong>Better Solutions</strong> Together'
];
let current = 0;
const dots = [...document.querySelectorAll('.dot')];
function showSlide(index) {
  current = (index + slides.length) % slides.length;
  document.getElementById('hero-title').innerHTML = slides[current];
  document.getElementById('hero-image').classList.toggle('alternate', current === 1);
  dots.forEach((dot, i) => {
    dot.classList.toggle('selected', i === current);
    dot.setAttribute('aria-current', String(i === current));
  });
}
document.getElementById('hero-prev').addEventListener('click', () => showSlide(current - 1));
document.getElementById('hero-next').addEventListener('click', () => showSlide(current + 1));
dots.forEach(dot => dot.addEventListener('click', () => showSlide(Number(dot.dataset.slide))));
const gallery = document.getElementById('project-grid');
document.getElementById('project-next').addEventListener('click', () => gallery.append(gallery.firstElementChild));
document.getElementById('project-prev').addEventListener('click', () => gallery.prepend(gallery.lastElementChild));
document.getElementById('quote-form').addEventListener('submit', event => {
  event.preventDefault();
  const status = document.getElementById('form-status');
  status.hidden = false;
  status.textContent = 'Form validated. This is a demonstration; no data was sent.';
});

const backToTop = document.getElementById("back-to-top");
function updateBackToTop() {
  backToTop.hidden = window.scrollY < 300;
}
window.addEventListener("scroll", updateBackToTop, { passive: true });
updateBackToTop();
