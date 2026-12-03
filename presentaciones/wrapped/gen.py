CSS='''*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Inter,'Liberation Sans',Arial,sans-serif;color:#fff;overflow:hidden;background:#0E1230}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 15% 10%,VAR1 0,transparent 45%),radial-gradient(circle at 90% 40%,VAR2 0,transparent 40%),radial-gradient(circle at 20% 85%,VAR3 0,transparent 45%),#0E1230}
.w{position:relative;padding:70px 70px}
.k{font-size:24px;letter-spacing:6px;text-transform:uppercase;font-weight:800;opacity:.85}
h1{font-size:96px;line-height:.95;font-weight:900;margin-top:18px;letter-spacing:-2px}
.per{font-size:24px;opacity:.75;margin-top:16px}
.big{margin-top:56px;background:rgba(255,255,255,.08);border-radius:40px;padding:44px 48px}
.big b{font-size:190px;line-height:.9;font-weight:900;display:block;letter-spacing:-6px}
.big span{font-size:34px;font-weight:600;opacity:.9;display:block;margin-top:26px}
.g{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:26px}
.t{border-radius:36px;padding:34px 36px;min-height:290px}
.t i{font-style:normal;font-size:22px;letter-spacing:3px;text-transform:uppercase;font-weight:800;opacity:.85;display:block}
.t b{font-size:66px;line-height:1;font-weight:900;display:block;margin-top:18px;letter-spacing:-1px}
.t b.m{font-size:44px;line-height:1.08}
.t span{font-size:25px;display:block;margin-top:14px;line-height:1.35;opacity:.92}
.wide{grid-column:1/3;min-height:0}
.foot{position:absolute;bottom:48px;left:70px;right:70px;font-size:19px;opacity:.6;display:flex;justify-content:space-between}
'''
def card(fn,c1,c2,c3,kick,name,per,bign,bigtxt,tiles,foot):
    css=CSS.replace('VAR1',c1).replace('VAR2',c2).replace('VAR3',c3)
    ts=''.join(f'<div class="t{" wide" if t.get("wide") else ""}" style="background:{t["bg"]};color:{t.get("fg","#fff")}"><i>{t["k"]}</i><b class="{"m" if t.get("m") else ""}">{t["v"]}</b><span>{t["s"]}</span></div>' for t in tiles)
    html=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body><div class="bg"></div><div class="w"><div class="k">{kick}</div><h1>{name}</h1><div class="per">{per}</div><div class="big"><b>{bign}</b><span>{bigtxt}</span></div><div class="g">{ts}</div></div><div class="foot"><span>{foot}</span><span>José Antonio Bueno Díaz | Gerente Contratos TI &amp; AI</span></div></body></html>'
    open(fn,'w').write(html)
P='Simulacro · datos del 10 ago al 27 nov 2026'
card('enn.html','#7B2FF7','#F72585','#1FA2FF','Harvey Wrapped 2026 · Tu Subdirección','Expansión<br>Nuevos Negocios',P,'5,092','acciones de 9 personas en 16 semanas',[
 dict(k='Su mes pico',v='Octubre',s='1,737 acciones: la semana del 12 oct fue la más alta, con 451.',bg='#F72585'),
 dict(k='La que más creció',v='Outlook',s='De 61 a 125 acciones por semana entre agosto y noviembre.',bg='#1DB954',fg='#0E1230'),
 dict(k='Workflow del año',v='Validador de Expedientes Legales',m=True,s='194 corridas desde el 24 sep.',bg='#FFD23F',fg='#0E1230'),
 dict(k='Su día Harvey',v='Miércoles',s='Entre las 10 y las 12 es cuando más se usa.',bg='#1FA2FF'),
 dict(k='Caso estrella',v='De 48 a 6.5 minutos',m=True,s='por expediente revisado con Harvey: 86% menos tiempo.',bg='rgba(255,255,255,.12)',wide=True)],'Harvey AI × Dirección Jurídica')
card('kmendez.html','#F72585','#FF8C42','#7B2FF7','Harvey Wrapped 2026','Karla<br>Méndez',P,'890','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Agosto',s='77 acciones por semana, tu mejor ritmo del periodo.',bg='#FF8C42',fg='#0E1230'),
 dict(k='Tu herramienta favorita',v='Outlook',s='Una de cada dos acciones tuyas fue desde el correo.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu semana récord',v='141',s='acciones del 24 al 28 ago; 71 de ellas en Word.',bg='#7B2FF7'),
 dict(k='Tu día Harvey',v='Miércoles',s='A las 4 de la tarde.',bg='#1FA2FF'),
 dict(k='Tu tipo',v='La que lo lleva al correo',m=True,s='Usaste las 6 herramientas de Harvey, pero tu fuerte es resolver desde Outlook.',bg='rgba(255,255,255,.12)',wide=True)],'Solo tú recibes esta tarjeta')
card('dfuentes.html','#1FA2FF','#1DB954','#F72585','Harvey Wrapped 2026','Diana<br>Fuentes',P,'562','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Septiembre',s='161 acciones en el mes.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu herramienta favorita',v='Word',s='187 acciones desde el add-in, redactando y revisando dentro del documento.',bg='#FFD23F',fg='#0E1230'),
 dict(k='Tu workflow',v='Minuta desde transcripción',m=True,s='20 corridas desde el 24 sep: tu primer workflow.',bg='#F72585'),
 dict(k='Tu día Harvey',v='Jueves',s='A las 5 de la tarde.',bg='#7B2FF7'),
 dict(k='Tu tipo',v='Todoterreno',m=True,s='Usaste las 6 herramientas de Harvey, de Word a Spaces, sin depender de una sola.',bg='rgba(255,255,255,.12)',wide=True)],'Solo tú recibes esta tarjeta')
