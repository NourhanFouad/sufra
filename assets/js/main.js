(function () {
  var b = document.getElementById('burger'), m = document.getElementById('mmenu');
  if (b && m) {
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') === 'true';
      b.setAttribute('aria-expanded', open ? 'false' : 'true');
      m.classList.toggle('open', !open);
    });
    m.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { b.setAttribute('aria-expanded', 'false'); m.classList.remove('open'); }
    });
  }

  var form = document.getElementById('rform');
  if (!form) return;
  var $ = function (id) { return document.getElementById(id); };
  var err = $('ferr'), box = $('preview'), bubble = $('bubble');
  var AR_D = { '0': '\u0660', '1': '\u0661', '2': '\u0662', '3': '\u0663', '4': '\u0664', '5': '\u0665', '6': '\u0666', '7': '\u0667', '8': '\u0668', '9': '\u0669' };
  var date = $('f-date');

  if (date) {
    var t = new Date();
    var iso = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0');
    date.min = iso;
  }

  function fmtDate(v) {
    try {
      var d = new Date(v + 'T12:00:00');
      return new Intl.DateTimeFormat('ar-EG', { weekday: 'long', day: 'numeric', month: 'long' }).format(d);
    } catch (e) { return v; }
  }
  function fmtTime(v) {
    var p = v.split(':'), h = parseInt(p[0], 10), mi = p[1];
    var s = h < 12 ? 'صباحًا' : (h === 12 ? 'ظهرًا' : (h < 17 ? 'بعد الظهر' : 'مساءً'));
    var h12 = h % 12; if (h12 === 0) h12 = 12;
    return String(h12) + (mi === '00' ? '' : ':' + mi) + ' ' + s;
  }
  function arNum(v) { return String(v).replace(/[0-9]/g, function (d) { return AR_D[d]; }); }
  function show(msg) { err.textContent = msg; err.hidden = false; box.hidden = true; }
  function clear() { err.hidden = true; err.textContent = ''; }

  $('rpreview').addEventListener('click', function () {
    clear();
    var name = $('f-name').value.trim();
    var phone = $('f-phone').value.replace(/[^\d+]/g, '');
    var dv = date.value, tv = $('f-time').value, pv = $('f-party').value;
    var occ = $('f-occ').value, notes = $('f-notes').value.trim();

    if (name.length < 2) return show('اكتب الاسم الأول.');
    if (phone.replace(/\D/g, '').length < 10) return show('رقم الموبايل ناقص. اكتب ١١ رقم.');
    if (!dv) return show('اختار اليوم.');
    var chosen = new Date(dv + 'T12:00:00'), now = new Date();
    now.setHours(0, 0, 0, 0);
    if (chosen < now) return show('اليوم اللي اختارته فات. اختار يوم جاي.');
    if (!tv) return show('اختار الوقت.');

    var lines = [
      'حجز ترابيزة — سُفرة',
      'الاسم: ' + name,
      'اليوم: ' + fmtDate(dv),
      'الوقت: ' + fmtTime(tv),
      'عدد الأفراد: ' + arNum(pv)
    ];
    if (occ) lines.push('المناسبة: ' + occ);
    if (notes) lines.push('ملاحظات: ' + notes);
    lines.push('');
    lines.push('المواعيد: ١ ظهرًا – ١٢ منتصف الليل');
    lines.push('ياريت تأكيد الحجز');

    bubble.textContent = lines.join('\n');
    box.hidden = false;
    box.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  });

  ['f-name', 'f-phone', 'f-date', 'f-time', 'f-party'].forEach(function (id) {
    var el = $(id); if (el) el.addEventListener('input', clear);
  });
})();
