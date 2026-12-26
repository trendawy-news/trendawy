(function(){
  // تاريخ اليوم في الشريط العلوي: يُحسب من ساعة الزائر، فلا يبقى تاريخ الصفحة قديمًا لو تأخر البناء
  var d = new Date();
  var txt = d.toLocaleDateString('ar-EG-u-nu-latn', {day:'numeric', month:'long', year:'numeric'});
  document.querySelectorAll('[data-today]').forEach(function(el){ el.textContent = txt; });

  // البحث المحلي: يفلتر البطاقات في الصفحة الرئيسية عبر ?q=
  var q = new URLSearchParams(location.search).get('q');
  if(q){
    var needle = q.trim();
    document.querySelectorAll('.latest .card, .grid .card').forEach(function(c){
      var hit = c.textContent.indexOf(needle) !== -1;
      c.style.display = hit ? '' : 'none';
    });
    var h = document.querySelector('.sec-title span');
    if(h){ h.textContent = 'نتائج البحث: ' + needle; }
  }
})();
