import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Dọn ảnh bằng cách vuốt", page_icon="🖼️", layout="centered")
st.markdown(
    "<style>header,footer{visibility:hidden}.block-container{padding:0}</style>",
    unsafe_allow_html=True,
)

HTML = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Dọn ảnh bằng cách vuốt</title>
<meta name="claude:search" content="Web dọn album ảnh trên điện thoại: chọn ảnh, vuốt trái để xóa, vuốt phải để giữ lại. Chia mục theo tháng và năm 2022 đến 2026, ảnh chụp màn hình, ảnh tải về hoặc từ Zalo và Messenger, ảnh trùng lặp, ảnh dung lượng lớn. Giống kiểu vuốt thẻ của Tinder, xuất danh sách ảnh cần xóa.">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>
:root{--bg:#f4f4f2;--fg:#1c1c1e;--mut:#6b6b70;--card:#fff;--line:#dcdcd8;--keep:#18a058;--del:#e5484d;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px);color-scheme:light dark}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#111113;--fg:#f2f2f3;--mut:#9a9aa1;--card:#1c1c1f;--line:#2e2e33;--keep:#3ecf8e;--del:#ff6369}}
:root[data-theme="dark"]{--bg:#111113;--fg:#f2f2f3;--mut:#9a9aa1;--card:#1c1c1f;--line:#2e2e33;--keep:#3ecf8e;--del:#ff6369}
*{box-sizing:border-box}html{height:100%;scroll-padding-top:env(safe-area-inset-top,0px)}
body{margin:0;min-height:100%;background:var(--bg);color:var(--fg);font:16px/1.4 -apple-system,"SF Pro Text","Segoe UI",Roboto,sans-serif;-webkit-tap-highlight-color:transparent}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:10}
main{max-width:560px;margin:0 auto;padding:16px}
h1{font-size:26px;margin:8px 0 4px;letter-spacing:-.02em}h2{font-size:15px;margin:22px 0 8px;color:var(--mut);font-weight:600}
p{margin:4px 0;color:var(--mut)}
button,.btn{font:inherit;border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:12px;padding:12px 16px;cursor:pointer}
button.pri{background:var(--fg);color:var(--bg);border-color:var(--fg)}
button:focus-visible{outline:2px solid var(--keep);outline-offset:2px}
.pick{display:block;text-align:center;padding:18px;margin-top:14px}
.chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}
.chips button{white-space:nowrap;padding:8px 14px}.chips .on{background:var(--fg);color:var(--bg)}
.months{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:8px}
.months button{padding:10px 4px;text-align:center}.months small{display:block;color:var(--mut);font-size:12px}
.months button:disabled{opacity:.35}
.rows button{display:flex;justify-content:space-between;width:100%;margin-bottom:8px;text-align:left}
.rows span{color:var(--mut)}
.bar{height:6px;background:var(--line);border-radius:3px;margin-top:10px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:var(--keep)}
#deck{position:fixed;inset:0;background:var(--bg);z-index:5;display:none;flex-direction:column;padding:calc(env(safe-area-inset-top,0px) + 8px) 12px calc(env(safe-area-inset-bottom,0px) + 12px)}
.top{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:4px 0 8px}
.top b{font-size:15px}.top span{color:var(--mut);font-size:14px}
.stage{flex:1;position:relative;min-height:0}
.card{position:absolute;inset:0;background:var(--card);border-radius:20px;border:1px solid var(--line);overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;display:flex;flex-direction:column}
.card img{flex:1;min-height:0;width:100%;object-fit:contain;pointer-events:none;background:#000}
.card .meta{padding:10px 14px;font-size:13px;color:var(--mut);word-break:break-all}
.card.back{transform:scale(.95);opacity:.6}
.tag{position:absolute;top:18px;padding:6px 14px;border:3px solid;border-radius:10px;font-weight:800;font-size:22px;opacity:0;pointer-events:none}
.tag.k{left:16px;color:var(--keep);transform:rotate(-10deg)}.tag.d{right:16px;color:var(--del);transform:rotate(10deg)}
.acts{display:flex;justify-content:center;gap:18px;padding-top:12px}
.acts button{width:68px;height:68px;border-radius:50%;font-size:26px;padding:0}
.acts .d{color:var(--del);border-color:var(--del)}.acts .k{color:var(--keep);border-color:var(--keep)}.acts .u{width:52px;height:52px;align-self:center;font-size:20px}
.end{margin:auto;text-align:center;display:flex;flex-direction:column;gap:10px;max-width:320px}
#review{display:none}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:12px 0}
.grid div{position:relative;aspect-ratio:1;border-radius:10px;overflow:hidden;background:var(--line)}
.grid img{width:100%;height:100%;object-fit:cover}
.grid em{position:absolute;left:0;right:0;bottom:0;background:#000a;color:#fff;font:10px/1.2 sans-serif;padding:2px 4px;font-style:normal;word-break:break-all}
ol{padding-left:20px;color:var(--mut)}
@media(prefers-reduced-motion:reduce){.card{transition:none!important}}
</style>
</head>
<body>
<main id="home">
<h1>Dọn ảnh bằng cách vuốt</h1>
<p>Vuốt trái để xóa, vuốt phải để giữ lại. Mỗi ảnh chỉ chọn một trong hai.</p>
<label class="btn pick pri"><input id="file" type="file" accept="image/*" multiple hidden>Chọn ảnh từ thư viện</label>
<div class="bar" id="bar" style="display:none"><i></i></div><p id="stat"></p>
<div id="lib">
<h2>Theo tháng</h2><div class="chips" id="years"></div><div class="months" id="months"></div>
<h2>Theo loại</h2><div class="rows" id="rows"></div>
<button class="pri" id="toReview" style="width:100%;margin-top:8px"></button>
<h2>Số ảnh mỗi trang</h2><div style="display:flex;gap:8px;align-items:center"><input id="ps" type="number" min="10" max="2000" value="500" style="font:inherit;padding:10px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--fg);width:110px"><p>ảnh</p></div>
</div>
</main>

<section id="deck">
<div class="top"><button id="back">‹ Thoát</button><b id="title"></b><span id="cnt"></span></div>
<div class="stage" id="stage"></div>
<div class="acts"><button class="d" id="bd" aria-label="Xóa">✕</button><button class="u" id="bu" aria-label="Hoàn tác">↶</button><button class="k" id="bk" aria-label="Giữ">✓</button></div>
</section>

<main id="review">
<button id="rb">‹ Quay lại</button>
<h1 id="rt"></h1>
<p>Chạm vào ảnh để bỏ khỏi danh sách xóa.</p>
<div class="grid" id="grid"></div>
<button class="pri" id="copy" style="width:100%">Sao chép tên file</button>
<h2>Cách xóa trong app Ảnh</h2>
<ol><li>Mở app Ảnh, vào ô Tìm kiếm, dán tên file (ví dụ IMG_1234) để tìm từng ảnh. Chọn rồi xóa.</li><li>Hoặc xem đúng ngày chụp ghi trên ảnh, bấm Chọn và xóa nhiều ảnh cùng lúc.</li><li>Cuối cùng vào Đã xóa gần đây để xóa hẳn.</li></ol>
<button id="clean" style="width:100%">Đã xóa xong, dọn danh sách</button>
</main>

<script>
const $=s=>document.querySelector(s);
let items=[],cat=null,deck=[],idx=0,hist=[],year=2026,PS=500,saved={};
const KEY='vuot-anh-dec';
try{saved=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(saved))}catch(e){}};
const kOf=f=>f.name+'|'+f.size+'|'+f.lastModified;
const fmt=b=>b>1e6?(b/1e6).toFixed(1)+' MB':Math.round(b/1e3)+' KB';
const url=i=>i.url||(i.url=URL.createObjectURL(i.file));

