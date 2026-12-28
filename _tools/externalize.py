# Jednokratno: izdvaja aplikaciju u assets/js/app.js i dodaje SEO rutu
import re,json
s=open('index.html',encoding='utf8').read()
a=s.index('<script>\nconst{useState'); b=s.index('<script id="livejs">')
app=s[a+len('<script>'):b]; app=app[:app.rindex('</script>')]
def rep(old,new,cnt=1):
    global app
    assert app.count(old)==cnt,(old[:60],app.count(old)); app=app.replace(old,new)
# 1) router
rep('const subs=new Set();let CUR=location.hash.slice(1);\nconst go=to=>{CUR=to;try{location.hash=to}catch(e){}subs.forEach(f=>f());window.scrollTo(0,0)};\naddEventListener("hashchange",()=>{const n=location.hash.slice(1);if(n!==CUR){CUR=n;subs.forEach(f=>f());window.scrollTo(0,0)}});',
'/*SEOP*/const SEOP={};/*/SEOP*/\n'
'const SEOK=()=>{let k="";try{k=decodeURIComponent(location.pathname).replace(/^\\/+|\\/+$/g,"").replace(/\\.html$/,"")}catch(e){}return SEOP[k]?k:""};\n'
'const RT=()=>{const h=location.hash.slice(1);if(h)return h;const k=SEOK();return k?"seo-"+k:""};\n'
'const subs=new Set();let CUR=RT();\n'
'const go=to=>{CUR=to;try{if(!/^\\/(index\\.html)?$/.test(location.pathname))history.pushState(null,"","/"+(to?"#"+to:""));else location.hash=to}catch(e){}subs.forEach(f=>f());window.scrollTo(0,0)};\n'
'const onNav=()=>{const n=RT();if(n!==CUR){CUR=n;subs.forEach(f=>f());window.scrollTo(0,0)}};addEventListener("hashchange",onNav);addEventListener("popstate",onNav);')
# 2) real links + SEO helpers after A
rep('const A=({to,...p})=>html`<a href=${"#"+to} onClick=${e=>{e.preventDefault();go(to)}} ...${p}/>`;',
'const A=({to,...p})=>html`<a href=${"#"+to} onClick=${e=>{e.preventDefault();go(to)}} ...${p}/>`;\n'
'const SL=({k,...p})=>html`<a href=${"/"+k} ...${p}/>`;\n'
'const seoTxt=t=>{const a=t.split(/\\[\\[([^|\\]]+)\\|([^\\]]+)\\]\\]/),o=[];for(let i=0;i<a.length;i+=3){if(a[i])o.push(a[i]);if(i+2<a.length)o.push(html`<${SL} key=${i} k=${a[i+1]}><u>${a[i+2]}</u><//>`)}return o};\n'
'const seoList=k=>{const s=SEOP[k];if(!s||!s.f)return[];const f=s.f,re=f.re&&new RegExp(f.re,"i"),dre=f.dre&&new RegExp(f.dre,"i");return PROD.filter(p=>!hidP(p.slug)&&(!f.cats||f.cats.includes(p.cat))&&(!re||re.test(p.name))&&(!dre||dre.test(p.name+" "+(p.desc||""))))};\n'
'const plM=n=>n%10===1&&n%100!==11?"model":"modela";\n'
'const CAT2SEO={"kuhinje":"kuhinje-livno","trpezarije":"stolovi-livno","sjedece-garniture":"sjedece-garniture-livno","dnevne-sobe":"dnevne-sobe-livno","spavanje":"spavace-sobe-livno","predsoblja":"predsoblja-livno","ured":"uredski-namjestaj-livno","rattan":"vrtni-namjestaj-livno","namjestaj-po-mjeri":"namjestaj-po-mjeri-livno"};\n'
'const FOOTL=["kuhinje-livno","dnevne-sobe-livno","spavace-sobe-livno","sjedece-garniture-livno","namjestaj-po-mjeri-livno","namjestaj-livno"];')
# 3) alt texts
rep('function Art({k,c,bg,z,src}){if(src)return html`<img class="ph" src=${src} alt="Fotografija proizvoda" loading="lazy"/>`',
    'function Art({k,c,bg,z,src,alt}){if(src)return html`<img class="ph" src=${src} alt=${alt||"Fotografija proizvoda"} loading="lazy"/>`')
rep('<${Art} k=${p.kind} c=${COL[p.cols[0]]} src=${f0!=null&&f0>=0?p.ph[f0]:undefined}/>',
    '<${Art} k=${p.kind} c=${COL[p.cols[0]]} alt=${p.name} src=${f0!=null&&f0>=0?p.ph[f0]:undefined}/>')
