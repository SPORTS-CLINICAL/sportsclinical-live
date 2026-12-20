import sys, json, glob, os
from playwright.sync_api import sync_playwright
root=sys.argv[1]; port=sys.argv[2]
pages=sorted(os.path.basename(p) for p in glob.glob(root+'/*.html'))
JS='''() => {
 function bg(el){ while(el){ const c=getComputedStyle(el).backgroundColor; const bi=getComputedStyle(el).backgroundImage;
   if(c && c!=='rgba(0, 0, 0, 0)' && c!=='transparent') return c+(bi!=='none'?' +img':''); if(bi && bi!=='none') return 'img:'+bi.slice(0,60); el=el.parentElement;} return 'none'; }
 function anc(el){ const a=[]; let e=el.parentElement; while(e && a.length<4){ if(e.className && typeof e.className==='string') a.push(e.tagName.toLowerCase()+'.'+e.className.split(' ').join('.')); else a.push(e.tagName.toLowerCase()); e=e.parentElement;} return a.join(' < '); }
 const eyes=[...document.querySelectorAll('.eyebrow')].map(e=>({t:e.textContent.trim().slice(0,30), color:getComputedStyle(e).color, bg:bg(e), anc:anc(e)}));
 const hs=[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>h.tagName+':'+h.textContent.trim().slice(0,40));
 const imgs=[...document.querySelectorAll('img')].map(i=>({src:i.getAttribute('src'), w:i.naturalWidth, dw:i.getBoundingClientRect().width, top:Math.round(i.getBoundingClientRect().top+scrollY), loading:i.getAttribute('loading'), alt:i.getAttribute('alt'), hasW:i.hasAttribute('width')}));
 const bgs=[...document.querySelectorAll('*')].filter(e=>getComputedStyle(e).backgroundImage.includes('url(')).map(e=>({cls:e.className, top:Math.round(e.getBoundingClientRect().top+scrollY), bi:getComputedStyle(e).backgroundImage.slice(0,120)}));
 const mq=[...document.querySelectorAll('.mq-name')].map(e=>getComputedStyle(e).fontSize);
 return {eyes, hs, imgs, bgs, mq};
}'''
out={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for vp in [('mobile',412,915)]:
        ctx=b.new_context(viewport={'width':vp[1],'height':vp[2]})
        pg=ctx.new_page()
        for f in pages:
            pg.goto(f'http://127.0.0.1:{port}/{f}', wait_until='load')
            out[f]=pg.evaluate(JS)
    b.close()
json.dump(out,open(sys.argv[3],'w'),indent=1)
