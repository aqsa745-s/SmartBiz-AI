"use client";
import { useState } from "react";
export function BusinessSimulator({revenue,expenses}:{revenue:number;expenses:number}){
 const [price,setPrice]=useState(0);const [volume,setVolume]=useState(0);const [cost,setCost]=useState(0);
 const baseRevenue=revenue;const simulatedRevenue=baseRevenue*(1+price/100)*(1+volume/100);
 const simulatedExpenses=expenses*(1+cost/100);const baseProfit=baseRevenue-expenses;const nextProfit=simulatedRevenue-simulatedExpenses;
 const money=(v:number)=>"Rs "+v.toLocaleString("en-PK",{maximumFractionDigits:0});
 return <section className="panel module"><p className="eyebrow">BUSINESS DIGITAL TWIN · WHAT-IF</p><h2>Scenario simulator</h2><p className="muted">Adjust assumptions to estimate the effect on recorded revenue and expenses. This does not change actual business records.</p>
 <label className="field">Price change: {price}%<input type="range" min="-30" max="30" value={price} onChange={e=>setPrice(Number(e.target.value))}/></label>
 <label className="field">Sales volume change: {volume}%<input type="range" min="-50" max="100" value={volume} onChange={e=>setVolume(Number(e.target.value))}/></label>
 <label className="field">Operating expense change: {cost}%<input type="range" min="-30" max="50" value={cost} onChange={e=>setCost(Number(e.target.value))}/></label>
 <div className="metrics three" style={{marginTop:20}}><article className="metric"><span>Baseline net result</span><b>{money(baseProfit)}</b></article><article className="metric"><span>Simulated revenue</span><b>{money(simulatedRevenue)}</b></article><article className="metric"><span>Simulated net result</span><b>{money(nextProfit)}</b></article></div>
 <p className="muted">Estimated change in net result: {money(nextProfit-baseProfit)}. Assumption: revenue responds multiplicatively to price and volume changes; expenses respond to the expense percentage. This is a simplified scenario, not a forecast or guarantee.</p>
 <button className="danger" onClick={()=>{setPrice(0);setVolume(0);setCost(0);}}>Reset scenario</button></section>;
}