async function meta(f){
  const r={date:new Date(f.lastModified),exif:false};
  try{
    const s=await f.slice(0,131072).arrayBuffer();
    const t=new TextDecoder('latin1').decode(s);
    const m=t.match(/(\d{4}):(\d{2}):(\d{2}) (\d{2}):(\d{2}):(\d{2})/);
    if(m&&+m[1]>1990){r.date=new Date(+m[1],+m[2]-1,+m[3],+m[4],+m[5]);r.exif=true}
  }catch(e){}
  return r;
}
async function hash(f){
  try{
    const bmp=await createImageBitmap(f,{resizeWidth:9,resizeHeight:8,resizeQuality:'low'});
    const c=document.createElement('canvas');c.width=9;c.height=8;
    const x=c.getContext('2d');x.drawImage(bmp,0,0);bmp.close&&bmp.close();
    const d=x.getImageData(0,0,9,8).data;let a=0,b=0,n=0;
    for(let y=0;y<8;y++)for(let i=0;i<8;i++){
      const p=(y*9+i)*4,q=p+4,g1=d[p]+d[p+1]+d[p+2],g2=d[q]+d[q+1]+d[q+2];
      const bit=g1>g2?1:0;if(n<32)a=(a<<1)|bit;else b=(b<<1)|bit;n++}
    return[a>>>0,b>>>0];
  }catch(e){return null}
}
const pop=v=>{v=v-((v>>>1)&0x55555555);v=(v&0x33333333)+((v>>>2)&0x33333333);return(((v+(v>>>4))&0xF0F0F0F)*0x1010101)>>>24};

