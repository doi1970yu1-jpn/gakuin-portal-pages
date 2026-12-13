// 学院ホームページ（試作）を Supabase の台帳につなぐ
//   お知らせ      … col='hp_news'      学院ポータルの「専任・事務」→「ホームページのお知らせ」で投稿・編集する
//   資料請求など  … col='hp_contacts'  このページのフォームから届き、ポータルの「資料請求・問い合わせ」で受け付ける
// 台帳は学院ポータルと同じ docs（supabase-setup.sql）。key は公開用の anon の鍵だけを入れる（secret の鍵は絶対に入れない）。
(()=>{
const SUPA={url:'https://oqpdpmpajlovnanevsvu.supabase.co',key:'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im9xcGRwbXBhamxvdm5hbmV2c3Z1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTcwODgxNTUsImV4cCI6MjExMjY2NDE1NX0.Tn-r374lZQaj-8mKZ-gpRJOCS75TxSSAwssRAp2tPjA'};
const sbH=x=>({apikey:SUPA.key,Authorization:'Bearer '+SUPA.key,'Content-Type':'application/json',...x});
async function sbFetch(path,opt){const r=await fetch(SUPA.url+'/rest/v1/'+path,opt);if(!r.ok)throw new Error(r.status+' '+await r.text());return r}
const sbList=async col=>(await (await sbFetch(`docs?select=data&col=eq.${col}`,{headers:sbH()})).json()).map(x=>x.data).filter(Boolean);
// data の中にも id を入れておく（学院ポータルが台帳を読み直すとき、id で1件を見分けるため）
const sbPut=(o,col)=>sbFetch('docs?on_conflict=col,id',{method:'POST',headers:sbH({Prefer:'resolution=merge-duplicates,return=minimal'}),body:JSON.stringify([{col,id:o.id,ord:o.ord||Date.now(),data:o,updated_at:new Date().toISOString()}])});
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const today=()=>{const n=new Date();return `${n.getFullYear()}-${String(n.getMonth()+1).padStart(2,'0')}-${String(n.getDate()).padStart(2,'0')}`};

// ===== お知らせ =====
// 台帳にまだ1件もないときは、今のホームページから写したお知らせ（news.json）を出す
const CAT={'入試情報':'s','その他':'o'};
async function news(){
  let a=[];try{a=await sbList('hp_news')}catch(e){console.error(e)}
  if(!a.length){try{a=await (await fetch('news.json')).json()}catch(e){return}}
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
// 学院ポータルの「メール通知」で選んだ専任・事務に、通知の記録を残す（試作のため、実際のメールは送らない）
async function notifyStaff(subject,kind){const ms=await sbList('mailSettings');const when=new Date().toLocaleString('ja-JP',{month:'numeric',day:'numeric',hour:'2-digit',minute:'2-digit'});
  for(const r of ms)if(r.email&&(r.kinds||[]).includes(kind))
    await sbPut({id:Date.now().toString(36)+Math.random().toString(36).slice(2,6),to:r.email,who:'専任教員・事務',subject,kind,when,at:new Date().toISOString()},'mailLog')}
function contact(){const f=document.querySelector('form[data-hp=contact]');if(!f)return;
  const kind=f.elements.kind,addr=f.querySelector('.addr'),visit=f.querySelector('.visit'),send=f.querySelector('button');
  const sync=()=>{addr.hidden=kind.value!=='資料請求';visit.hidden=kind.value!=='個別見学の申込';send.hidden=!visit.hidden;
    for(const el of addr.querySelectorAll('input'))el.required=!addr.hidden};
  kind.addEventListener('change',sync);sync();
  f.addEventListener('submit',async e=>{e.preventDefault();const out=f.querySelector('.out');
    const d=Object.fromEntries(new FormData(f));
    if(!d.name||(!d.mail&&!d.tel)){out.innerHTML='<b style="color:#c94c6e">お名前と、メールアドレスか電話番号のどちらかを入れてください。</b>';return}
    send.disabled=true;out.textContent='送っています…';
    try{const all=await sbList('hp_contacts');const id='Q'+(Math.max(100,...all.map(x=>+String(x.id).slice(1)||0))+1);
      await sbPut({id,ord:Date.now(),...d,date:today(),status:'受付',check:'未確認'},'hp_contacts');
      try{await notifyStaff(`ホームページから${d.kind}が届きました（${id}・${d.name}）`,'contact')}catch(e){console.error(e)}
      f.reset();sync();
      out.innerHTML=`<div class="card" style="background:#eefaf7;border-color:#9fdccf;margin-top:16px"><b>送りました。受付番号 ${esc(id)}</b><br>学院の担当（専任・事務）に届きました。${d.kind==='資料請求'?'資料は郵送でお送りします。':'担当からご連絡します。'}</div>`}
    catch(err){console.error(err);out.innerHTML='<b style="color:#c94c6e">送れませんでした。通信を確かめて、もう一度お試しください。お電話（086-223-0202）でも受け付けています。</b>'}
    send.disabled=false});
}
news();contact();
})();
