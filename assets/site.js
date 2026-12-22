(function(){
  // Language switch: elements with data-si swap text; choice remembered per browser
  var store={get:function(){try{return localStorage.getItem('tm-lang')}catch(e){return null}},set:function(v){try{localStorage.setItem('tm-lang',v)}catch(e){}}};
  var nodes=[].slice.call(document.querySelectorAll('[data-si]'));
  nodes.forEach(function(n){n.setAttribute('data-en',n.innerHTML)});
  function setLang(l){
    nodes.forEach(function(n){n.innerHTML=l==='si'?n.getAttribute('data-si'):n.getAttribute('data-en')});
    document.documentElement.lang=l==='si'?'si':'en';
    document.body.classList.toggle('si',l==='si');
    document.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});
    store.set(l);
  }
  document.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){setLang(b.dataset.l)})});
  setLang(store.get()==='si'?'si':'en');

  // Moment finder
  var res=document.getElementById('finder-result');
  var map={
    morning:{card:'c1',en:'Your match: <a href="teas.html#everyday">Premium Ceylon Leaf Tea 400g</a>. About 200 family cups for Rs 1,480.',si:'ඔබට ගැළපෙන්නේ: <a href="teas.html#everyday">ප්‍රීමියම් සිලෝන් කොළ තේ 400g</a>. රු. 1,480කට පවුලට කෝප්ප 200ක් පමණ.'},
    evening:{card:'c2',en:'Your match: <a href="teas.html#evening">Sunset in Paradise</a>. A light green tea with mango and ginger to end the day.',si:'ඔබට ගැළපෙන්නේ: <a href="teas.html#evening">සන්සෙට් ඉන් පැරඩයිස්</a>. දවස අවසන් කරන්න අඹ හා ඉඟුරු සහිත හරිත තේ.'},
    wellness:{card:'c3',en:'Your match: <a href="teas.html#wellness">Ceylon Cinnamon with Ginger and Cardamom</a>. True cinnamon, no caffeine.',si:'ඔබට ගැළපෙන්නේ: <a href="teas.html#wellness">කුරුඳු, ඉඟුරු හා එනසාල් පානය</a>. සැබෑ කුරුඳු, කැෆේන් නැත.'}
  };
  document.querySelectorAll('.finder .chip').forEach(function(c){
    c.addEventListener('click',function(){
      document.querySelectorAll('.finder .chip').forEach(function(x){x.setAttribute('aria-pressed','false')});
      c.setAttribute('aria-pressed','true');
      var m=map[c.dataset.m]; var si=document.body.classList.contains('si');
      if(res){res.innerHTML=si?m.si:m.en}
      document.querySelectorAll('.card').forEach(function(k){k.classList.remove('hl')});
      var card=document.getElementById(m.card); if(card){card.classList.add('hl')}
    });
  });

  // Cost-per-cup calculator
  var cups=document.getElementById('cups'), people=document.getElementById('people');
  function fmt(n){return 'Rs '+Math.round(n).toLocaleString('en-LK')}
  function calc(){
    if(!cups)return;
    var perMonth=+cups.value*+people.value*30;
    document.getElementById('cups-v').textContent=cups.value;
    document.getElementById('people-v').textContent=people.value;
    document.getElementById('o1').textContent=fmt(perMonth*1480/200);
    document.getElementById('o2').textContent=fmt(perMonth*1200/40);
    document.getElementById('o3').textContent=fmt(perMonth*2000/20);
    document.getElementById('cpm').textContent=perMonth.toLocaleString('en-LK');
  }
  if(cups){cups.addEventListener('input',calc);people.addEventListener('input',calc);calc()}

  // Reveal on scroll
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
  } else {document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')})}
})();
