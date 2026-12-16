// Mobile / tablet navigation toggle
(function () {
  var header = document.querySelector('.header');
  var btn = document.getElementById('nav-btn');
  if (!header || !btn) return;

  function setOpen(open) {
    header.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', String(open));
    var icon = btn.querySelector('i');
    if (icon) icon.className = open ? 'fa-solid fa-xmark' : 'fa-solid fa-bars';
  }

  btn.addEventListener('click', function () {
    setOpen(!header.classList.contains('open'));
  });

  // Close after choosing a link
  document.querySelectorAll('#site-nav a').forEach(function (a) {
    a.addEventListener('click', function () { setOpen(false); });
  });

  // Close with Escape
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') setOpen(false);
  });

  // Reset when resizing back to desktop
  window.addEventListener('resize', function () {
    if (window.innerWidth > 900) setOpen(false);
  });
})();