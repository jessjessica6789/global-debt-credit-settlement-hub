(function(){
var D={brand:"Debt Settlement Hub",primary:"",secondary:"",whatsapp:"919827060887",promo:"VIP2026RELIEF",ad:""},P={};
try{if(/[?&]admin=1/.test(location.search))P=JSON.parse(localStorage.getItem("studio")||"{}")}catch(e){}
var C=Object.assign(D,window.SITE_CONFIG||{},P),$=function(i){return document.getElementById(i)};
var fmt=function(n){return "\u20b9"+Math.round(n).toLocaleString("en-IN")};
try{document.documentElement.dataset.theme=localStorage.getItem("theme")||""}catch(e){}
$("brand").textContent=C.brand;
$("today").textContent="Today: "+new Date().toLocaleDateString("en-IN",{day:"numeric",month:"long",year:"numeric"});
if(C.ad)$("ad").innerHTML=C.ad;
function wa(t){return "https://wa.me/"+String(C.whatsapp).replace(/\D/g,"")+"?text="+encodeURIComponent(t)}
function safe(u){return /^https?:\/\//i.test(u)?u:""}
var city=document.body.dataset.city||"your city";
$("rent").href=wa("I want to ask about the partner spot for "+city);
$("theme").onclick=function(){var t=document.documentElement.dataset.theme=="dark"?"light":"dark";document.documentElement.dataset.theme=t;try{localStorage.setItem("theme",t)}catch(e){}};
var c=$("calc");
if(c){var d=$("d"),a=$("a"),t=$("t"),pct=+c.dataset.pct,S="";
 var run=function(){var P0=+d.value,r=a.value/1200,n=+t.value,pay=P0*pct/100,save=P0-pay,
  emi=r?pay*r/(1-Math.pow(1+r,-n)):pay/n;
  $("dv").textContent=fmt(P0);$("av").textContent=a.value+"%";$("tv").textContent=n+" months";
  $("pay").textContent=fmt(pay);$("save").textContent=fmt(save);$("emi").textContent=fmt(emi);
  $("score").textContent=(n+12)+"\u2013"+(n+24)+" months";
  S="Debt estimate for "+city+": debt "+fmt(P0)+", settlement "+fmt(pay)+", possible waiver "+fmt(save)+" (estimate, not an offer). Code "+C.promo;
  $("share").href=wa(S)};
 [d,a,t].forEach(function(e){e.oninput=run});run();
 var el=$("elig");el.href=safe(C.primary)||wa("Please check my debt relief eligibility. City: "+city);
 var rp=$("repair");if(safe(C.secondary)){rp.href=C.secondary;rp.hidden=false}
 $("copy").onclick=function(){var b=this;navigator.clipboard.writeText(S+" "+location.href.split("?")[0]).then(function(){b.textContent="Copied"},function(){prompt("Copy:",S)})};
 $("unlock").onclick=function(){$("pm").textContent=$("code").value.trim().toUpperCase()==String(C.promo).toUpperCase()?"Unlocked: Free Legal Notice Shield and zero consultation fee. Confirm terms with the partner.":"That code is not valid."};
}
function studio(){var g=$("dlg");if(!g){g=document.createElement("dialog");g.id="dlg";document.body.appendChild(g);
 var h="<h2>Owner Studio</h2><p>Preview stays in this browser. To publish, put the downloaded config.js next to build.py and redeploy.</p><p>Site URL (locked): "+document.body.dataset.base+"</p>";
 [["brand","Brand name"],["primary","Debt settlement affiliate link"],["secondary","Credit repair link"],["whatsapp","WhatsApp number"],["promo","Promo code"],["ad","AdSense / banner HTML"]].forEach(function(f){h+="<label>"+f[1]+(f[0]=="ad"?"<textarea id='s_ad'></textarea>":"<input id='s_"+f[0]+"'>")+"</label>"});
 g.innerHTML=h+"<button class='btn' id='pv'>Preview</button><button class='btn' id='dl'>Download config.js</button><button class='btn' id='cl'>Close</button>";
 var keys=["brand","primary","secondary","whatsapp","promo","ad"],get=function(){var o={};keys.forEach(function(k){o[k]=$("s_"+k).value});return o};
 keys.forEach(function(k){$("s_"+k).value=C[k]});
 $("pv").onclick=function(){try{localStorage.setItem("studio",JSON.stringify(get()))}catch(e){}location.search="?admin=1"};
 $("dl").onclick=function(){var l=document.createElement("a");l.href=URL.createObjectURL(new Blob(["window.SITE_CONFIG="+JSON.stringify(get(),null,1)+";\n"],{type:"text/javascript"}));l.download="config.js";l.click()};
 $("cl").onclick=function(){g.close()}}g.showModal()}
$("gear").onclick=studio;if(/[?&]admin=1/.test(location.search))studio();
})();