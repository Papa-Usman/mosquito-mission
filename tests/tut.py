from playwright.sync_api import sync_playwright
url='file:///home/claude/mm/index.html'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':844,'height':390},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(url);pg.wait_for_timeout(300);pg.screenshot(path='/home/claude/tests/t_menu.png')
    pg.click('[data-ui="new"]');pg.wait_for_timeout(500)
    shots={0:'t0',1:'t1',2:'t2',3:'t3',4:'t4',6:'t6',8:'t8',14:'t14',15:'t15'}
    seen=set()
    for i in range(400):
        st=pg.evaluate("window.__mm.R.tut")
        if st in shots and st not in seen:
            pg.wait_for_timeout(450);pg.screenshot(path=f'/home/claude/tests/{shots[st]}.png');seen.add(st)
        if st<0: break
        # perform actions
        if pg.locator('#coach .nx').count():
            pg.click('#coach .nx');pg.wait_for_timeout(150);continue
        acted=pg.evaluate("""()=>{const M=window.__mm;const R=M.R,G=M.G;
          if(R.offers.length){document.querySelector('[data-act^="acc:"]').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'acc'}
          const b=G.batches.find(b=>b.state==='ready'||b.state==='wait');if(b){document.querySelector(`[data-b="${b.id}"]`).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'tap'}
          if(R.tut===14){document.querySelector('#staff [data-s="t1"]').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));document.querySelector('#room2').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'staff'}
          return ''}""")
        pg.wait_for_timeout(250)
    print('tut ended at',pg.evaluate("window.__mm.R.tut"), 'orders',pg.evaluate("window.__mm.G.tot.orders"))
    pg.wait_for_timeout(5000)
    pg.evaluate("""()=>{const M=window.__mm;for(let k=0;k<900;k++){for(const o of [...M.R.offers])if(M.G.batches.length<7)M.accept(o.id);for(const b of [...M.G.batches].sort((a,b)=>b.st-a.st))if(b.state!=='work'&&Math.random()<.4)M.tapBatch(b.id);M.update(0.1)}}""")
    pg.wait_for_timeout(600);pg.screenshot(path='/home/claude/tests/t_play.png')
    pg.evaluate("()=>{window.__mm.R.evt=null;window.__mm.endShift()}");pg.wait_for_timeout(300)
    pg.click('[data-ui="toshop"]');pg.wait_for_timeout(300);pg.screenshot(path='/home/claude/tests/t_team.png')
    print('ERR',errs)
    b.close()
