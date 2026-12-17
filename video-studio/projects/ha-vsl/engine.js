const S=[...document.querySelectorAll('.sc')].map(el=>({el,s:+el.dataset.s,e:+el.dataset.e,tr:el.dataset.tr,label:el.dataset.label,
  cam:el.querySelector('.cam'),vis:el.querySelector('.vis'),anims:[],cnt:[...el.querySelectorAll('.cnt')],typ:[...el.querySelectorAll('.typ')],
  shake:[...el.querySelectorAll('.slam2')].map(x=>+x.dataset.at)}));
const caps=[...document.querySelectorAll('.cap')].map(el=>({el,s:+el.dataset.s,e:+el.dataset.e,w:[...el.querySelectorAll('.w')].map(w=>({el:w,t:+w.dataset.t}))}));
const slash=document.getElementById('slash'),s1=slash.querySelector('.s1'),s2=slash.querySelector('.s2'),flash=document.getElementById('flash');
const chap=document.getElementById('chap'),prog=document.querySelector('#prog i');
const easeOut=p=>1-Math.pow(1-p,3), cl=x=>Math.max(0,Math.min(1,x));
const back=p=>{const c=1.7;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
window.ready=(async()=>{await document.fonts.ready;
  for(const sc of S){sc.anims=sc.el.getAnimations({subtree:true});sc.anims.forEach(a=>a.pause());}})();
function fmt(v,f){if(f==='comma')return Math.round(v).toLocaleString('en-US');if(f==='dec1')return v.toFixed(1);return String(Math.round(v));}
window.render=function(t){
  const TR=0.24;
  S.forEach((sc,i)=>{
    const on=t>=sc.s&&t<sc.e;
    sc.el.style.opacity=on?1:0;
    if(!on)return;
    const lt=t-sc.s;
    sc.anims.forEach(a=>{a.currentTime=lt*1000});
    // camera push + punch-in transition
    let sc0=1+0.05*cl(lt/(sc.e-sc.s));
    if(sc.tr==='punch'&&lt<0.35){sc0*=1+0.22*(1-easeOut(lt/0.35));}
    if(sc.tr==='slash'&&lt<0.3){sc0*=1+0.08*(1-easeOut(lt/0.3));}
    // shake on stamps
    let sx=0,sy=0;for(const at of sc.shake){const d=t-at-0.28;if(d>0&&d<0.45){const k=(1-d/0.45)*7;sx+=Math.sin(d*90)*k;sy+=Math.cos(d*70)*k;}}
    sc.cam.style.transform=`translate(${sx}px,${sy}px) scale(${sc0})`;
    sc.cnt.forEach(c=>{const at=+c.dataset.at,du=+(c.dataset.dur||1),fr=+(c.dataset.from||0),to=+c.dataset.to;
      const p=easeOut(cl((t-at)/du));c.textContent=fmt(fr+(to-fr)*p,c.dataset.fmt);});
    sc.typ.forEach(c=>{const at=+c.dataset.at,n=Math.floor(Math.max(0,t-at)*(+c.dataset.cps||12));c.textContent=c.dataset.text.slice(0,n);});
    chap.textContent=sc.label;
  });
  // slash wipe across cuts
  let so=-1;const W=960;
  S.forEach((sc,i)=>{if(i&&sc.tr==='slash'){const d=t-sc.s;if(Math.abs(d)<TR){so=i;const p=(d+TR)/(2*TR);
    const x=-1700+p*(W+1700+400); const dir=i%2?1:-1;
    s1.style.left=(dir>0?x:W-x-1500)+'px';s2.style.left=(dir>0?x+1500:W-x-1590)+'px';}}});
  slash.style.display=so<0?'none':'block';
  // punch flash
  let fo=0;S.forEach((sc,i)=>{if(i&&sc.tr==='punch'){const d=t-sc.s;if(d>=0&&d<0.18)fo=0.28*(1-d/0.18);}});
  S.forEach(sc=>{for(const at of sc.shake){const d=t-at-0.28;if(d>=0&&d<0.15)fo=Math.max(fo,0.22*(1-d/0.15));}});
  flash.style.opacity=fo;
  // captions
  caps.forEach(c=>{const on=t>=c.s&&t<c.e;c.el.style.opacity=on?1:0;if(!on)return;
    c.w.forEach(w=>{const p=cl((t-w.t)/0.22);w.el.style.opacity=p>0?1:0;
      w.el.style.transform=`translateY(${(1-p)*14}px) scale(${0.6+0.4*back(p)})`;});});
  prog.style.width=(100*t/window.END)+'%';
};
