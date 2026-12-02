import sys, json
from playwright.sync_api import sync_playwright
url='file:///home/claude/mm/index.html'
bot=r"""
(shifts)=>{const M=window.__mm;const out=[];const P=e=>e&&e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));
 for(let s=0;s<shifts;s++){
  let guard=0;
  while(M.state==='play'&&guard++<6000){
    const G=M.G,R=M.R;const cap=G.batches.length;let tot=0;for(let i=1;i<=5;i++)tot+=M.G.rooms[i]?1:0;
    const room=Math.max(6,Math.round(M.totalSlotsN*0.9));
    for(const o of [...R.offers]){ if(G.batches.length+o.n<=room) M.accept(o.id); }
    for(const b of [...G.batches].sort((a,b)=>b.st-a.st)){ if(b.state==='ready'||b.state==='wait') M.tapBatch(b.id); }
    for(let i=1;i<=5;i++){const rm=G.rooms[i]; if(rm.fault&&G.credits>=600)P(document.querySelector(`[data-act="rep:${i}"]`));
      else if(rm.cond<=40&&G.credits>=600)P(document.querySelector(`[data-act="svc:${i}"]`));}
    for(let i=1;i<=5;i++){const rm=G.rooms[i];const e=G.staff.find(x=>x.role==='e'&&x.room<0);if(e&&(rm.fault||rm.cond<=55)&&!R.jobs[i]){P(document.querySelector(`#staff [data-s="${e.id}"]`));P(document.querySelector(`#room${i}`));}}
    if(R.evt)P(document.querySelector('[data-act="evt:0"]'));
    for(const q of G.staff.filter(x=>x.role==='q'))q.room=4;
    if(!G.staff.some(x=>x.role==='m')){const ts=G.staff.filter(x=>x.role==='t');[2,3,1,5,2,3,1,5,2,3].forEach((r,k)=>{const t=ts[k];if(!t)return;if(t.fat>90)t.room=-1;else if(t.room<0&&t.fat<30)t.room=r;});}
    M.update(0.1);
  }
  const R=M.R,G=M.G;
  out.push([G.shift-1,'L'+G.fl,R.stats.done+'d',R.stats.late+'l',R.stats.cancel+'c',R.stats.fail+'f','◈'+Math.round(G.credits),'★'+G.rep,'🧬'+G.sci,'earn'+R.stats.earned,'M'+(G.mast||0)+'/O'+(G.opt||0),'staff'+G.staff.length,'mods'+M.modulesUsed()+'/'+M.modulesTotal(),(G.audits.slice(-1)[0]||'')].join(' '));
  // between shifts
  document.querySelector('[data-ui="toshop"]')?.click();
  for(let k=0;k<12;k++){const G=M.G;let did=false;
    if(M.levelReady()){M.levelUp();did=true;continue}
    // keep reserve for next level cost
    const reserve=600+G.staff.reduce((a,s)=>a+(s.role==='m'?60:30),0);
    const res=M.RES.filter(r=>!G.res[r.id]&&r.f<=G.fl&&(!r.pre||G.res[r.pre])&&G.sci>=r.c).sort((a,b)=>a.c-b.c)[0];if(res){M.research(res.id);did=true}
    if(!G.bld.lab&&G.fl>=3){M.build('lab')}
    for(const b of M.BLD)if(!G.bld[b.id]&&b.f<=G.fl&&G.credits>b.c+reserve*2)M.build(b.id);
    if(M.modulesTotal()-M.modulesUsed()<2&&G.credits>reserve*3)M.buyPlot();
    // bottleneck: expand or buy
    const bn=M.R.bottleneck;
    const cands=M.UP.map(u=>{const l=G.up[u.id]||0;return l<u.c.length&&u.f[l]<=G.fl?{u,c:u.c[l],fix:u.st===bn}:null}).filter(Boolean).sort((a,b)=>(b.fix-a.fix)||(a.c-b.c));
    if(bn>0&&(G.size[bn]||0)<M.maxSize()){const e=G.size[bn]||0;const c=Math.round(900*Math.pow(e+1,1.6));if(G.credits>c+reserve){M.expand(bn);did=true}}
    if(cands[0]&&G.credits>cands[0].c+reserve){M.buy(cands[0].u.id);did=true}
    // hire
    const ci=G.cands.findIndex(c=>!c.hired&&G.staff.filter(s=>s.role===c.role).length<M.cap(c.role)&&G.credits>c.cost+reserve);if(ci>=0){M.hire(ci);did=true}
    const tr=G.staff.find(s=>s.skill<5&&G.credits>3000);if(tr){M.train(tr.id)}
    if(G.fl>=5&&G.credits>M.mastCost()+reserve*4){document.querySelector('[data-ui="tab:fac"]')?.click();document.querySelector('[data-ui="mast"]')?.click();did=true}
    if(G.fl>=5&&G.sci>M.optCost()+70){document.querySelector('[data-ui="tab:fac"]')?.click();document.querySelector('[data-ui="opt"]')?.click();did=true}
    if(!did)break}
  document.querySelector('[data-ui="next"]')?.click();
 }
 return out;}
"""
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=1)
    errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url); pg.wait_for_timeout(500)
    pg.click("[data-ui=\"new\"]"); pg.wait_for_timeout(300); pg.evaluate("window.__mm.endTut()")
    pg.evaluate("()=>{Object.defineProperty(window.__mm,'totalSlotsN',{get(){let t=0;return 10}})}")
    n=int(sys.argv[1]) if len(sys.argv)>1 else 20
    for chunk in range(0,n,10):
        res=pg.evaluate(bot, min(10,n-chunk))
        for r in res: print(r)
    for t in ['eq','build','res','team','fac']:
        pg.evaluate("document.querySelector('[data-ui=\"toshop\"]')?.click()")
        pg.evaluate(f"()=>{{window.__mm.setState&&0;document.querySelector('[data-ui=\"tab:{t}\"]')?.click()}}")
        pg.wait_for_timeout(150); pg.screenshot(path=f'/home/claude/tests/v3_{t}.png')
    print('ERRORS',errs[:5])
    b.close()
