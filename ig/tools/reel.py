import sys, subprocess, os, json
from playwright.sync_api import sync_playwright

F = 'file:///home/claude/ig/node_modules/@fontsource'
LOGO_SVG = '<svg viewBox="0 0 58 270"><path d="M19 92 L39 92 L35 76 L23 76 Z" fill="#1a1a1a"/><rect x="4" y="92" width="50" height="170" rx="16" fill="currentColor"/><rect x="16" y="200" width="26" height="34" rx="7" fill="#fff"/><rect x="21" y="207" width="16" height="5" rx="2.5" fill="currentColor"/><rect x="21" y="217" width="10" height="5" rx="2.5" fill="currentColor"/><rect x="11" y="104" width="7" height="80" rx="3.5" fill="#fff" opacity=".35"/></svg>'
def logo(c, s): return f'<div class="logo" style="color:{c};font-size:{s}px"><span>vap</span>{LOGO_SVG}<span>dm</span></div>'

DUR = 8.0; FPS = 30

def html(r):
    lines = ''.join(f'<div class="ln" data-i="{i}">{l}</div>' for i, l in enumerate(r['lines']))
    lista = ''
    if r.get('lista'):
        lista = '<div class="lista">' + ''.join(f'<div class="it" data-i="{i}" style="background:{b};color:{t}">{n}</div>' for i,(n,b,t) in enumerate(r['lista'])) + '</div>'
    return f'''<html><head><style>
@font-face{{font-family:BS;font-weight:900;src:url({F}/big-shoulders-display/files/big-shoulders-display-latin-900-normal.woff2)}}
@font-face{{font-family:WS;font-weight:700;src:url({F}/work-sans/files/work-sans-latin-700-normal.woff2)}}
@font-face{{font-family:WS;font-weight:500;src:url({F}/work-sans/files/work-sans-latin-500-normal.woff2)}}
*{{box-sizing:border-box}} body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:WS}}
.logo{{display:flex;align-items:flex-end;gap:.05em;font-family:BS;font-weight:900;line-height:.8}}
.logo svg{{height:1.25em;width:auto;margin:0 .02em;transform:translateY(.1em)}}
#bg{{position:absolute;inset:0;background:{r['bg']}}}
#rays{{position:absolute;left:50%;top:640px;width:2600px;height:2600px;margin:-1300px 0 0 -1300px;border-radius:50%;background:repeating-conic-gradient(rgba(255,255,255,.16) 0 10deg,transparent 10deg 20deg);opacity:0}}
.pt{{position:absolute;font-size:110px;line-height:1;opacity:.9}}
#band{{position:absolute;left:-200px;right:-200px;top:1530px;height:150px;background:#f2b705;color:#1c1c1f;transform:rotate(-6deg);overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,.25)}}
#band .tr{{position:absolute;top:22px;white-space:nowrap;font-family:BS;font-weight:900;font-size:110px;line-height:1;text-transform:uppercase}}
#flash{{position:absolute;inset:0;background:#fff;pointer-events:none}}
#wrap{{position:absolute;inset:0}}
#cta .h{{text-shadow:10px 10px 0 #1c1c1f}}
#arrow{{position:absolute;left:50%;top:1500px;font-size:160px;margin-left:-80px}}
#top{{position:absolute;left:80px;top:250px}}
#emo{{position:absolute;left:50%;top:400px;width:600px;margin-left:-300px;text-align:center;font-size:480px;line-height:1;filter:drop-shadow(0 30px 40px rgba(0,0,0,.2))}}
#mod{{position:absolute;left:80px;top:890px;font-size:42px;font-weight:700;color:{r['ink']}}}
#big{{position:absolute;left:70px;top:960px;text-shadow:8px 8px 0 rgba(0,0,0,.25);font-family:BS;font-weight:900;text-transform:uppercase;line-height:.82;font-size:{r.get('size',210)}px;color:{r['ink']}}}
.ln{{will-change:transform}}
.lista{{position:absolute;left:0;right:0;top:520px}}
.it{{font-family:BS;font-weight:900;text-transform:uppercase;font-size:{r.get('it_size',84)}px;line-height:1;padding:16px 80px 14px;white-space:nowrap}}
#cta{{position:absolute;left:0;right:0;bottom:0;height:1920px;background:#d7141a;color:#fff;transform:translateY(100%)}}
#cta .col{{position:absolute;left:70px;right:60px;top:560px;display:flex;flex-direction:column;align-items:flex-start;gap:44px}}
#cta .h{{font-family:BS;font-weight:900;text-transform:uppercase;font-size:{r.get('cta_size',250)}px;line-height:.82}}
#cta .s{{margin-left:10px;font-size:52px;font-weight:700;line-height:1.25;max-width:880px}}
#cta .pill{{margin-left:10px;background:#fff;color:#d7141a;border-radius:999px;padding:26px 46px;font-size:48px;font-weight:700}}
#cta .lg{{position:absolute;left:80px;top:250px}}
</style></head><body>
<div id="wrap"><div id="bg"></div><div id="rays"></div><div id="pts"></div><div id="top">{logo('#fff' if r['ink']=='#fff' else '#d7141a',84)}</div>
<div id="emo">{r.get('emoji','')}</div><div id="mod">{r.get('mod','')}</div><div id="big">{lines}</div>{lista}<div id="band"><div class="tr">{(r.get('band','40.000 puffs ★ Ice King ★ BC Pro ★ ')*6)}</div></div></div>
<div id="cta"><div class="lg">{logo('#fff',84)}</div><div class="col"><div class="h">{r['cta'][0]}<br>{r['cta'][1]}</div><div class="s">{r['cta_sub']}</div><div class="pill">Link en la bio 👆</div></div><div id="arrow">👆</div></div><div id="flash"></div>
<script>
const E=(x)=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
const B=(x)=>{{x=Math.min(1,Math.max(0,x));const c1=1.7,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);}};
window.render=(t)=>{{
  const C=(x)=>Math.min(1,Math.max(0,x));
  const fl=document.getElementById('flash'); const ca={r.get('cta_at',4.8)};
  fl.style.opacity = Math.max(1-C(t/0.25), (t>ca && t<ca+0.25)? 0.8*(1-C((t-ca)/0.25)) : 0);
  const rays=document.getElementById('rays'); rays.style.opacity=C(t/0.4); rays.style.transform=`rotate(${{t*18}}deg) scale(${{0.8+0.2*E(t/0.6)}})`;
  const emo=document.getElementById('emo'); const ep=B(t/0.6);
  emo.style.transform=`translateY(${{Math.sin(t*2.6)*18}}px) rotate(${{Math.sin(t*1.8)*8}}deg) scale(${{0.2+0.8*ep}})`;
  const pts=document.getElementById('pts'); if(!pts.dataset.ok){{ pts.dataset.ok=1; const e='{r.get('emoji','') or '✨'}'; for(let i=0;i<9;i++){{ const d=document.createElement('div'); d.className='pt'; d.textContent=e; d.dataset.i=i; pts.appendChild(d);}} }}
  pts.querySelectorAll('.pt').forEach(d=>{{ const i=+d.dataset.i; const x=(i*137)%1000+20; const sp=160+ (i*53)%140; const y=1950-((t*sp + i*230)%2200); d.style.transform=`translate(${{x}}px,${{y}}px) rotate(${{t*60+i*40}}deg) scale(${{0.5+(i%3)*0.25}})`; d.style.opacity=C(t/0.5)*0.85; }});
  let shake=0;
  document.querySelectorAll('.ln').forEach(el=>{{const i=+el.dataset.i, s0=0.7+i*0.32, p=B((t-s0)/0.4); el.style.transform=`translateX(${{(1-p)*(i%2?1:-1)*1100}}px) skewX(${{(1-p)*-12}}deg)`; el.style.opacity=C((t-s0)/0.08); const dt=t-s0-0.35; if(dt>0&&dt<0.2) shake=Math.max(shake,(1-dt/0.2)); }});
  document.querySelectorAll('.it').forEach(el=>{{const i=+el.dataset.i, s0=0.4+i*0.16, p=B((t-s0)/0.35); el.style.transform=`translateX(${{(1-p)*(i%2?1:-1)*1200}}px)`; const dt=t-s0-0.3; if(dt>0&&dt<0.15) shake=Math.max(shake,0.6*(1-dt/0.15)); }});
  const w=document.getElementById('wrap'); w.style.transform=`translate(${{Math.sin(t*90)*14*shake}}px,${{Math.cos(t*77)*14*shake}}px)`;
  const m=document.getElementById('mod'); m.style.opacity=C((t-0.5)/0.3);
  document.getElementById('top').style.opacity=C((t-0.3)/0.3);
  const band=document.getElementById('band'); const bp=E((t-1.4)/0.5); band.style.transform=`rotate(-6deg) scaleX(${{bp}})`;
  band.querySelector('.tr').style.transform=`translateX(${{-t*260}}px)`;
  const c=document.getElementById('cta'); const cp=E((t-ca)/0.35); c.style.transform=`translateY(${{(1-cp)*100}}%)`;
  const strobe = t>ca+0.35 && t<ca+1.1 ? (Math.floor((t-ca)*8)%2) : 0; c.style.background = strobe? '#f2b705':'#d7141a';
  const h=c.querySelector('.h'); const hp=B((t-ca-0.2)/0.45); h.style.transform=`scale(${{0.5+0.5*hp}}) rotate(${{(1-hp)*-6}}deg)`; h.style.transformOrigin='left top';
  const pl=c.querySelector('.pill'); pl.style.transform=`scale(${{1+0.07*Math.sin(t*8)}})`;
  document.getElementById('arrow').style.transform=`translateY(${{-Math.abs(Math.sin(t*5))*60}}px)`;
}};
</script></body></html>'''

