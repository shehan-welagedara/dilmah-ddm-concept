(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var store={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
function L(en,si){return '<span lang="en">'+en+'</span><span lang="si">'+si+'</span>'}
var D=window.TM||{};

/* language */
function setLang(l){
  document.documentElement.setAttribute('data-lang',l);
  $$('.lang button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.l===l))});
  store.set('tm-lang',l);
}
$$('.lang button').forEach(function(b){b.addEventListener('click',function(){setLang(b.dataset.l)})});
setLang(document.documentElement.getAttribute('data-lang')||'en');

/* toast */
var toastEl=document.createElement('div');toastEl.className='toast';toastEl.setAttribute('role','status');document.body.appendChild(toastEl);
var tt;function toast(h){toastEl.innerHTML=h;toastEl.classList.add('show');clearTimeout(tt);tt=setTimeout(function(){toastEl.classList.remove('show')},2600)}

/* reveal */
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
  $$('.rv').forEach(function(el){io.observe(el)});
}else{$$('.rv').forEach(function(el){el.classList.add('in')})}

/* desktop hero: moment tabs with auto rotation */
var tabs=$$('.d-hero .tab'),slides=$$('.stage .slide'),bars=$$('.stage .progress i'),cur=0,rot;
function show(i,user){
  cur=i;
  tabs.forEach(function(t,k){t.setAttribute('aria-selected',String(k===i))});
  slides.forEach(function(s,k){s.classList.toggle('on',k===i)});
  bars.forEach(function(b,k){b.classList.remove('on');b.classList.toggle('done',k<i);void b.offsetWidth;if(k===i)b.classList.add('on')});
  clearTimeout(rot);
  rot=setTimeout(function(){show((cur+1)%slides.length)},7000);
}
if(slides.length){tabs.forEach(function(t,k){t.addEventListener('click',function(){show(k,true)})});show(0)}

/* desktop journey: sticky image follows the step in view */
var steps=$$('.journey .step'),pics=$$('.journey .pin img');
if(steps.length&&'IntersectionObserver' in window){
  var jo=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=steps.indexOf(e.target);steps.forEach(function(s,k){s.classList.toggle('on',k===i)});pics.forEach(function(p,k){p.classList.toggle('on',k===i)})}})},{rootMargin:'-45% 0px -45% 0px'});
  steps.forEach(function(s){jo.observe(s)});
}

/* mobile snap dots */
$$('[data-snap]').forEach(function(sc){
  var dots=$$('i',$('#'+sc.dataset.snap));
  sc.addEventListener('scroll',function(){var w=sc.firstElementChild.getBoundingClientRect().width+12;var i=Math.round(sc.scrollLeft/w);dots.forEach(function(d,k){d.classList.toggle('on',k===i)})},{passive:true});
});

