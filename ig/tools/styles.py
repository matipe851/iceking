"""Estilos extra de reels para @vap.dm: 'top3' (cuenta regresiva) y 'faq' (preguntas y respuestas)."""
import subprocess, os, sys, json
from playwright.sync_api import sync_playwright
F = 'file:///home/claude/ig/node_modules/@fontsource'
FPS = 30
HEAD = f'''<html><head><style>
@font-face{{font-family:BS;font-weight:900;src:url({F}/big-shoulders-display/files/big-shoulders-display-latin-900-normal.woff2)}}
@font-face{{font-family:WS;font-weight:700;src:url({F}/work-sans/files/work-sans-latin-700-normal.woff2)}}
@font-face{{font-family:WS;font-weight:500;src:url({F}/work-sans/files/work-sans-latin-500-normal.woff2)}}
*{{box-sizing:border-box}} body{{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:WS}}
.logo{{display:flex;align-items:flex-end;gap:.05em;font-family:BS;font-weight:900;font-size:80px;line-height:.8}}
.logo svg{{height:1.25em;width:auto;transform:translateY(.1em)}}
</style>'''
LOGO = lambda c: f'<div class="logo" style="color:{c}"><span>vap</span><svg viewBox="0 0 58 270"><path d="M19 92 L39 92 L35 76 L23 76 Z" fill="#555"/><rect x="4" y="92" width="50" height="170" rx="16" fill="currentColor"/><rect x="16" y="200" width="26" height="34" rx="7" fill="#fff"/></svg><span>dm</span></div>'
JS_UTIL = 'const C=x=>Math.min(1,Math.max(0,x)),E=x=>1-Math.pow(1-C(x),3),B=x=>{x=C(x);const c1=1.7,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};'

def top3(items, titulo, sub, cta):
    # items: [(nombre, emoji, color, ink)] en orden 3,2,1
    data = json.dumps(items, ensure_ascii=False)
    return HEAD + f'''<style>
body{{background:#f4f1ec;color:#1c1c1f}}
#hd{{position:absolute;left:80px;top:250px}} #tt{{position:absolute;left:76px;top:380px;font-family:BS;font-weight:900;font-size:150px;line-height:.84;text-transform:uppercase}}
#sub{{position:absolute;left:80px;top:650px;font-size:40px;font-weight:500;opacity:.7}}
.card{{position:absolute;left:60px;right:60px;top:760px;height:900px;border-radius:60px;overflow:hidden}}
.num{{position:absolute;left:50px;top:20px;font-family:BS;font-weight:900;font-size:520px;line-height:1;opacity:.95}}
.em{{position:absolute;right:40px;top:110px;font-size:330px;line-height:1}}
.nm{{position:absolute;left:60px;right:60px;bottom:70px;font-family:BS;font-weight:900;text-transform:uppercase;font-size:130px;line-height:.85}}
#end{{position:absolute;inset:0;background:#1c1c1f;color:#fff;transform:translateY(100%)}}
#end .h{{position:absolute;left:76px;top:600px;font-family:BS;font-weight:900;font-size:180px;line-height:.82;text-transform:uppercase}}
#end .s{{position:absolute;left:80px;top:1000px;font-size:48px;max-width:900px;line-height:1.3}}
#end .pill{{position:absolute;left:80px;top:1250px;background:#d7141a;color:#fff;border-radius:999px;padding:26px 50px;font-size:48px}}
#end .lg{{position:absolute;left:80px;top:250px}}
</style></head><body>
<div id="hd">{LOGO('#d7141a')}</div><div id="tt">{titulo}</div><div id="sub">{sub}</div>
<div id="cards"></div>
<div id="end"><div class="lg">{LOGO('#fff')}</div><div class="h">{cta[0]}<br>{cta[1]}</div><div class="s">{cta[2]}</div><div class="pill">Link en la bio</div></div>
<script>{JS_UTIL}
const IT={data}; const cards=document.getElementById('cards');
IT.forEach((it,i)=>{{const d=document.createElement('div');d.className='card';d.style.background=it[2];d.style.color=it[3];
 d.innerHTML=`<div class="num">${{3-i}}</div><div class="em">${{it[1]}}</div><div class="nm">${{it[0]}}</div>`;cards.appendChild(d);}});
window.DUR=10;
window.render=t=>{{
  document.getElementById('tt').style.transform=`translateY(${{(1-E(t/.5))*-60}}px)`; document.getElementById('tt').style.opacity=C(t/.3);
  [...cards.children].forEach((d,i)=>{{const a=0.6+i*2.2, p=B((t-a)/.5), out=E((t-a-1.9)/.35)*(i<2?1:0);
    d.style.transform=`translateX(${{(1-p)*1200 - out*1300}}px) rotate(${{(1-p)*8 - out*8}}deg)`;
    d.querySelector('.num').style.transform=`scale(${{.5+.5*B((t-a-.2)/.5)}})`;
    d.querySelector('.em').style.transform=`rotate(${{Math.sin(t*3)*8}}deg) scale(${{B((t-a-.35)/.5)}})`;}});
  const e=document.getElementById('end'); e.style.transform=`translateY(${{(1-E((t-7.4)/.4))*100}}%)`;
  e.querySelector('.pill').style.transform=`scale(${{1+.06*Math.sin(t*8)}})`;
}};</script></body></html>'''