# 4) footer categories -> real pages
rep('${CATS.slice(0,5).map(c=>html`<p key=${c[0]}><${A} to=${"asortiman-"+c[0]}>${c[1]}<//></p>`)}',
    '${FOOTL.map(x=>html`<p key=${x}><${SL} k=${x}>${SEOP[x]?SEOP[x].chip:x}<//></p>`)}')
# 5) catalog: link to category page
rep(':html`<div class="g g3">${list.map(p=>html`<${Card} key=${p.slug} p=${p}/>`)}</div>`}</div></section>`}',
    ':html`<div class="g g3">${list.map(p=>html`<${Card} key=${p.slug} p=${p}/>`)}</div>`}${c&&!sb&&SEOP[CAT2SEO[cat]]?html`<p class="sub" style=${{marginTop:32}}>Više o kategoriji: <${SL} k=${CAT2SEO[cat]}><u>${SEOP[CAT2SEO[cat]].h1}</u><//></p>`:null}</div></section>`}')
# 6) SEO page component + route + title
SEO='''function Seo({k}){useE();const s=SEOP[k];const list=seoList(k);const keys=Object.keys(SEOP);
return html`<div><section class="sec"><div class="w"><span class="ey">Lesnina Livno</span><h1 class="h2" style=${{fontSize:"clamp(30px,4vw,46px)",margin:"8px 0 20px"}}>${s.h1}</h1>${s.intro.map((t,i)=>html`<p key=${i} class="sub" style=${{maxWidth:860}}>${seoTxt(t)}</p>`)}<div class="chips" style=${{marginTop:24}}>${keys.map(x=>html`<${SL} key=${x} k=${x} class=${x===k?"on":""}>${SEOP[x].chip}<//>`)}</div>${s.hub?html`<div class="g g3">${keys.filter(x=>x!==k).map(x=>{const n=seoList(x).length;return html`<${SL} key=${x} k=${x} class="ft" style=${{display:"block"}}><b>${SEOP[x].h1}</b><p>${SEOP[x].tile}</p><p style=${{color:"var(--acc)"}}>${n?n+" "+plM(n)+" · ":""}Pogledaj ›</p><//>`})}</div>`:html`<h2 class="h2" style=${{fontSize:26,margin:"8px 0 20px"}}>${s.gridH||"Modeli u ponudi"} (${list.length})</h2><div class="g g3">${list.map(p=>html`<${Card} key=${p.slug} p=${p}/>`)}</div>`}</div></section><section class="sec alt"><div class="w"><h2 class="h2">${s.tipsH}</h2><div class="g g3">${s.tips.map((t,i)=>html`<div key=${i} class="ft"><b>${t[0]}</b><p>${t[1]}</p></div>`)}</div><p class="sub" style=${{marginTop:28}}>${seoTxt(s.outro)}</p></div></section><${ContactBlock}/></div>`}
function App(){'''
rep('function App(){',SEO,2) if app.count('function App(){')==2 else rep('function App(){',SEO)
rep('else if(h==="kontakt")v=html`<${Contact}/>`;else v=html`<${Home}/>`;',
    'else if(h==="kontakt")v=html`<${Contact}/>`;else if(h.startsWith("seo-")&&SEOP[h.slice(4)])v=html`<${Seo} k=${h.slice(4)}/>`;else v=html`<${Home}/>`;',app.count('else if(h==="kontakt")v=html`<${Contact}/>`;else v=html`<${Home}/>`;'))
rep(':"Lesnina Livno – Namještaj i opremanje doma"},[h]);',
    ':(h.startsWith("seo-")&&SEOP[h.slice(4)]?SEOP[h.slice(4)].title:"Lesnina Livno – Namještaj i opremanje doma")},[h]);',app.count(':"Lesnina Livno – Namještaj i opremanje doma"},[h]);'))
open('assets/js/app.js','w',encoding='utf8').write(app)
# index: zamijeni inline skriptu vanjskom, defer
s=s[:a]+'<script defer src="assets/js/app.js?v=0"></script>\n'+s[b:]
s=s.replace('<script src="assets/js/react.production.min.js"></script>','<script defer src="assets/js/react.production.min.js"></script>')
s=s.replace('<script src="assets/js/react-dom.production.min.js"></script>','<script defer src="assets/js/react-dom.production.min.js"></script>')
s=s.replace('<script src="assets/js/htm.umd.js"></script>','<script defer src="assets/js/htm.umd.js"></script>')
open('index.html','w',encoding='utf8').write(s)
print('app.js',len(app),'index',len(s), 'App defs', app.count('function App(){'))
