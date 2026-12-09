const API="https://api.github.com/repos/ecooorg/reverse";
const CHAT_API=(window.AETHER_API_URL||"").replace(/\/$/,"");
const CHAT_URL=(window.AETHER_CHAT_URL||"").replace(/\/$/,"");
if(CHAT_URL&&location.origin!==new URL(CHAT_URL).origin)location.replace(CHAT_URL);
const $=id=>document.getElementById(id);
let channel=null,lastRefresh=0,authenticated=false;
const date=v=>v?new Date(v).toLocaleString("ru-RU",{dateStyle:"short",timeStyle:"short"}):"";
async function get(path){const r=await fetch(API+path,{headers:{Accept:"application/vnd.github+json"}});if(!r.ok)throw Error("GitHub API "+r.status);return r.json()}
async function api(path,options={}){
 const response=await fetch(CHAT_API+path,{...options,credentials:"same-origin",headers:{"Content-Type":"application/json",...(options.headers||{})}});
 const data=await response.json().catch(()=>({}));
 if(!response.ok)throw Object.assign(Error(data.error||"API "+response.status),{status:response.status});
 return data;
}
function cleanBody(raw){return(raw||"").replace(/^\s*## Aether(?: · результат команды)?\s*/i,"").trim()}
function render(comment){
 const login=(comment.user?.login||"").toLowerCase(),owner=login==="ecooorg";
 const box=document.createElement("article");box.className="message"+(owner?" owner":"");
 const meta=document.createElement("div");meta.className="meta";const who=document.createElement("b"),when=document.createElement("span");
 who.textContent=owner?"Вы":login==="github-actions[bot]"?"Aether":(comment.user?.login||"GitHub");when.textContent=date(comment.created_at);meta.append(who,when);
 const body=document.createElement("div");body.className="body";let raw=cleanBody(comment.body);
 const unfenced=raw.replace(/^\s*```(?:json)?\s*/i,"").replace(/\s*```\s*$/,"").trim();
 let parsed=null;try{parsed=JSON.parse(unfenced)}catch{}
 if(!owner&&parsed&&typeof parsed==="object"){
   const answer=typeof parsed.owner_response==="string"?parsed.owner_response:typeof parsed.response==="string"?parsed.response:null;
   if(answer){body.textContent=answer}
   else{body.textContent=parsed.status==="completed"?"Готово. Технический отчёт доступен в разделе «Активность».":"Aether обработал запрос. Подробный отчёт скрыт.";
     const details=document.createElement("details");details.className="technical";const summary=document.createElement("summary");summary.textContent="Показать технический отчёт";const pre=document.createElement("pre");pre.textContent=JSON.stringify(parsed,null,2);details.append(summary,pre);body.append(details)}
 }else if(!owner&&(unfenced.length>700||(/^\s*[\[{]/.test(unfenced)&&unfenced.includes('"capabilities"')))){
   body.textContent="Aether прислал большой технический отчёт.";
   const details=document.createElement("details");details.className="technical";const summary=document.createElement("summary");summary.textContent="Показать подробности";const pre=document.createElement("pre");pre.textContent=raw;details.append(summary,pre);body.append(details)
 }else body.textContent=raw||"";
 box.append(meta,body);return box
}
function coverageEnvelope(content){
 const marker="AETHER_COVERAGE@1\\n";
 if(typeof content!=="string"||!content.startsWith(marker))return null;
 try{
  const data=JSON.parse(content.slice(marker.length));
  const count=value=>Number.isFinite(Number(value))?Math.max(0,Math.floor(Number(value))):0;
  const categories=data.coverage_classification||{};
  return {
   measured:{nodes:count(categories.measured?.nodes),edges:count(categories.measured?.edges),observations:count(categories.measured?.observations)},
   derived:{nodes:count(categories.derived?.nodes),edges:count(categories.derived?.edges)},
   hypothesis:{nodes:count(categories.hypothesis?.nodes),edges:count(categories.hypothesis?.edges)},
   staleNodes:count(data.stale_nodes),staleEdges:count(data.stale_edges),
   contradictions:count(data.open_contradictions),
   traceUncertainty:{
    meanPsi:data.trace_uncertainty?.mean_psi===null||data.trace_uncertainty?.mean_psi===undefined?null:
     (Number.isFinite(Number(data.trace_uncertainty.mean_psi))?Math.max(0,Math.min(1,Number(data.trace_uncertainty.mean_psi))):null),
    undetermined:count(data.trace_uncertainty?.undetermined_claims),
    claims:count(data.trace_uncertainty?.claims)
   },
   evolutionCoverage:{
    eligible:count(data.evolution_coverage?.eligible_modules),
    direct:count(data.evolution_coverage?.directly_tested),
    transitive:count(data.evolution_coverage?.transitively_exercised),
    uncovered:count(data.evolution_coverage?.uncovered),
    weighted:Number.isFinite(Number(data.evolution_coverage?.weighted_coverage))?Math.max(0,Math.min(1,Number(data.evolution_coverage.weighted_coverage))):0,
    a3Ready:data.evolution_coverage?.a3_ready===true
   },
   blindModules:Array.isArray(data.blind_modules)?data.blind_modules.slice(0,5).map(item=>String(item.id||"unknown")):[]
  };
 }catch{return null}
}
function renderCoverageCard(data){
 const card=document.createElement("section");card.className="coverage-card";
 const title=document.createElement("h3");title.textContent="Покрытие и доверие";card.append(title);
 const grid=document.createElement("div");grid.className="coverage-grid";
 for(const [key,label] of [["measured","Измерено"],["derived","Выведено"],["hypothesis","Гипотезы"]]){
  const item=document.createElement("div");item.className="coverage-metric";
  const heading=document.createElement("b");heading.textContent=label;
  const value=document.createElement("strong");value.textContent=String(data[key].nodes)+" узлов · "+String(data[key].edges)+" связей";
  if(key==="measured"){const extra=document.createElement("small");extra.textContent=String(data.measured.observations)+" наблюдений";item.append(heading,value,extra)}
  else item.append(heading,value);
  grid.append(item);
 }
 card.append(grid);
 const state=document.createElement("p");state.className="coverage-state";
 state.textContent="Устарело: "+data.staleNodes+" узлов / "+data.staleEdges+" связей · открытых противоречий: "+data.contradictions;
 card.append(state);
 if(data.blindModules.length){
  const blind=document.createElement("p");blind.className="coverage-blind";blind.textContent="Слепые модули: "+data.blindModules.join(", ");card.append(blind);
 }
 const trust=document.createElement("p");trust.className="coverage-state";
 trust.textContent="TRACE PSI: "+(data.traceUncertainty.meanPsi===null?"недостаточно данных":data.traceUncertainty.meanPsi.toFixed(3))+
  " · неопределённых утверждений: "+data.traceUncertainty.undetermined+"/"+data.traceUncertainty.claims;
 card.append(trust);
 const evolution=document.createElement("p");evolution.className="coverage-state";
 evolution.textContent="Покрытие allowlist: "+Math.round(data.evolutionCoverage.weighted*100)+"% ("+
  data.evolutionCoverage.direct+" прямых · "+data.evolutionCoverage.transitive+" косвенных · "+
  data.evolutionCoverage.uncovered+" без покрытия). A3: "+
  (data.evolutionCoverage.a3Ready?"порог покрытия достигнут":"порог покрытия не достигнут")+
  "; это не разрешение на автономную эволюцию.";
 card.append(evolution);
 const note=document.createElement("small");note.textContent="Гипотезы отделены от измеренных и структурно выведенных данных; гипотезы не являются доказательствами. PSI и покрытие — диагностические показатели, не разрешения на действие.";
 card.append(note);return card;
}
function renderPrivateMessage(message){
 const owner=message.role==="user",box=document.createElement("article");box.className="message"+(owner?" owner":"");
 const meta=document.createElement("div");meta.className="meta";const who=document.createElement("b"),when=document.createElement("span");
 who.textContent=owner?"Вы":"Aether";when.textContent=date(message.created_at)+(owner&&message.status==="queued"?" · отправлено":"");meta.append(who,when);
 const body=document.createElement("div");body.className="body";
 const coverage=!owner?coverageEnvelope(message.content):null;
 if(coverage)body.append(renderCoverageCard(coverage));else body.textContent=message.content||"";
 if(owner&&["queued","failed"].includes(message.status)){const state=document.createElement("small");state.className="technical";state.textContent=message.status==="queued"?"Aether обрабатывает сообщение…":"Сообщение не обработано. Попробуй отправить ещё раз.";body.append(document.createElement("br"),state)}
 box.append(meta,body);return box
}
async function refreshPrivateChat(){
 const me=await api("/api/me");authenticated=!!me.authenticated;
 $("privacy").textContent="Защищённый чат: переписка доступна только владельцу. Не отправляй пароли и API-ключи.";
 const action=$("auth-action");action.hidden=false;
 const host=$("messages");host.replaceChildren();
 $("empty").hidden=true;$("open-channel").hidden=true;$("github-send-link").hidden=true;
 $("channel-detail").textContent="Защищённый чат";
 if(!authenticated){
  action.textContent="Войти через GitHub ↗";action.href=CHAT_API+"/auth/login";action.onclick=null;
  $("send").disabled=true;$("notice").textContent="Войди в аккаунт ecooorg владельца репозитория, чтобы начать защищённый диалог.";
  host.innerHTML='<div class="welcome"><div class="welcome-mark">A</div><b>Aether</b><p>Войди через GitHub, чтобы открыть личный чат.</p></div>';
 }else{
  action.textContent="Выйти";action.href="#logout";action.onclick=async e=>{e.preventDefault();await api("/api/logout",{method:"POST"});await refresh()};
  $("send").disabled=false;$("notice").textContent="Защищённое соединение установлено. Ответы обновляются автоматически.";
  const data=await api("/api/messages"),items=data.messages||[];
  if(!items.length)host.innerHTML='<div class="welcome"><div class="welcome-mark">A</div><b>Aether</b><p>Привет! Я на связи. Напиши, что будем делать.</p></div>';
  else items.forEach(item=>host.append(renderPrivateMessage(item)));
  host.scrollTop=host.scrollHeight;
 }
 $("connection").textContent=authenticated?"● Защищено":"● Требуется вход";
 lastRefresh=Date.now();
}
async function loadChannel(){
 const issues=await get("/issues?state=open&per_page=100&sort=updated&direction=desc");
 channel=issues.find(x=>!x.pull_request&&x.title.toLowerCase()==="aether direct channel")||null;
 const host=$("messages");host.replaceChildren();
 if(!channel){$("empty").hidden=false;$("open-channel").hidden=true;$("channel-detail").textContent="Канал ещё не создан";$("send").disabled=true;host.innerHTML='<div class="welcome"><div class="welcome-mark">A</div><b>Aether</b><p>Создай канал, чтобы начать разговор.</p></div>';return}
 $("empty").hidden=true;$("open-channel").hidden=false;$("open-channel").onclick=()=>window.open(channel.html_url,"_blank","noopener");$("channel-detail").textContent="Старый канал · #"+channel.number;$("send").disabled=false;
 const comments=await get("/issues/"+channel.number+"/comments?per_page=100");
 if(!comments.length)host.innerHTML='<div class="welcome"><div class="welcome-mark">A</div><b>Aether</b><p>Привет! Я на связи. Напиши, что будем делать.</p></div>';
 else comments.forEach(c=>host.append(render(c)));
 host.scrollTop=host.scrollHeight;
}
async function loadRuns(){
 const data=await get("/actions/runs?per_page=12"),host=$("runs");host.replaceChildren();
 (data.workflow_runs||[]).forEach(r=>{const row=document.createElement("div");row.className="run";const left=document.createElement("div"),name=document.createElement("b"),detail=document.createElement("small"),badge=document.createElement("span");name.textContent=r.name;detail.textContent=date(r.updated_at)+" · "+r.head_sha.slice(0,7);left.append(name,detail);badge.className="badge"+(r.conclusion==="failure"?" failure":"");badge.textContent=r.status==="completed"?(r.conclusion||"завершён"):"выполняется";row.append(left,badge);row.onclick=()=>window.open(r.html_url,"_blank","noopener");host.append(row)});
}
async function refresh(){
 try{if(CHAT_API)await refreshPrivateChat();else{await loadChannel();$("connection").textContent="● Подключено";$("notice").textContent="Старый режим GitHub Issues: сообщения публичны.";$("privacy").textContent="ВНИМАНИЕ: переписка в GitHub Issues публична. Не отправляй секреты." ;lastRefresh=Date.now()}}
 catch(e){$("connection").textContent="Нет связи";$("notice").textContent=e.status===401?"Сессия истекла. Войди через GitHub снова.":"Не удалось обновить чат. Проверь подключение и нажми ↻."}
}
async function sendMessage(e){
 e?.preventDefault();const input=$("message"),text=input.value.trim();if(!text)return;
 if(CHAT_API){
  if(!authenticated){$("notice").textContent="Сначала войди через GitHub.";return}
  $("send").disabled=true;$("draft-state").textContent="Отправка…";
  try{await api("/api/send",{method:"POST",body:JSON.stringify({message:text})});input.value="";input.style.height="44px";$("draft-state").textContent="Отправлено";$("notice").textContent="Сообщение доставлено Aether. Ответ появится здесь.";await refresh()}
  catch(err){$("notice").textContent=err.status===401?"Сессия истекла. Войди снова.":"Не удалось отправить сообщение: "+err.message;$("draft-state").textContent="Черновик сохранён"}
  finally{$("send").disabled=!authenticated;input.focus()}
  return;
 }
 if(!channel)return;
 const link=$("github-send-link");link.href=channel.html_url+"#issuecomment-new";link.hidden=false;
 try{await navigator.clipboard.writeText(text);$("notice").textContent="Сообщение скопировано. Нажми «Открыть форму отправки», вставь текст в GitHub и нажми Comment.";$("draft-state").textContent="Скопировано"}
 catch{$("notice").textContent="Скопируй текст из поля, затем открой форму GitHub и вставь его.";$("draft-state").textContent="Черновик сохранён"}
 input.focus();
}
$("composer").addEventListener("submit",sendMessage);
$("message").addEventListener("input",()=>{$("message").style.height="auto";$("message").style.height=Math.min($("message").scrollHeight,100)+"px"});
$("message").addEventListener("keydown",e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();$("composer").requestSubmit()}});
$("refresh").onclick=refresh;
$("open-channel").addEventListener("click",()=>channel&&window.open(channel.html_url,"_blank","noopener"));
$("back-chat").onclick=()=>{$("activity-view").hidden=true;$("chat-view").hidden=false};
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!$("activity-view").hidden){$("activity-view").hidden=true;$("chat-view").hidden=false}});
const activityLink=document.createElement("button");activityLink.className="text-button";activityLink.textContent="Активность";activityLink.onclick=async()=>{$("chat-view").hidden=true;$("activity-view").hidden=false;try{await loadRuns()}catch{$("runs").textContent="Не удалось загрузить запуски"}};document.querySelector(".top-actions").prepend(activityLink);
if("serviceWorker"in navigator)window.addEventListener("load",()=>navigator.serviceWorker.register("./sw.js").catch(()=>{}));
refresh();setInterval(()=>{if(Date.now()-lastRefresh>(CHAT_API?4000:85000))refresh()},CHAT_API?5000:90000);