$('#file').onchange=async e=>{
  const fs=[...e.target.files];if(!fs.length)return;
  $('#bar').style.display='block';$('#stat').textContent='Đang đọc ảnh...';
  items=[];let done=0;
  const seen=new Set();
  const q=fs.filter(f=>{const k=kOf(f);if(seen.has(k))return false;seen.add(k);return true});
  let p=0;
  async function worker(){
    while(p<q.length){
      const f=q[p++],m=await meta(f),h=null;
      const nm=f.name,low=nm.toLowerCase();
      const shot=/screenshot|chụp màn/i.test(nm)||(f.type==='image/png'&&!m.exif);
      const src=!shot&&(/zalo|messenger|fb_img|received|whatsapp|telegram|download|viber|^[0-9a-f-]{20,}|^\d{10,}/i.test(nm)||!m.exif);
      items.push({file:f,name:nm,size:f.size,date:m.date,h,shot,src,big:f.size>=5e6,dup:-1,dec:saved[kOf(f)]||null,key:kOf(f)});
      done++;$('#bar i').style.width=done*100/q.length+'%';$('#stat').textContent=done+' / '+q.length+' ảnh';
    }
  }
  await Promise.all([worker(),worker(),worker(),worker()]);
  items.sort((a,b)=>a.date-b.date);
  $('#lib').style.display='block';home();
  $('#bar i').style.width='0';$('#stat').textContent='Đang tìm ảnh trùng lặp...';
  let hd=0;
  for(const it of items){it.h=await Promise.race([hash(it.file),new Promise(r=>setTimeout(()=>r(null),2500))]);hd++;if(hd%20==0){$('#bar i').style.width=hd*100/items.length+'%';$('#stat').textContent='Tìm ảnh trùng: '+hd+' / '+items.length}}
  const hs=items.filter(i=>i.h);let g=0;
  for(let a=0;a<hs.length;a++)for(let b=a+1;b<hs.length;b++){
    const A=hs[a],B=hs[b];
    if(pop(A.h[0]^B.h[0])+pop(A.h[1]^B.h[1])<=4){
      if(A.dup<0&&B.dup<0)A.dup=B.dup=g++;else if(A.dup<0)A.dup=B.dup;else if(B.dup<0)B.dup=A.dup}
  }
  items.sort((a,b)=>a.date-b.date);
  $('#bar').style.display='none';$('#stat').textContent=items.length+' ảnh đã sẵn sàng.';
  $('#lib').style.display='block';home();
};

const matchers={all:i=>true,shot:i=>i.shot,src:i=>i.src,big:i=>i.big,dup:i=>i.dup>=0};
function match(i,c){
  if(c.startsWith('m:')){const[y,m]=c.slice(2).split('-');return i.date.getFullYear()==y&&i.date.getMonth()+1==+m}
  return matchers[c](i);
}
const left=c=>items.filter(i=>i.dec==null&&match(i,c)).length;
function home(){
  PS=Math.max(10,+$('#ps').value||500);
  const ys=[2022,2023,2024,2025,2026];
  $('#years').innerHTML=ys.map(y=>`<button class="${y==year?'on':''}" data-y="${y}">${y}</button>`).join('');
  $('#months').innerHTML=Array.from({length:12},(_,k)=>{
    const c='m:'+year+'-'+(k+1),n=left(c);
    return`<button data-c="${c}" ${n?'':'disabled'}>Tháng ${k+1}<small>${n} ảnh</small></button>`}).join('');
  const L=[['all','Tất cả ảnh'],['shot','Ảnh chụp màn hình'],['src','Ảnh tải về, Zalo, Messenger'],['dup','Ảnh trùng lặp'],['big','Ảnh dung lượng lớn (5 MB trở lên)']];
  $('#rows').innerHTML=L.map(([c,t])=>`<button data-c="${c}">${t}<span>${left(c)} chưa xem</span></button>`).join('');
  const d=items.filter(i=>i.dec==='d').length;
  $('#toReview').textContent='Xem danh sách cần xóa ('+d+' ảnh)';
}
$('#years').onclick=e=>{const y=e.target.dataset.y;if(y){year=+y;home()}};
$('#months').onclick=e=>{const b=e.target.closest('button');if(b&&b.dataset.c)open(b.dataset.c)};
$('#rows').onclick=e=>{const b=e.target.closest('button');if(b)open(b.dataset.c)};
$('#toReview').onclick=review;

