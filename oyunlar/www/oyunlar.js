/* Oyunlar uygulamasında her oyunun sonuna eklenir: ⏻ düğmesi uygulamayı kapatmak yerine menüye döner. */
(function () {
  window.exitAvailable = function () { return true; };
  window.doExit = function () {
    try { if (ON.role) leaveOnline(true); } catch (e) {}
    try { save(); } catch (e) {}
    setTimeout(function () { location.href = '../index.html'; }, 300);
  };
  window.__oyunlar = true;
  function fix() {
    var b = document.getElementById('bExit');
    if (b) { b.title = 'Menüye dön'; if (b.classList.contains('hid')) b.classList.remove('hid'); }
    document.querySelectorAll('#box h2, .mgrid button').forEach(function (e) {
      if (/Oyunu kapat/.test(e.innerHTML)) e.innerHTML = e.innerHTML.replace('Oyunu kapat', 'Menüye dön');
    });
    var box = document.getElementById('box');
    if (box && /kapatılsın mı/.test(box.innerHTML)) {
      box.querySelectorAll('p').forEach(function (p) { if (/kapatılsın mı/.test(p.innerHTML)) p.innerHTML = p.innerHTML.replace('Oyun kapatılsın mı?', 'Oyunlar menüsüne dönülsün mü?'); });
      var y = document.getElementById('xYes'); if (y && y.textContent !== 'Menüye dön') y.textContent = 'Menüye dön';
    }
  }
  new MutationObserver(fix).observe(document.documentElement, { childList: true, subtree: true });
  fix();
})();
