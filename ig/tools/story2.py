import subprocess, os, sys, json
from playwright.sync_api import sync_playwright
F = 'file:///home/claude/ig/node_modules/@fontsource'
DUR, FPS = 9.0, 30
SAB = [('Watermelon Ice', '🍉', '#ff3d5a', '#ff9aa8'), ('Sour Apple Ice', '🍏', '#5fd13a', '#c8ff9e'),
       ('Strawberry Raspberry Frost', '🍓', '#e63b6f', '#ffb3c9'), ('Blue Razz Ice', '🫐', '#2f7bff', '#a9c8ff'), ('Golden Berry', '🌟', '#f2b705', '#ffe38a')]
HTML = f'''<html><head><style>
@font-face{{font-family:BS;font-weight:900;src:url({F}/big-shoulders-display/files/big-shoulders-display-latin-900-normal.woff2)}}
@font-face{{font-family:WS;font-weight:700;src:url({F}/work-sans/files/work-sans-latin-700-normal.woff2)}}
*{{box-sizing:border-box}} body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#0b0d14;font-family:WS;color:#fff}}
#glow{{position:absolute;left:50%;top:50%;width:1500px;height:1500px;margin:-750px;border-radius:50%;filter:blur(120px);opacity:.75}}
.cl{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.55),rgba(255,255,255,0) 68%);filter:blur(18px)}}
.ice{{position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.035) 0 2px,transparent 2px 14px)}}
.w{{position:absolute;left:0;right:0;top:760px;text-align:center;font-family:BS;font-weight:900;text-transform:uppercase;line-height:.85;letter-spacing:.01em}}
#e{{position:absolute;left:0;right:0;top:470px;text-align:center;font-size:300px;line-height:1}}
#sab{{position:absolute;left:60px;right:60px;top:880px;text-align:center;font-family:BS;font-weight:900;text-transform:uppercase;font-size:150px;line-height:.85}}
#end{{position:absolute;left:0;right:0;top:620px;text-align:center;opacity:0}}
#end .h{{font-family:BS;font-weight:900;font-size:230px;line-height:.82;text-transform:uppercase}}
#end .s{{margin-top:40px;font-size:46px}}
#end .pill{{display:inline-block;margin-top:56px;background:#fff;color:#d7141a;border-radius:999px;padding:24px 50px;font-size:48px}}
.logo{{position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center;align-items:flex-end;gap:.05em;font-family:BS;font-weight:900;font-size:80px;line-height:.8;color:#fff}}
.logo svg{{height:1.25em;width:auto;transform:translateY(.1em)}}
</style></head><body>
<div id="glow"></div><div class="ice"></div><div id="cls"></div>
<div class="logo"><span>vap</span><svg viewBox="0 0 58 270"><path d="M19 92 L39 92 L35 76 L23 76 Z" fill="#888"/><rect x="4" y="92" width="50" height="170" rx="16" fill="#d7141a"/><rect x="16" y="200" width="26" height="34" rx="7" fill="#fff"/></svg><span>dm</span></div>
<div class="w" id="w1" style="font-size:250px">Más<br>frío.</div>
<div class="w" id="w2" style="font-size:250px">Más<br>sabor.</div>
<div class="w" id="w3" style="font-size:250px">Más<br>puffs.</div>
<div id="e"></div><div id="sab"></div>
<div id="end"><div class="h">¿Cuál te<br>pedís hoy?</div><div class="s">Ice King y BC Pro</div><div class="pill">Link en la bio</div></div>
<script>
const SAB={json.dumps(SAB, ensure_ascii=False)};
const C=x=>Math.min(1,Math.max(0,x)), E=x=>1-Math.pow(1-C(x),3);
const cls=document.getElementById('cls');
for(let i=0;i<14;i++){{const d=document.createElement('div');d.className='cl';cls.appendChild(d);}}
function word(id,a,b,t){{const el=document.getElementById(id); const p=C((t-a)/.25), q=C((t-b)/.25);
  el.style.opacity=p*(1-q); el.style.transform=`scale(${{1.35-.35*E((t-a)/.35)+.15*q}})`; el.style.filter=`blur(${{(1-p)*18+q*18}}px)`; }}
window.render=t=>{{
  // fase de sabores 3.0 - 6.6 (cada uno 0.72s)
  let col='#2f7bff', k=-1;
  if(t>=3.0&&t<6.6){{k=Math.floor((t-3.0)/0.72)%SAB.length; col=SAB[k][2];}}
  if(t>=6.6) col='#d7141a';
  if(t<3.0) col=['#2f7bff','#ff3d5a','#d7141a'][Math.min(2,Math.floor(t/1))];
  const g=document.getElementById('glow'); g.style.background=col; g.style.transform=`translate(${{Math.sin(t*.9)*120}}px,${{Math.cos(t*.7)*160}}px) scale(${{1+.08*Math.sin(t*2)}})`;
  [...cls.children].forEach((d,i)=>{{const s=220+(i*67)%260, sp=70+(i*29)%90; const y=1980-((t*sp+i*170)%2300); const x=(i*211)%1080-120+Math.sin(t*.8+i)*60;
    d.style.width=d.style.height=s+'px'; d.style.transform=`translate(${{x}}px,${{y}}px) scale(${{1+((1980-y)/2300)*.8}})`; d.style.opacity=.35*(1-(1980-y)/2300);}});
  word('w1',0.15,0.95,t); word('w2',1.05,1.9,t); word('w3',2.0,2.85,t);
  const e=document.getElementById('e'), s=document.getElementById('sab');
  if(k>=0){{const lt=(t-3.0)%0.72, p=E(lt/.18); e.textContent=SAB[k][1]; s.textContent=SAB[k][0]; s.style.color='#fff'; s.style.textShadow=`0 0 60px ${{SAB[k][3]}}`;
    e.style.opacity=s.style.opacity=1; e.style.transform=`scale(${{.6+.4*p}}) rotate(${{(1-p)*-20}}deg)`; s.style.transform=`translateY(${{(1-p)*80}}px)`;}}
  else{{e.style.opacity=s.style.opacity=0;}}
  const en=document.getElementById('end'); const ep=E((t-6.6)/.5); en.style.opacity=ep; en.style.transform=`scale(${{.85+.15*ep}})`;
  en.querySelector('.pill').style.transform=`scale(${{1+.06*Math.sin(t*8)}})`;
}};
</script></body></html>'''

def go(name, stills=None):
    path = f'/home/claude/ig/{name}.html'; open(path, 'w').write(HTML)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + path); pg.wait_for_timeout(500)
        if stills:
            for t in stills:
                pg.evaluate(f'render({t})'); pg.screenshot(path=f'/home/claude/ig/st-{name}-{t}.jpg', type='jpeg', quality=80)
            b.close(); return
        tmp = f'/home/claude/ig/out/{name}.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for f in range(int(DUR * FPS)):
            pg.evaluate(f'render({f / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); ff.wait(); b.close()
        if ff.returncode == 0: os.rename(tmp, f'/home/claude/ig/out/{name}.mp4')

if __name__ == '__main__':
    n = 'h2-sensaciones'
    if len(sys.argv) > 1 and sys.argv[1] == 'stills': go(n, [0.5, 1.4, 2.4, 7.6])
    else: go(n)
    print('ok')
