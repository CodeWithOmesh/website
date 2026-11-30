// Apply the visitor's saved theme before the page paints. Light is the default look.
(function () {
  var t; try { t = localStorage.getItem('cwo-theme'); } catch (e) {}
  document.documentElement.dataset.theme = t === 'dark' ? 'dark' : 'light';
})();