def render(name, r, stills=None):
    path = f'/home/claude/ig/{name}.reel.html'; open(path, 'w').write(html(r))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1920})
        pg.goto('file://' + path); pg.wait_for_timeout(500)
        if stills:
            for t in stills:
                pg.evaluate(f'render({t})'); pg.screenshot(path=f'/home/claude/ig/st-{name}-{t}.jpg', type='jpeg', quality=80)
            b.close(); return
        tmp = f'/home/claude/ig/out/{name}.tmp.mp4'; os.makedirs('/home/claude/ig/out', exist_ok=True)
        ff = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
              '-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',tmp], stdin=subprocess.PIPE)
        for f in range(int(DUR*FPS)):
            pg.evaluate(f'render({f/FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); ff.wait(); b.close()
        if ff.returncode == 0: os.rename(tmp, f'/home/claude/ig/out/{name}.mp4')

SAB = [('Black Mint','#1c1c1f','#fff'),('Strawberry Raspberry Frost','#e63b6f','#fff'),('Golden Berry','#f2b705','#1c1c1f'),('Triple Berry','#6a2c91','#fff'),
       ('Watermelon Ice','#ff5a6e','#fff'),('Sour Apple Ice','#7cc242','#1c1c1f'),('Blackberry Grape','#3b1e54','#fff'),('Blue Razz Ice','#1e6fe0','#fff')]
CTA = ('Pedí', 'el tuyo')
REELS = {
 'r1-presentacion': dict(bg='#d7141a', ink='#fff', emoji='💨', mod='Elf Bar Ice King y EBCREATE BC Pro', lines=['40.000','puffs'], size=260, cta=CTA, cta_sub='Elegí tus sabores en el catálogo y pedí por WhatsApp.'),
 'r2-watermelon-ice': dict(bg='#ff5a6e', ink='#fff', emoji='🍉', mod='EBCREATE BC Pro', lines=['Watermelon','Ice'], size=180, cta=CTA, cta_sub='Sandía bien fresca con final helado. Pedilo por WhatsApp.'),
 'r3-strawberry-raspberry-frost': dict(bg='#e63b6f', ink='#fff', emoji='🍓', mod='EBCREATE BC Pro · el más pedido', lines=['Strawberry','Raspberry','Frost'], size=190, cta=CTA, cta_sub='Frutilla y frambuesa con un toque helado. Pedilo por WhatsApp.'),
 'r4-puntos': dict(bg='#1c1c1f', ink='#fff', emoji='🎁', mod='Programa de puntos vap.dm', lines=['Sumá','puntos.','Llevate','un vape.'], size=170, band='1 punto cada $100 ★ Canjealos por vapes ★ ', cta=('Creá tu','cuenta'), cta_sub='Cada compra te suma puntos para canjear por un vape a elección.'),
 'r5-sabores-bc-pro': dict(bg='#fff', ink='#1c1c1f', emoji='', mod='', lines=[], lista=SAB, band='8 sabores ★ BC Pro ★ 40.000 puffs ★ ', cta=('¿Cuál es', 'el tuyo?'), cta_size=210, cta_at=5.0, cta_sub='Elegí tus sabores en el catálogo y pedí por WhatsApp.'),
 'r6-felices-fiestas': dict(bg='#d7141a', ink='#fff', emoji='🎁', mod='Regalá (o regalate) un vape', lines=['Felices','fiestas'], size=250, band='Felices fiestas ★ vap.dm ★ ', cta=('Pedí antes', 'del 24'), cta_size=210, cta_sub='Elegí tus sabores en el catálogo y pedí por WhatsApp.'),
}

REELS['r7-ice-king-y-bc-pro']=dict(bg='#fff', ink='#1c1c1f', emoji='', mod='', lines=[], it_size=72, band='Elf Bar Ice King ★ EBCREATE BC Pro ★ 40.000 puffs ★ ',
  lista=[('Elf Bar Ice King ▸','#d7141a','#fff'),('Mango Magic','#ffb020','#1c1c1f'),('Miami Mint','#2bb673','#fff'),('Sour Strawberry Dragon','#e63b6f','#fff'),('Grape Ice','#6a2c91','#fff'),
         ('EBCREATE BC Pro ▸','#1c1c1f','#fff'),('Black Mint','#3a3a40','#fff'),('Golden Berry','#f2b705','#1c1c1f'),('Watermelon Ice','#ff5a6e','#fff'),('Blue Razz Ice','#1e6fe0','#fff')],
  cta=('Elegí', 'el tuyo'), cta_at=5.0, cta_sub='Ice King o BC Pro: pedí por WhatsApp desde el catálogo.')
REELS['h1-stock-hoy']=dict(bg='#fff', ink='#1c1c1f', emoji='', mod='', lines=[], it_size=70, band='Stock de hoy ★ BC Pro ★ Ice King ★ ',
  lista=[('Hay stock hoy ▸','#d7141a','#fff'),('Strawberry Raspberry Frost','#e63b6f','#fff'),('Watermelon Ice','#ff5a6e','#fff'),('Sour Apple Ice','#7cc242','#1c1c1f'),
         ('Golden Berry','#f2b705','#1c1c1f'),('Black Mint','#3a3a40','#fff'),('Blue Razz Ice · el último','#1e6fe0','#fff'),('Tripleberry · el último','#6a2c91','#fff'),('Ice King ▸ consultá','#1c1c1f','#fff')],
  cta=('Pedí', 'el tuyo'), cta_at=5.0, cta_sub='Elegí tu sabor en el catálogo y pedilo por WhatsApp.')
if __name__ == '__main__':
    which = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'full'
    names = list(REELS) if which == 'all' else [which]
    for n in names:
        render(n, REELS[n], stills=[2.4, 6.5] if mode == 'stills' else None)
    print('ok')