/* dialogs */
function open(id){var d=document.getElementById(id);if(!d)return;if(d.showModal){d.showModal()}else{d.setAttribute('open','')}if(id==='dlg-quiz')quizStart();if(id==='dlg-trivia')trivStart();if(id==='dlg-calc')calc()}
$$('[data-open]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();open(b.dataset.open);if(b.dataset.tea)pickTea(b.dataset.tea)})});
$$('dialog').forEach(function(d){
  d.addEventListener('click',function(e){if(e.target===d)d.close()});
  $$('.x',d).forEach(function(x){x.addEventListener('click',function(){d.close()})});
});
if(location.hash&&location.hash.indexOf('#open-')===0){setTimeout(function(){open('dlg-'+location.hash.slice(6))},300)}

/* taste quiz */
var Q=D.quiz||[],qi=0,score={p1:0,p2:0,p3:0};
function quizStart(){qi=0;score={p1:0,p2:0,p3:0};quizRender()}
function quizRender(){
  var box=$('#quiz-body');if(!box)return;
  var bar='<div class="qbar">'+Q.map(function(_,k){return '<i class="'+(k<=qi?'on':'')+'"></i>'}).join('')+'</div>';
  if(qi<Q.length){
    var q=Q[qi];
    box.innerHTML=bar+'<h3 style="font-size:1.35rem;margin-top:14px">'+L(q.en,q.si)+'</h3><div class="opts">'+q.o.map(function(o,k){return '<button class="opt" data-k="'+k+'">'+L(o.en,o.si)+'</button>'}).join('')+'</div>';
    $$('.opt',box).forEach(function(b){b.addEventListener('click',function(){var o=q.o[+b.dataset.k];for(var p in o.s){score[p]+=o.s[p]}qi++;quizRender()})});
  }else{
    var best='p1';['p2','p3'].forEach(function(p){if(score[p]>score[best])best=p});
    var r=D.products[best];store.set('tm-match',best);if(typeof pickTea==='function'&&fg)pickTea(best);
    box.innerHTML=bar+'<p class="eyebrow" style="margin-top:16px">'+L('Your tea','ඔබේ තේ')+'</p><div class="result"><img src="'+r.img+'" alt=""><div><h3>'+r.name+'</h3><p class="price" style="font-size:1.3rem;color:var(--deep)">'+r.price+'</p><p style="font-size:.9rem;color:var(--soft)">'+L(r.why_en,r.why_si)+'</p></div></div><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="teas.html#'+r.anchor+'">'+L('See this tea','මෙම තේ බලන්න')+'</a><button class="btn line" data-again>'+L('Try again','නැවත උත්සාහ කරන්න')+'</button></div>';
    $('[data-again]',box).addEventListener('click',quizStart);
  }
}

/* brew timer */
var T=D.timer||{},tea='p1',left=0,total=0,tick=null;
var fg=$('#ring-fg'),C=2*Math.PI*96;
if(fg){fg.style.strokeDasharray=C;fg.style.strokeDashoffset=0}
function fmt(s){return Math.floor(s/60)+':'+('0'+(s%60)).slice(-2)}
function pickTea(p){
  if(!T[p])return;tea=p;stop();total=left=T[p].sec;draw();
  $$('#dlg-timer .seg button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.tea===p))});
  var tip=$('#timer-tip');if(tip)tip.innerHTML=L(T[p].en,T[p].si);
  if(fg)fg.style.stroke=T[p].c;
}
function draw(){var t=$('#ring-t');if(t)t.textContent=fmt(left);if(fg)fg.style.strokeDashoffset=C*(1-left/total)}
function stop(){clearInterval(tick);tick=null;var b=$('#timer-go');if(b)b.innerHTML=L('Start brewing','පෙරීම අරඹන්න')}
var go=$('#timer-go');
if(go){
  go.addEventListener('click',function(){
    if(tick){stop();return}
    if(left<=0){left=total;draw()}
    go.innerHTML=L('Pause','නවත්වන්න');
    tick=setInterval(function(){left--;draw();if(left<=0){stop();toast(L('Your tea is ready. Enjoy!','ඔබේ තේ සූදානම්. රසවිඳින්න!'));logCup(true)}},1000);
  });
  $$('#dlg-timer .seg button').forEach(function(b){b.addEventListener('click',function(){pickTea(b.dataset.tea)})});
  $('#timer-reset').addEventListener('click',function(){stop();left=total;draw()});
  pickTea(store.get('tm-match')||'p1');
}

/* cost calculator */
var cups=$('#c-cups'),ppl=$('#c-ppl');
function money(n){return 'Rs '+Math.round(n).toLocaleString('en-LK')}
function calc(){
  if(!cups)return;
  var m=+cups.value*+ppl.value*30;
  $('#c-cups-v').textContent=cups.value;$('#c-ppl-v').textContent=ppl.value;
  $('#c-o1').textContent=money(m*1480/200);$('#c-o2').textContent=money(m*1200/40);$('#c-o3').textContent=money(m*2000/20);
  $('#c-m').textContent=m.toLocaleString('en-LK');
}
if(cups){cups.addEventListener('input',calc);ppl.addEventListener('input',calc);calc()}

/* trivia */
var V=D.trivia||[],vi=0,vs=0;
function trivStart(){vi=0;vs=0;trivRender()}
function trivRender(){
  var box=$('#triv-body');if(!box)return;
  var bar='<div class="qbar">'+V.map(function(_,k){return '<i class="'+(k<vi?'on':'')+'"></i>'}).join('')+'</div>';
  if(vi<V.length){
    var q=V[vi];
    box.innerHTML=bar+'<p style="color:var(--soft);font-size:.85rem;margin-top:10px">'+L('Question '+(vi+1)+' of '+V.length,'ප්‍රශ්නය '+(vi+1)+' / '+V.length)+'</p><h3 style="font-size:1.3rem;margin-top:6px">'+L(q.en,q.si)+'</h3><div class="opts">'+q.o.map(function(o,k){return '<button class="opt" data-k="'+k+'">'+L(o[0],o[1])+'</button>'}).join('')+'</div><p class="fact" style="font-size:.9rem;color:var(--soft);min-height:2.6em"></p>';
    var done=false;
    $$('.opt',box).forEach(function(b){b.addEventListener('click',function(){
      if(done)return;done=true;var k=+b.dataset.k;
      if(k===q.a){vs++;b.classList.add('right')}else{b.classList.add('wrong');$$('.opt',box)[q.a].classList.add('right')}
      $('.fact',box).innerHTML=L(q.f[0],q.f[1]);
      setTimeout(function(){vi++;trivRender()},2200);
    })});
  }else{
    var best=+(store.get('tm-trivia')||0);if(vs>best)store.set('tm-trivia',vs);
    box.innerHTML=bar+'<div style="text-align:center;padding:20px 0"><p class="price" style="font-size:4rem;color:var(--deep);line-height:1">'+vs+'/'+V.length+'</p><p style="margin:10px 0 20px;color:var(--soft)">'+L(vs>=4?'A true Ceylon tea expert.':'Good start. Try again to beat your score.',vs>=4?'සැබෑ සිලෝන් තේ විශේෂඥයෙක්.':'හොඳ ආරම්භයක්. ලකුණු වැඩි කරගන්න නැවත උත්සාහ කරන්න.')+'</p><button class="btn" data-again>'+L('Play again','නැවත සෙල්ලම් කරන්න')+'</button></div>';
    $('[data-again]',box).addEventListener('click',trivStart);
  }
}

/* daily ritual tracker (this browser only) */
function week(){var d=new Date(),out=[];for(var i=6;i>=0;i--){var x=new Date(d);x.setDate(d.getDate()-i);out.push(x.toISOString().slice(0,10))}return out}
function logs(){try{return JSON.parse(store.get('tm-cups')||'[]')}catch(e){return []}}
function renderRitual(){
  var w=week(),l=logs(),names=D.days||[['M','M'],['T','T'],['W','W'],['T','T'],['F','F'],['S','S'],['S','S']];
  $$('.ritual .week').forEach(function(box){
    box.innerHTML=w.map(function(day,k){var dt=new Date(day+'T00:00:00');var n=names[(dt.getDay()+6)%7];return '<div class="day'+(l.indexOf(day)>-1?' done':'')+(k===6?' today':'')+'"><i>'+(l.indexOf(day)>-1?'&#10003;':'')+'</i>'+L(n[0],n[1])+'</div>'}).join('');
  });
  var streak=0;for(var i=w.length-1;i>=0;i--){if(l.indexOf(w[i])>-1)streak++;else break}
  $$('.streak').forEach(function(s){s.textContent=streak});
}
function logCup(silent){var t=new Date().toISOString().slice(0,10),l=logs();if(l.indexOf(t)<0){l.push(t);store.set('tm-cups',JSON.stringify(l.slice(-30)))}renderRitual();if(!silent)toast(L('Cup logged. See you tomorrow!','කෝප්පය සටහන් කළා. හෙට හමුවෙමු!'))}
$$('[data-log]').forEach(function(b){b.addEventListener('click',function(){logCup(false)})});
renderRitual();

/* story viewer */
var S=D.stories||{},sv=$('#sv'),sk=null,si=0,st=null;
function svShow(){
  var s=S[sk],f=s.frames[si];
  $('.frame img',sv).src=f.img;
  $('.who',sv).innerHTML='<img src="'+s.face+'" alt="">'+L(s.en,s.si);
  $('.txt',sv).innerHTML='<h3>'+L(f.h[0],f.h[1])+'</h3><p>'+L(f.p[0],f.p[1])+'</p>'+(f.cta?'<a class="btn light" href="'+f.cta[0]+'">'+L(f.cta[1],f.cta[2])+'</a>':'');
  $('.bars',sv).innerHTML=s.frames.map(function(_,k){return '<i class="'+(k<si?'done':k===si?'on':'')+'"><b></b></i>'}).join('');
  clearTimeout(st);st=setTimeout(svNext,5000);
}
function svNext(){if(si<S[sk].frames.length-1){si++;svShow()}else{svClose()}}
function svPrev(){if(si>0){si--;svShow()}}
function svClose(){clearTimeout(st);sv.classList.remove('open');document.body.style.overflow='';var b=$('[data-story="'+sk+'"]');if(b)b.classList.add('seen');var seen=JSON.parse(store.get('tm-seen')||'[]');if(seen.indexOf(sk)<0){seen.push(sk);store.set('tm-seen',JSON.stringify(seen))}}
if(sv){
  $$('[data-story]').forEach(function(b){b.addEventListener('click',function(){sk=b.dataset.story;si=0;sv.classList.add('open');document.body.style.overflow='hidden';svShow()})});
  $('.tap.r',sv).addEventListener('click',svNext);$('.tap.l',sv).addEventListener('click',svPrev);$('.close',sv).addEventListener('click',svClose);
  document.addEventListener('keydown',function(e){if(!sv.classList.contains('open'))return;if(e.key==='Escape')svClose();if(e.key==='ArrowRight')svNext();if(e.key==='ArrowLeft')svPrev()});
  try{JSON.parse(store.get('tm-seen')||'[]').forEach(function(k){$$('[data-story="'+k+'"]').forEach(function(b){b.classList.add('seen')})})}catch(e){}
}
})();
