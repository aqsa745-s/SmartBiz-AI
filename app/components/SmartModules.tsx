"use client";
import {useEffect,useState} from "react";
type Api=(path:string,opts?:RequestInit)=>Promise<any>;
export function SmartAssistant({api}:{api:Api}){
 const [q,setQ]=useState("");const [answer,setAnswer]=useState("");const [provider,setProvider]=useState("");const [busy,setBusy]=useState(false);const [error,setError]=useState("");
 async function ask(e:React.FormEvent){e.preventDefault();if(!q.trim())return;setBusy(true);setError("");try{const r=await api("/ai/chat",{method:"POST",body:JSON.stringify({message:q})});setAnswer(r.answer);setProvider(r.provider);}catch(x:any){setError(x.message||"Assistant is unavailable");}finally{setBusy(false);}}
 return <section className="panel module"><p className="eyebrow">SMARTBIZ INTELLIGENCE</p><h2>AI Business Assistant</h2><p className="muted">Ask questions about your saved sales, expenses and inventory. Gemini is used when GEMINI_API_KEY is configured.</p><form className="askrow" onSubmit={ask}><input value={q} onChange={e=>setQ(e.target.value)} placeholder="e.g. Which products need restocking?" aria-label="Ask SmartBiz AI"/><button className="primary" disabled={busy}>{busy?"Thinking…":"Ask AI"}</button></form>{error&&<p className="error">{error}</p>}{answer&&<div className="answer"><b>SmartBiz AI · {provider}</b><p>{answer}</p></div>}</section>;
}
export function ForecastPanel({api}:{api:Api}){
 const [data,setData]=useState<any>(null);const [error,setError]=useState("");
 useEffect(()=>{api("/analytics/forecast").then(setData).catch((e:any)=>setError(e.message));},[api]);
 const all=[...(data?.history||[]),...(data?.forecast||[])];const max=Math.max(1,...all.map((x:any)=>x.revenue));
 return <section className="panel module"><p className="eyebrow">PLANNING & ANALYTICS</p><h2>Sales forecast</h2><p className="muted">Historical monthly revenue and a simple three-month moving-average estimate.</p>{error&&<p className="error">{error}</p>}{!data&&!error&&<p className="muted">Loading forecast…</p>}{data&&<><div className="forecast-bars">{all.map((x:any,i:number)=><div className="forecast-col" key={x.month}><div className={"bar "+(i>=data.history.length?"projected":"")} style={{height:Math.max(5,x.revenue/max*150)+"px"}}/><b>Rs {Number(x.revenue).toLocaleString("en-PK")}</b><small>{x.month}</small></div>)}</div><p className="muted">{data.method}. {data.note}</p></>}</section>;
}
export function Business3D({stats}:{stats:any}){
 const cards=[["Revenue",stats.revenue||0],["Expenses",stats.expenses||0],["Orders",stats.orders||0],["Products",stats.products||0]];
 return <section className="panel module"><p className="eyebrow">VISUAL BUSINESS INTELLIGENCE</p><h2>3D Business View</h2><p className="muted">Interactive perspective view of your workspace metrics.</p><div className="scene"><div className="scene-grid">{cards.map(([name,value],i)=><div className={"cube cube-"+i} key={name}><span>{name}</span><b>{typeof value==="number"&&["Revenue","Expenses"].includes(String(name))?"Rs "+value.toLocaleString("en-PK"):value}</b></div>)}</div></div><p className="muted">The scene uses CSS 3D transforms and live dashboard totals. Rotate your view by moving your pointer over the scene.</p></section>;
}
export function AutomationPanel({api}:{api:Api}){
 const [data,setData]=useState<any>(null);const [error,setError]=useState("");
 useEffect(()=>{api("/automations/alerts").then(setData).catch((e:any)=>setError(e.message));},[api]);
 return <section className="panel module"><p className="eyebrow">WORKFLOW MONITOR</p><h2>Automations & alerts</h2><p className="muted">Automatic checks for stock thresholds and orders that need follow-up.</p>{error&&<p className="error">{error}</p>}{!data&&!error&&<p className="muted">Checking your workspace…</p>}{data&&<><div className="metric inline-metric"><span>Active alerts</span><b>{data.count}</b></div>{data.alerts.map((a:any,i:number)=><article className="alert-card" key={a.type+"-"+a.record_id}><span className={"alert-dot "+a.severity}/><div><b>{a.title}</b><p>{a.detail}</p></div><small>{a.type==="low_stock"?"Inventory rule":"Order follow-up"}</small></article>)}{!data.count&&<p className="success">All clear — no current alerts.</p>}<p className="muted">Rules: {data.rules.join(" · ")}</p></>}</section>;
}
