src=open('/home/claude/na/t37b.py').read();a=src.index("    print('photos'");exec(src[:a]+"""
    V=json.load(open('/home/claude/ccv/r37.json'))['c'];await J("(v=>{TC={k:VK(),v};stepUi()})",V);print(await J("[$('vgo').textContent,TR.res.r.filter(r=>r.k!=null).length,vaTodo().length]"));await q.screenshot(path='/home/claude/ui/v39c.png')
    await q.click('#vgo');await q.wait_for_function("RV&&RV.val&&RV.st==='prop'&&!vid.seeking",timeout=20000);await q.wait_for_timeout(900);await q.screenshot(path='/home/claude/ui/v39e.png');t0=await J('RV.cur.t');mx=0
    for i in range(30):
        await q.wait_for_timeout(200);mx=max(mx,await J('vid.currentTime'))
    print('extrait jusqu’à +',round(mx-t0,1),await q.inner_text('#rvs'));await c.close()
asyncio.run(main())
""")
