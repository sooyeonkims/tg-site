(function(){
var GO='http://hello-dm.kr/marketing/go.php?aid=a250120bH00512204Y';
var st={on:{}};
var IT=['치료비','휴업손해','위자료','후유장해 손해','간병비','교통비 등'];
var PAGES={
 ipwon:['/ipwon/','입원했다면: 입원 합의금 볼 때'],
 hyueop:['/hyueop/','일 못 한 기간: 휴업손해 빠지지 않게'],
 huyu:['/huyujanghae/','후유장해 진단서 받기 전에'],
 habui:['/habuiseo/','합의서에 서명하기 전에'],
 gwasil:['/gwasil/','과실비율에 동의하기 전에'],
 jeop:['/jeopchok/','경미한 사고·접촉사고 합의금']
};
function ga(n,p){try{if(window.gtag)gtag('event',n,p||{})}catch(e){}}
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function nOn(){var n=0;for(var k in st.on)if(st.on[k])n++;return n}
function render(){
 var box=$('#res');if(!box)return;
 var s=st,all=s.q1&&s.q2&&s.q3&&s.q4,show=!!all,msg='네 가지를 골라 주세요.',kind='';
 if(s.q4==='b'){msg='이미 맡긴 로펌이 있다면 그곳과 먼저 상의하세요. 이 사이트에서 연결되는 상담 대상이 아니에요.';show=false;kind='firm'}
 else if(s.q3==='d'){msg='가해자 쪽 형사합의는 이 사이트에서 연결되는 상담 대상이 아니에요.';show=false;kind='offender'}
 else if(s.q3==='c'){msg='차량 수리비만의 문제는 이 사이트에서 연결되는 상담 대상이 아니에요.';show=false;kind='property'}
 var tips=[],next=[];
 if(show){
  kind='ok';
  if(s.q1==='c')tips.push(['이미 서명했다면','합의서에 적힌 내용과 서명 날짜부터 확인해야 해요.']);
  if(s.q2==='a')tips.push(['치료 중이라면','합의 뒤에 생긴 치료비는 다시 청구하기 어려운 경우가 많아요.']);
  if(s.q3==='a')tips.push(['입원·수술했다면','후유장해가 남는지 진단받기 전이라면 서명을 미루는 게 순서예요.']);
  if(s.q2==='b'&&s.q3==='b'&&s.q1!=='b')tips.push(['통원 치료가 끝났다면','보험사가 금액을 어떻게 계산했는지 설명을 들었는지 확인하세요.']);
  if(s.q1==='b')tips.push(['아직 제안 전이라면','합의금 6가지 항목을 알고 통화하면 빠진 것을 바로 짚을 수 있어요.']);
  if(s.q1==='a')tips.push(['회신 기한을 받았다면','보험사가 정한 기한은 법으로 정한 기한이 아니에요.']);
  var n=nOn();
  if(s.q1!=='b'&&n>0&&n<IT.length)tips.push(['제안서에 빠진 항목 '+(IT.length-n)+'개','왜 빠졌는지 상담에서 물어보세요. 내 사고에 해당하는 항목인지 확인할 수 있어요.']);
  msg=(s.q1==='c'?'서명한 뒤라도 확인할 것이 ':'서명 전에 확인할 것이 ')+Math.max(tips.length,1)+'가지 있어요.';
  var here=location.pathname;
  function add(k){var p=PAGES[k];if(p&&p[0]!==here&&next.length<2)next.push(p)}
  if(s.q1==='c'||s.q1==='a')add('habui');
  if(s.q3==='a')add('ipwon');
  if(s.q3==='a'||s.q2==='a')add('huyu');
  add('hyueop');add('gwasil');
 }
 var h='<p class="res-h"><svg width="34" height="30" viewBox="0 0 34 30" aria-hidden="true"><path d="M17 2 L32 28 L2 28 Z" fill="#ffc61a" stroke="#23262a" stroke-width="3" stroke-linejoin="round"/><path d="M17 11 L17 19" stroke="#23262a" stroke-width="3" stroke-linecap="round"/><circle cx="17" cy="23.5" r="1.8" fill="#23262a"/></svg>체크 결과</p>';
 h+='<p class="res-m" role="status">'+esc(msg)+'</p>';
 if(!(s.q1||s.q2||s.q3||s.q4))h+='<p class="res-e">고르면 상담 대상인지, 확인할 것, 신청 버튼이 여기에 나와요.</p>';
 tips.forEach(function(t){h+='<p class="tip"><b>'+esc(t[0])+'</b> '+esc(t[1])+'</p>'});
 if(show){
  h+='<a class="go" href="'+GO+'" target="_blank" rel="sponsored noopener" data-cta="chk-'+esc(document.body.getAttribute('data-p')||'main')+'">'+(s.q1==='c'?'내 상황 상담 신청하기 →':'서명 전에 상담 신청하기 →')+'</a>';
  h+='<p class="n1">신청하면 법무법인 윤중에서 전화가 와요. <b>모르는 번호여도 꼭 받아 주세요.</b> 이 전화를 받아야 상담이 이어지고, 맡길지는 상담 뒤에 직접 정하면 돼요.</p>';
  h+='<p class="n1">버튼을 누르면 윤중 신청 페이지가 열려요. 조금 내리면 나오는 상담내용 칸에 <b>사고 날짜 · 진단 주수 · 보험사 제안 여부</b>를 한 줄 적어 주세요.</p>';
  h+='<p class="n2">번호를 확인하고 한 번만 신청해 주세요. 최근 다른 곳에 같은 상담을 신청했다면 어려울 수 있어요. 가족이 신청하면 신청한 분이, 미성년자는 보호자가 신청하고 전화를 받아 주세요. 지금 해외에 있다면 상담이 어려울 수 있어요. 이 사이트는 개인정보를 받지 않아요.</p>';
  if(next.length){h+='<div class="more"><p>신청 전에 더 보고 싶다면</p>';next.forEach(function(p){h+='<a href="'+p[0]+'" data-cta="more">'+esc(p[1])+' <span aria-hidden="true">→</span></a>'});h+='</div>'}
 }
 var prev=box.getAttribute('data-k'),key=kind+msg;box.innerHTML=h;if(prev!==null&&prev!==key){box.classList.remove('pop');void box.offsetWidth;box.classList.add('pop')}box.setAttribute('data-k',key);
 if(all&&!st._sent){st._sent=1;ga('check_result',{result:kind,page:location.pathname})}
 if(!all)st._sent=0;
}
function tally(){
 var t=$('#tally');if(!t)return;var n=nOn(),L=IT.length,up=t.getAttribute('data-dir')||'↓';
 var m=n===0?'제안서를 펴고, 적혀 있는 항목을 눌러 보세요.':n===L?'6개 항목이 다 있네요. 각 항목이 내 상황에 맞게 계산됐는지는 상담에서 확인할 수 있어요.':'제안서에서 못 찾은 항목 '+(L-n)+'개. 내 사고에 해당하는데 빠졌다면 상담에서 이유를 확인해 보세요.';
 t.classList.remove('pop');void t.offsetWidth;t.classList.add('pop');t.innerHTML=esc(m)+' <a href="#chk" data-cta="tally">30초 체크 '+up+'</a>';
}
document.addEventListener('click',function(e){
 var c=e.target.closest&&e.target.closest('.chip[data-q]');
 if(c){var q=c.getAttribute('data-q'),v=c.getAttribute('data-v');st[q]=v;$$('.chip[data-q="'+q+'"]').forEach(function(b){b.setAttribute('aria-pressed',b===c?'true':'false')});if(!st._started){st._started=1;ga('check_start',{page:location.pathname})}render();return}
 var it=e.target.closest&&e.target.closest('.it[data-i]');
 if(it){var i=it.getAttribute('data-i');st.on[i]=!st.on[i];it.setAttribute('aria-pressed',st.on[i]?'true':'false');it.querySelector('.bx').textContent=st.on[i]?'✓':'';ga('item_toggle',{item:IT[i]});tally();render();return}
});
render();tally();
try{if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});$$('.box,.flow,.sign,.prose h2').forEach(function(el){var r=el.getBoundingClientRect();if(r.top>innerHeight){el.classList.add('rv');io.observe(el)}})}}catch(e){}
})();
