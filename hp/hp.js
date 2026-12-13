// 学院ホームページ（試作）を Supabase の台帳につなぐ
//   お知らせ      … col='hp_news'      学院ポータルの「専任・事務」→「ホームページのお知らせ」で投稿・編集する
//   資料請求など  … col='hp_contacts'  このページのフォームから届き、ポータルの「資料請求・問い合わせ」で受け付ける
// 台帳は学院ポータルと同じ docs（supabase-setup.sql）。key は公開用の anon の鍵だけを入れる（secret の鍵は絶対に入れない）。
// このページからは台帳を直接読み書きしない。Supabase の「受け付け係の関数」（hp_news_list・contact_submit）だけを呼ぶ。
(()=>{
const SUPA={url:'https://oqpdpmpajlovnanevsvu.supabase.co',key:'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im9xcGRwbXBhamxvdm5hbmV2c3Z1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTcwODgxNTUsImV4cCI6MjExMjY2NDE1NX0.Tn-r374lZQaj-8mKZ-gpRJOCS75TxSSAwssRAp2tPjA'};
const sbH=x=>({apikey:SUPA.key,Authorization:'Bearer '+SUPA.key,'Content-Type':'application/json',...x});
// 関数を呼ぶ。関数が出した「〇〇を入れてください」は、そのまま画面に出す
async function rpc(fn,args){const r=await fetch(SUPA.url+'/rest/v1/rpc/'+fn,{method:'POST',headers:sbH(),body:JSON.stringify(args||{})});const t=await r.text();
  if(!r.ok){let j={};try{j=JSON.parse(t)}catch(e){}const er=new Error(j.code==='P0001'&&j.message?j.message:r.status+' '+t);er.mine=j.code==='P0001';throw er}return t?JSON.parse(t):null}
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// ===== お知らせ =====
// 台帳にまだ1件もないときは、今のホームページから写したお知らせ（news.json）を出す
const CAT={'入試情報':'s','その他':'o'};
async function news(){
  // 載せているお知らせだけが届く（下ろしたものは届かない）。n は台帳の件数
  let a=[],n=0;try{const r=await rpc('hp_news_list');a=r.items||[];n=r.n||0}catch(e){console.error(e)}
  if(!n){try{a=await (await fetch('news.json')).json()}catch(e){return}}
  a=a.filter(n=>!n.hidden).sort((x,y)=>String(y.date).localeCompare(String(x.date))||(y.ord||0)-(x.ord||0));
  for(const ul of document.querySelectorAll('ul.news')){
    const full=ul.dataset.full!=null,list=full?a:a.slice(0,5);
    ul.innerHTML=list.map(n=>{const d=esc(String(n.date).replace(/-/g,'.')),c=`<span class="cat ${CAT[n.cat]||''}">${esc(n.cat)}</span>`;
      if(full&&n.body)return `<li id="${esc(n.id)}"><time>${d}</time>${c}<details><summary>${esc(n.title)}</summary><p style="white-space:pre-wrap">${esc(n.body)}</p>${n.url?`<p><a href="${esc(n.url)}" target="_blank" rel="noopener">くわしくはこちら ›</a></p>`:''}</details></li>`;
      const href=n.body?`news.html#${esc(n.id)}`:n.url||'news.html';
      return `<li><time>${d}</time>${c}<a href="${esc(href)}"${/^https?:/.test(href)?' target="_blank" rel="noopener"':''}>${esc(n.title)}</a></li>`}).join('')||'<li>お知らせはありません</li>';
  }
  if(location.hash){const t=document.getElementById(location.hash.slice(1));if(t){const d=t.querySelector('details');if(d)d.open=true;t.scrollIntoView()}}
}

// ===== 資料請求・お問い合わせ =====
function contact(){const f=document.querySelector('form[data-hp=contact]');if(!f)return;
  const kind=f.elements.kind,addr=f.querySelector('.addr'),visit=f.querySelector('.visit'),send=f.querySelector('button');
  const sync=()=>{addr.hidden=kind.value!=='資料請求';visit.hidden=kind.value!=='個別見学の申込';send.hidden=!visit.hidden;
    for(const el of addr.querySelectorAll('input'))el.required=!addr.hidden};
  kind.addEventListener('change',sync);sync();
  f.addEventListener('submit',async e=>{e.preventDefault();const out=f.querySelector('.out');
    const d=Object.fromEntries(new FormData(f));
    if(!d.name||(!d.mail&&!d.tel)){out.innerHTML='<b style="color:#c94c6e">お名前と、メールアドレスか電話番号のどちらかを入れてください。</b>';return}
    send.disabled=true;out.textContent='送っています…';
    // 受付番号と、専任・事務への知らせ（ポータルの「メール通知」で選んだ人への記録）は、関数 contact_submit が決める
    try{const id=await rpc('contact_submit',{d});
      f.reset();sync();
      out.innerHTML=`<div class="card" style="background:#eefaf7;border-color:#9fdccf;margin-top:16px"><b>送りました。受付番号 ${esc(id)}</b><br>学院の担当（専任・事務）に届きました。${d.kind==='資料請求'?'資料は郵送でお送りします。':'担当からご連絡します。'}</div>`}
    catch(err){console.error(err);out.innerHTML=err.mine?`<b style="color:#c94c6e">${esc(err.message)}</b>`:'<b style="color:#c94c6e">送れませんでした。通信を確かめて、もう一度お試しください。お電話（086-223-0202）でも受け付けています。</b>'}
    send.disabled=false});
}
news();contact();
})();
