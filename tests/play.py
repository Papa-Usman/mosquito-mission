import sys, json
from playwright.sync_api import sync_playwright
url='file://' + __import__('os').path.abspath('index.html') + ''
bot=r"""
(shifts)=>{const M=window.__mm;const out=[];
 for(let s=0;s<shifts;s++){
  let guard=0;
  while(M.state==='play'&&guard++<4000){
    const G=M.G,R=M.R;
    // accept offers if load small
    for(const o of [...R.offers]){ if(G.batches.length+o.n<=8) M.accept(o.id); }
    // move batches: ready ones from later stages first
    const bs=[...G.batches].sort((a,b)=>b.st-a.st);
    for(const b of bs){ if(b.state==='ready'||b.state==='wait') M.tapBatch(b.id); }
    // service
    for(let i=1;i<=5;i++){const rm=G.rooms[i]; if(rm.fault&&G.credits>=400){document.querySelector(`[data-act="rep:${i}"]`)?.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}
      else if(rm.cond<=40&&G.credits>=400){document.querySelector(`[data-act="svc:${i}"]`)?.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}}
    for(let i=1;i<=5;i++){const rm=G.rooms[i];const e=G.staff.find(x=>x.role==='e'&&x.room<0);if(e&&(rm.fault||rm.cond<=55)&&!R.jobs[i]){document.querySelector(`#staff [data-s="${e.id}"]`).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));document.querySelector(`#room${i}`).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));}}
    if(R.evt){document.querySelector('[data-act="evt:0"]')?.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}
    // assign techs to larval & adult
    const ts=G.staff.filter(x=>x.role==='t');[2,3,1,4].forEach((r,k)=>{if(ts[k]&&ts[k].room<0&&ts[k].fat<30)ts[k].room=r; if(ts[k]&&ts[k].fat>90)ts[k].room=-1;});
    M.update(0.1);
  }
  const R=M.R,G=M.G;
  out.push({shift:G.shift-1,stats:{done:R.stats.done,late:R.stats.late,cancel:R.stats.cancel,fail:R.stats.fail,earned:R.stats.earned,faults:R.stats.faults||0},credits:G.credits,rep:G.rep,bneck:R.bottleneck,blocked:R.stats.blocked.map(Math.round),active:G.orders.length});
  // buy: bottleneck fix first, then cheapest
  const UPs=['rack','cage','bench','hslot','hatch','pack','tech','gen','temp','alarm','conv','autoqc'];
  let bought=true;let n=0;while(bought&&n++<3){bought=false;const btns=[...document.querySelectorAll('#shopC [data-ui^="buy:"]')];
    document.querySelector('[data-ui="toshop"]')?.click();
    const fix=document.querySelector('.up.fix button:not([disabled])');const any=fix||document.querySelector('#shopC .up button:not([disabled])');
    if(any&&M.G.credits>1200){any.click();bought=true}}
  document.querySelector('[data-ui="tab:team"]')?.click();
  if(M.G.credits>1500){const t=document.querySelector('#shopC [data-ui^="train:"]:not([disabled])')||document.querySelector('#shopC [data-ui^="hire:"]:not([disabled])');t&&t.click();}
  document.querySelector('[data-ui="next"]')?.click();
 }
 return out;}
"""
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=2)
    errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(url); pg.wait_for_timeout(600)
    pg.screenshot(path='tests/menu.png')
    pg.click("[data-ui=\"new\"]"); pg.wait_for_timeout(300); pg.evaluate("window.__mm.endTut()")
    # real-time play a bit for visuals
    for i in range(3):
        pg.evaluate("()=>{const M=window.__mm;for(const o of [...M.R.offers])M.accept(o.id);for(const b of M.G.batches)if(b.state!=='work')M.tapBatch(b.id);}")
        pg.wait_for_timeout(2500)
    pg.evaluate("()=>{const M=window.__mm;for(let k=0;k<300;k++){for(const o of [...M.R.offers])M.accept(o.id);for(const b of [...M.G.batches].sort((a,b)=>b.st-a.st))if(b.state==='ready'&&Math.random()<.5)M.tapBatch(b.id);if(M.G.batches.some(b=>b.st==0))M.tapBatch(M.G.batches.find(b=>b.st==0).id);M.update(0.1)}}")
    pg.wait_for_timeout(400)
    pg.screenshot(path='tests/play1.png')
    res=pg.evaluate(bot, int(sys.argv[1]) if len(sys.argv)>1 else 6)
    for r in res: print(json.dumps(r))
    pg.wait_for_timeout(300)
    pg.screenshot(path='tests/after.png')
    print('ERRORS',errs)
    b.close()