def faq(qa, titulo, cta):
    data = json.dumps(qa, ensure_ascii=False)
    return HEAD + f'''<style>
body{{background:#1c1c1f;color:#fff}}
#hd{{position:absolute;left:80px;top:250px}}
#tt{{position:absolute;left:76px;top:370px;font-family:BS;font-weight:900;font-size:140px;line-height:.84;text-transform:uppercase;color:#f2b705}}
.q{{position:absolute;left:70px;right:70px;top:700px;opacity:0}}
.q .b1{{display:inline-block;background:#fff;color:#1c1c1f;border-radius:44px 44px 44px 10px;padding:34px 44px;font-size:56px;font-weight:700;line-height:1.2;max-width:900px}}
.q .b2{{display:block;margin:40px 0 0 120px;background:#d7141a;color:#fff;border-radius:44px 44px 10px 44px;padding:40px 46px;font-family:BS;font-weight:900;font-size:110px;line-height:.9;text-transform:uppercase}}
.q .b2 small{{display:block;font-family:WS;font-weight:500;font-size:40px;text-transform:none;margin-top:18px;line-height:1.3}}
.dots{{position:absolute;left:80px;top:1560px;display:flex;gap:16px}} .dots i{{width:22px;height:22px;border-radius:50%;background:#444}}
#end{{position:absolute;inset:0;background:#f2b705;color:#1c1c1f;transform:translateY(100%)}}
#end .h{{position:absolute;left:76px;top:600px;font-family:BS;font-weight:900;font-size:220px;line-height:.82;text-transform:uppercase}}
#end .s{{position:absolute;left:80px;top:1060px;font-size:48px;max-width:900px;line-height:1.3}}
#end .pill{{position:absolute;left:80px;top:1250px;background:#1c1c1f;color:#fff;border-radius:999px;padding:26px 50px;font-size:48px}}
#end .lg{{position:absolute;left:80px;top:250px}}
</style></head><body>
<div id="hd">{LOGO('#fff')}</div><div id="tt">{titulo}</div><div id="qs"></div><div class="dots" id="dots"></div>
<div id="end"><div class="lg">{LOGO('#1c1c1f')}</div><div class="h">{cta[0]}<br>{cta[1]}</div><div class="s">{cta[2]}</div><div class="pill">Link en la bio</div></div>
<script>{JS_UTIL}
const QA={data}; const qs=document.getElementById('qs'), dots=document.getElementById('dots');
QA.forEach(([q,a,s])=>{{const d=document.createElement('div');d.className='q';d.innerHTML=`<div class="b1">${{q}}</div><div class="b2">${{a}}<small>${{s}}</small></div>`;qs.appendChild(d);dots.appendChild(document.createElement('i'));}});
const SEG=2.3; window.DUR=0.5+QA.length*SEG+2.6;
window.render=t=>{{
  document.getElementById('tt').style.opacity=C(t/.3);
  [...qs.children].forEach((d,i)=>{{const a=0.5+i*SEG, inn=C((t-a)/.15), out=C((t-a-SEG+.2)/.2)*(i<QA.length-1?1:0);
    d.style.opacity=inn*(1-out); d.querySelector('.b1').style.transform=`translateY(${{(1-B((t-a)/.4))*80}}px)`;
    const p2=B((t-a-.55)/.4); d.querySelector('.b2').style.transform=`scale(${{.3+.7*p2}})`; d.querySelector('.b2').style.transformOrigin='right top'; d.querySelector('.b2').style.opacity=C((t-a-.55)/.1);
    dots.children[i].style.background = (t>=a && (out<1)) ? '#f2b705' : '#444';}});
  const ea=0.5+QA.length*SEG; const e=document.getElementById('end'); e.style.transform=`translateY(${{(1-E((t-ea)/.4))*100}}%)`;
  e.querySelector('.pill').style.transform=`scale(${{1+.06*Math.sin(t*8)}})`;
}};</script></body></html>'''

def render(name, html, stills=None):
    path = f'/home/claude/ig/{name}.html'; open(path, 'w').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + path); pg.wait_for_timeout(500); dur = pg.evaluate('DUR')
        if stills:
            for t in stills:
                pg.evaluate(f'render({t})'); pg.screenshot(path=f'/home/claude/ig/st-{name}-{t}.jpg', type='jpeg', quality=80)
            b.close(); return
        tmp = f'/home/claude/ig/out/{name}.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for f in range(int(dur * FPS)):
            pg.evaluate(f'render({f / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); ff.wait(); b.close()
        if ff.returncode == 0: os.rename(tmp, f'/home/claude/ig/out/{name}.mp4')

JOBS = {
 'r9-top3-semana': (lambda: top3([('Sour Apple Ice', '🍏', '#7cc242', '#1c1c1f'), ('Watermelon Ice', '🍉', '#ff5a6e', '#fff'), ('Strawberry Raspberry Frost', '🍓', '#e63b6f', '#fff')],
                                 'Top 3<br>de la semana', 'Los más pedidos en vap.dm', ('¿Probaste', 'el número 1?', 'Pedilo desde el catálogo y llega por WhatsApp.')), [1.5, 3.6, 6.2, 8.5]),
 'r10-puntos-faq': (lambda: faq([('¿Cómo sumo puntos?', 'Comprando', 'Cada $100 que pagás = 1 punto.'), ('¿Para qué sirven?', 'Vapes gratis', 'Los canjeás por un BC Pro o un Ice King.'),
                                 ('¿Se vencen?', 'Nunca', 'Se acumulan compra tras compra.')], 'Programa<br>de puntos', ('Creá tu', 'cuenta', 'Entrá al catálogo, registrate y empezá a sumar.')), [1.6, 3.9, 6.2, 8.4]),
}
if __name__ == '__main__':
    n = sys.argv[1]; html, st = JOBS[n][0](), JOBS[n][1]
    render(n, html, st if len(sys.argv) > 2 else None); print('ok')
