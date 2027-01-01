/* Gunda Gardi - site interactions */
(function () {
  // Header scroll
  const header = document.getElementById('site-header');
  function onScroll() {
    if (!header) return;
    header.classList.toggle('scrolled', window.scrollY > 20);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile nav
  const toggle = document.getElementById('nav-toggle');
  const nav = document.getElementById('main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.classList.toggle('open', open);
    });
    // close when clicking a link (mobile)
    nav.querySelectorAll('a.nav-link').forEach(function (a) {
      a.addEventListener('click', function () {
        if (window.innerWidth <= 980) {
          nav.classList.remove('open');
          toggle.classList.remove('open');
          toggle.setAttribute('aria-expanded', 'false');
        }
      });
    });
  }

  // Mobile dropdown tap
  document.querySelectorAll('.nav-drop > .nav-link').forEach(function (link) {
    link.addEventListener('click', function (e) {
      if (window.innerWidth <= 980) {
        e.preventDefault();
        const drop = link.parentElement;
        drop.classList.toggle('open');
      }
    });
  });

  // Reveal on scroll
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { obs.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('visible'); });
  }
})();

// Demo booking (service detail)
function handleDemoBooking(e) {
  e.preventDefault();
  const form = document.getElementById('demo-booking-form');
  const conf = document.getElementById('booking-confirmation');
  const caseNo = document.getElementById('case-no');
  if (caseNo) {
    const n = Math.floor(1000 + Math.random() * 9000);
    caseNo.textContent = 'GG-' + n + '-F';
  }
  if (form) form.style.display = 'none';
  if (conf) conf.classList.add('show');
  return false;
}
function resetDemoBooking() {
  const form = document.getElementById('demo-booking-form');
  const conf = document.getElementById('booking-confirmation');
  if (form) { form.reset(); form.style.display = 'flex'; }
  if (conf) conf.classList.remove('show');
}

// How it works demo
function pickDemo(btn) {
  const key = btn.getAttribute('data-result');
  const map = window.__demoMap || {};
  const data = map[key];
  if (!data) return;
  document.querySelectorAll('.demo-choice').forEach(function (b) { b.classList.remove('active'); });
  btn.classList.add('active');
  const icon = document.getElementById('demo-result-icon');
  const name = document.getElementById('demo-result-name');
  const text = document.getElementById('demo-result-text');
  const link = document.getElementById('demo-result-link');
  if (icon) icon.textContent = data.icon;
  if (name) name.textContent = data.name;
  if (text) text.textContent = data.text;
  if (link) { link.href = data.url; link.textContent = 'Explore ' + data.name; }
}

// P-Map
function selectMarker(btn) {
  const name = btn.getAttribute('data-name');
  const type = btn.getAttribute('data-type');
  const status = btn.getAttribute('data-status');
  document.querySelectorAll('.pmap-marker').forEach(function (m) { m.classList.remove('active'); });
  btn.classList.add('active');
  setMarkerInfo(name, type, status);
}
function selectMarkerByIndex(index) {
  const markers = document.querySelectorAll('.pmap-marker');
  if (markers[index]) {
    selectMarker(markers[index]);
    markers[index].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }
}
function setMarkerInfo(name, type, status) {
  const n = document.getElementById('marker-name');
  const t = document.getElementById('marker-type');
  const s = document.getElementById('marker-status');
  if (n) n.textContent = name;
  if (t) t.textContent = type;
  if (s) s.textContent = status;
}

// Entertainment filter
function filterVideos(category, btn) {
  document.querySelectorAll('.filter-btn').forEach(function (b) { b.classList.remove('active'); });
  btn.classList.add('active');
  document.querySelectorAll('.video-card').forEach(function (card) {
    const cat = card.getAttribute('data-category');
    const show = category === 'all' || cat === category;
    card.style.display = show ? '' : 'none';
  });
}