function open(c){
  PS=Math.max(10,+$('#ps').value||500);cat=c;
  deck=items.filter(i=>i.dec==null&&match(i,c));
  if(c==='dup')deck.sort((a,b)=>a.dup-b.dup);
  deck=deck.slice(0,PS);idx=0;hist=[];
  $('#title').textContent=c.startsWith('m:')?'Tháng '+c.split('-')[1]+'/'+c.slice(2,6):$('#rows button[data-c="'+c+'"]').firstChild.textContent;
  $('#deck').style.display='flex';$('#home').style.display='none';draw();
}
function draw(){
  const st=$('#stage');st.innerHTML='';
  $('#cnt').textContent=Math.min(idx+1,deck.length)+' / '+deck.length;
  if(idx>=deck.length){
    const more=left(cat);
    st.innerHTML=`<div class="end"><h1>Xong trang này</h1><p>Đã duyệt ${deck.length} ảnh.</p>${more?`<button class="pri" id="nx">Trang tiếp theo (${more} ảnh còn lại)</button>`:''}<button id="rv">Xem danh sách cần xóa</button><button id="hm">Về trang chủ</button></div>`;
    $('#nx')&&($('#nx').onclick=()=>open(cat));$('#rv').onclick=review;$('#hm').onclick=exit;return;
  }
  const mk=(i,cls)=>{const c=document.createElement('div');c.className='card '+cls;
    c.innerHTML=`<img src="${url(i)}" alt=""><div class="meta">${i.date.toLocaleDateString('vi-VN')} · ${fmt(i.size)}<br>${i.name}</div><span class="tag k">GIỮ</span><span class="tag d">XÓA</span>`;return c};
  if(deck[idx+1])st.appendChild(mk(deck[idx+1],'back'));
  const top=mk(deck[idx],'');st.appendChild(top);bind(top);
}
function bind(c){
  let sx=0,dx=0,on=false;const k=c.querySelector('.k'),d=c.querySelector('.d');
  c.onpointerdown=e=>{on=true;sx=e.clientX;c.setPointerCapture(e.pointerId);c.style.transition='none'};
  c.onpointermove=e=>{if(!on)return;dx=e.clientX-sx;c.style.transform=`translateX(${dx}px) rotate(${dx/18}deg)`;
    k.style.opacity=Math.max(0,dx/120);d.style.opacity=Math.max(0,-dx/120)};
  c.onpointerup=c.onpointercancel=()=>{if(!on)return;on=false;
    if(Math.abs(dx)>110)fly(dx>0?'k':'d');else{c.style.transition='transform .2s';c.style.transform='';k.style.opacity=d.style.opacity=0}dx=0};
}
function fly(dir){
  const c=document.querySelector('.card:not(.back)');if(!c)return;
  c.style.transition='transform .22s,opacity .22s';
  c.style.transform=`translateX(${dir==='k'?600:-600}px) rotate(${dir==='k'?25:-25}deg)`;c.style.opacity=0;
  setTimeout(()=>decide(dir),180);
}
function decide(d){
  const it=deck[idx];if(!it)return;
  it.dec=d;saved[it.key]=d;save();hist.push(it);idx++;draw();
}
$('#bd').onclick=()=>fly('d');$('#bk').onclick=()=>fly('k');
$('#bu').onclick=()=>{const it=hist.pop();if(!it)return;it.dec=null;delete saved[it.key];save();idx--;draw()};
document.addEventListener('keydown',e=>{if($('#deck').style.display!=='flex')return;
  if(e.key==='ArrowLeft')fly('d');if(e.key==='ArrowRight')fly('k')});
function exit(){$('#deck').style.display='none';$('#review').style.display='none';$('#home').style.display='block';home()}
$('#back').onclick=exit;

function review(){
  $('#deck').style.display='none';$('#home').style.display='none';$('#review').style.display='block';
  const ds=items.filter(i=>i.dec==='d');
  $('#rt').textContent=ds.length+' ảnh cần xóa';
  $('#grid').innerHTML='';
  ds.forEach(i=>{const d=document.createElement('div');
    d.innerHTML=`<img loading="lazy" src="${url(i)}" alt=""><em>${i.date.toLocaleDateString('vi-VN')}<br>${i.name}</em>`;
    d.onclick=()=>{i.dec=null;delete saved[i.key];save();review()};$('#grid').appendChild(d)});
}
$('#rb').onclick=exit;home();
$('#copy').onclick=async()=>{
  const t=items.filter(i=>i.dec==='d').map(i=>i.name).join('\n');
  try{await navigator.clipboard.writeText(t);$('#copy').textContent='Đã sao chép'}catch(e){const t2=document.createElement('textarea');t2.value=t;t2.style.cssText='width:100%;height:120px;margin-top:8px';$('#copy').after(t2);t2.select()}
  setTimeout(()=>$('#copy').textContent='Sao chép tên file',1800);
};
$('#clean').onclick=()=>{
  items.filter(i=>i.dec==='d').forEach(i=>{saved[i.key]='x'});save();
  items=items.filter(i=>i.dec!=='d');exit();
};
</script>
</body>
</html>
"""

components.html(HTML, height=900, scrolling=True)
