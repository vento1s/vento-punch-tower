(()=>{let seed=SEED;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};Math.random=rnd;
  const out=[];const chk=()=>{const v={feet:pl.feet,x:pl.x,tx:pl.tx,camY,lavaY,timeLeft,gt,timeScale,level:pl.level,combo,fever:+fever,kingT,hitstop};for(const k in v)if(typeof v[k]!=='number'||!Number.isFinite(v[k]))return k+'='+v[k];return null;};
  for(let run=0;run<RUNS;run++){
    diffIdx=(rnd()*DIFFS.length)|0;D=DIFFS[diffIdx];newGame();ov.hidden=true;mode='play';started=true;tStart=now();for(const kk in SKILL_AT)learned.got[kk]=1;newCard=null;
    let f=0,bad=null,lastLv=0,lastProg=0;
    while(f<60*200&&mode!=='dead'){
      f++;if(newCard)closeCard();
      if(rnd()<.002)timeLeft=Math.max(timeLeft,5);else timeLeft=Math.max(timeLeft,2);
      if(lavaY<pl.feet+30)lavaY=pl.feet+100;
      if(f%400==0){gems.purple=100;gems.red=200;gems.yellow=150;if(rnd()<.5)gems.black=60;fever=5;}
      if(f%700==0){glassN=3;shieldN=1;shoesOn=true;}
      const a=rnd();
      if(mode==='super'){if(rnd()<.5){const h=[...holds.values()][0];superRub((rnd()-.5)*20,rnd()<.5?0:1,40+rnd()*60);}}
      else if(a<.32){const sd=rnd()<.5?0:1,id=1000+f;press(id,sd);if(rnd()<.8)release(id);else{holds.get(id)&&(holds.get(id).t=.3);}}
      else if(a<.36){for(const id of [...holds.keys()])release(id);}
      else if(a<.39){const tg=tgt();if(tg)pl.tx=tg.dig&&tg.dig.item?tg.dig.item.x:(tg.gem&&!tg.gem.got?tg.gem.x:tg.wx);}
      else if(a<.395)pl.tx=WALL+rnd()*IN;
      else if(a<.396)magT=10;
      else if(a<.3965&&glassN>0)useGlass();
      else if(a<.397&&kingT<=0){kingLevel=KL_NEED.length;kingShowLv=1+((rnd()*6)|0);startKingTime(kingShowLv,1+rnd(),false);}
      else if(a<.3975&&mode==='play'){superReady=true;press(5000+f,0);press(5001+f,1);}
      const dt=rnd()<.05?.05:1/60;
      try{update(dt);if(f%3==0)render();if(f%10==0)stallWatch(dt);}catch(e){out.push('ERR F'+f+' '+String(e.stack).split('\n').slice(0,4).join(' / '));break;}
      const c=chk();if(c){out.push('NAN '+c+' f'+f+' mode '+mode+' L'+pl.level+' | '+frzState());break;}
      if(pl.level!==lastLv){lastLv=pl.level;lastProg=f;}
      if(f-lastProg>60*25){out.push('NOPROG 25s mode '+mode+' | '+frzState());break;}
    }
    holds.clear();
    out.push('run'+run+' d'+diffIdx+' lvl '+pl.level+' mode '+mode);
  }
  return out.join('\n');})()
