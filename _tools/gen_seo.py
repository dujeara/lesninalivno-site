# Generira SEO stranice kategorija, sitemap i SEO zaglavlja. Pokretanje: python3 _tools/gen_seo.py (iz mape projekta)
import json,re,hashlib,html,subprocess,time,os,sys
BASE="https://www.lesninalivno.com/"
P=json.load(open('_tools/seo_pages.json',encoding='utf8'))
TODAY=time.strftime('%Y-%m-%d')
# 1) podaci u app.js
app=open('assets/js/app.js',encoding='utf8').read()
app=re.sub(r'/\*SEOP\*/.*?/\*/SEOP\*/','/*SEOP*/const SEOP='+json.dumps(P,ensure_ascii=False,separators=(',',':')).replace('\\','\\\\')+';/*/SEOP*/',app,count=1,flags=re.S)
open('assets/js/app.js','w',encoding='utf8').write(app)
V=hashlib.md5(app.encode()).hexdigest()[:10]
idx=open('index.html',encoding='utf8').read()
idx=re.sub(r'assets/js/app\.js\?v=[0-9a-z]*','assets/js/app.js?v='+V,idx)
# animacije pokrenuti tek kad React zamijeni statični sadržaj
old="document.readyState==='loading'?addEventListener('DOMContentLoaded',start):start();"
new="const start1=()=>{const r=document.getElementById('root');if(!r||!r.querySelector(':scope>[data-ssr]'))return start();const w=new MutationObserver(()=>{if(!r.querySelector(':scope>[data-ssr]')){w.disconnect();start()}});w.observe(r,{childList:true})};document.readyState==='loading'?addEventListener('DOMContentLoaded',start1):start1();"
if old in idx: idx=idx.replace(old,new)
i1=idx.index('viewport-fit=cover">')+len('viewport-fit=cover">'); i2=idx.index('<meta name="claude:search"')
PRE,REST=idx[:i1],idx[i2:idx.index('</head>')+len('</head>')]
TAIL=idx[idx.index('<div id="root">'):]; TAIL=TAIL[TAIL.index('</div>')+6:] if TAIL.startswith('<div id="root"></div>') else TAIL[TAIL.index('<!--/ssr--></div></div>')+len('<!--/ssr--></div></div>'):]
STORE={"@type":"FurnitureStore","@id":BASE+"#trgovina","name":"Lesnina Livno","alternateName":"Lesnina","description":"Trgovina namještajem u Livnu: dnevne i spavaće sobe, kuhinje, sjedeće garniture, stolovi, stolice, predsoblja, uredski i vrtni namještaj te namještaj po mjeri.",
 "url":BASE,"image":BASE+"img/2bcd45f362.webp","telephone":"+387 34 200 257","faxNumber":"+387 34 200 277","email":"lesninalivno@gmail.com",
 "address":{"@type":"PostalAddress","streetAddress":"Veliki Guber 2","addressLocality":"Livno","postalCode":"80101","addressCountry":"BA"},
 "contactPoint":[{"@type":"ContactPoint","telephone":t,"contactType":"customer service","areaServed":"BA","availableLanguage":["hr","bs","sr"]} for t in ["+387 34 200 257","+387 63 371 045","+387 34 200 277"]],
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"16:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"08:00","closes":"15:00"}],
 "areaServed":{"@type":"City","name":"Livno"}}
SITE={"@type":"WebSite","@id":BASE+"#web","name":"Lesnina Livno – Namještaj i opremanje doma","alternateName":"Lesnina Livno","url":BASE,"inLanguage":"hr","publisher":{"@id":BASE+"#trgovina"}}
e=lambda x:html.escape(x,quote=True)
def head(title,desc,url,extra,preload=""):
    g={"@context":"https://schema.org","@graph":[SITE,STORE]+extra}
    return PRE+f'<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n<link rel="canonical" href="{url}">\n<meta name="robots" content="index, follow, max-image-preview:large">\n<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n<meta property="og:site_name" content="Lesnina Livno">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="hr_HR">\n<meta property="og:url" content="{url}">\n<meta property="og:image" content="{BASE}img/2bcd45f362.webp">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{e(title)}">\n<meta name="twitter:description" content="{e(desc)}">\n<meta name="theme-color" content="#0b0b0b">\n<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">\n<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">\n<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">\n<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">\n<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n{preload}<script type="application/ld+json">{json.dumps(g,ensure_ascii=False)}</script>\n'+REST
HOME_T="Lesnina Livno – Namještaj i opremanje doma"
HOME_D="Lesnina Livno – trgovina namještajem u Livnu (Veliki Guber 2). Dnevne i spavaće sobe, kuhinje, kutne garniture, stolovi, stolice, ormari i namještaj po mjeri za opremanje doma."
def page_head(k):
    s=P[k];url=BASE+k
    ex=[{"@type":"CollectionPage","@id":url+"#stranica","url":url,"name":s["h1"],"description":s["desc"],"inLanguage":"hr","isPartOf":{"@id":BASE+"#web"},"about":{"@id":BASE+"#trgovina"}},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Početna","item":BASE}]+([{"@type":"ListItem","position":2,"name":"Namještaj Livno","item":BASE+"namjestaj-livno"}] if k!="namjestaj-livno" else [])+[{"@type":"ListItem","position":3 if k!="namjestaj-livno" else 2,"name":s["chip"] if k!="namjestaj-livno" else "Namještaj Livno","item":url}]}]
    return head(s["title"],s["desc"],url,ex)
idx_new=head(HOME_T,HOME_D,BASE,[],'<link rel="preload" as="image" href="img/2bcd45f362.webp" fetchpriority="high">\n')+'<body><div id="root"></div>'+TAIL
open('index.html','w',encoding='utf8').write(idx_new)
def write_pages(snap):
    for k in P:
        body='<body><div id="root">'+(f'<div data-ssr style="display:contents"><!--ssr-->{snap[k]}<!--/ssr--></div>' if snap.get(k) else '')+'</div>'+TAIL
        open(k+'.html','w',encoding='utf8').write(page_head(k)+body)
write_pages({})
# 2) snimka sadržaja (prerender) za brzi prikaz i robote bez JavaScripta
if '--no-snap' not in sys.argv:
    from playwright.sync_api import sync_playwright
    srv=subprocess.Popen([sys.executable,'-m','http.server','8799'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    snap={};GIF="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
    try:
        with sync_playwright() as pw:
            b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':800})
            for k in P:
                pg.goto(f"http://127.0.0.1:8799/{k}.html"); pg.wait_for_selector('main h1',timeout=30000); pg.wait_for_timeout(600)
                h=pg.evaluate("document.getElementById('root').innerHTML")
                h=re.sub(r'src="(?:blob:|data:image/(?!gif))[^"]*"',f'src="{GIF}"',h)
                h=h.replace('href="#','href="/#')
                h=re.sub(r'\sclass="([^"]*)"',lambda m:' class="'+' '.join(c for c in m.group(1).split() if c not in('rv','in','scl'))+'"',h)
                h=re.sub(r'--d:\s*\d+ms;?','',h).replace(' style=""','').replace(' class=""','')
                snap[k]=h; print(k,len(h))
            b.close()
    finally: srv.terminate()
    write_pages(snap)
# 3) sitemap
urls=[(BASE,'1.0')]+[(BASE+k,'0.9' if k=='namjestaj-livno' else '0.8') for k in P]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{p}</priority>\n  </url>\n' for u,p in urls)+'</urlset>\n')
print('gotovo, v=',V)
