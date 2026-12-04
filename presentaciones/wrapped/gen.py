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
card('soochoa.html','#00C2A8','#7B2FF7','#FF8C42','Harvey Wrapped 2026','Sofía<br>Ochoa','Simulacro · datos del 24 ago al 27 nov 2026','649','acciones en 14 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='343 acciones: tu mejor mes, con 69 por semana.',bg='#FF8C42',fg='#0E1230'),
 dict(k='Tu dupla',v='Outlook y Word',m=True,s='350 de tus 649 acciones, casi mitad y mitad: 177 y 173.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu workflow',v='Validador de Expedientes Legales',m=True,s='56 corridas desde el 24 sep.',bg='#7B2FF7'),
 dict(k='Tu día Harvey',v='Jueves',s='A la 1 de la tarde.',bg='#1FA2FF'),
 dict(k='Tu semana récord',v='100 acciones',m=True,s='del 12 al 16 oct; 40 de ellas en workflows.',bg='rgba(255,255,255,.12)',wide=True)],'Solo tú recibes esta tarjeta')

# Arquetipos (Tony, 3 dic 2026): salen de la herramienta principal del periodo.
# O: Mago/Maga del correo | W: Arquitecto/a | Wo: Alquimista | V: Guardián/a del archivo
# A: Estratega | S: Solidario/a (comparte espacios) | 5+ herramientas sin una >35%: Todoterreno
def arq(v,s): return dict(k='Tu arquetipo',v=v,m=True,s=s,bg='rgba(255,255,255,.12)',wide=True)
F='Solo tú recibes esta tarjeta'
card('rrcubillo.html','#FFD23F','#1FA2FF','#7B2FF7','Harvey Wrapped 2026','Raquel<br>Reyes',P,'296','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='99 acciones: tu mejor mes.',bg='#FFD23F',fg='#0E1230'),
 dict(k='Tu workflow',v='Validador de Expedientes Legales',m=True,s='17 corridas desde el 24 sep.',bg='#7B2FF7'),
 dict(k='Tu hora Harvey',v='Mediodía',s='Entre las 12 y la 1 es cuando más lo usas.',bg='#1FA2FF'),
 dict(k='Tu semana récord',v='35',s='acciones del 24 al 28 ago; 20 de ellas en Word.',bg='#1DB954',fg='#0E1230'),
 arq('La Guardiana del archivo','Tu fuerte es consultar tus expedientes: 84 acciones en Vault, más que en cualquier otra herramienta.')],F)
card('farcos.html','#F72585','#7B2FF7','#00C2A8','Harvey Wrapped 2026','Fehebell<br>Arcos',P,'156','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='89 acciones: tu mejor mes.',bg='#F72585'),
 dict(k='Tu día Harvey',v='Viernes',s='A las 10 de la mañana.',bg='#00C2A8',fg='#0E1230'),
 dict(k='Tu semana récord',v='32',s='acciones del 12 al 16 oct; 21 de ellas en Assistant.',bg='#FFD23F',fg='#0E1230'),
 dict(k='Tu día récord',v='20',s='acciones el 6 de noviembre.',bg='#7B2FF7'),
 arq('La Estratega','Piensas en voz alta con Harvey: 2 de cada 3 de tus acciones fueron en Assistant.')],F)
card('amireles.html','#1DB954','#FF8C42','#1FA2FF','Harvey Wrapped 2026','Alejandra<br>Mireles',P,'297','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='94 acciones: tu mejor mes.',bg='#FF8C42',fg='#0E1230'),
 dict(k='Tu workflow',v='Clasificación de Productos y Servicios Niza',m=True,s='18 corridas desde el 24 sep.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu día Harvey',v='Jueves',s='A las 11 de la mañana.',bg='#1FA2FF'),
 dict(k='Tu semana récord',v='41',s='acciones del 10 al 14 ago; 28 de ellas en Assistant.',bg='#7B2FF7'),
 arq('La Arquitecta','Construyes con procesos: 106 corridas de workflows, tu herramienta número uno.')],F)
card('juagalvez.html','#1FA2FF','#FFD23F','#F72585','Harvey Wrapped 2026','Juan Miguel<br>Gálvez',P,'159','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='62 acciones: tu mejor mes.',bg='#1FA2FF'),
 dict(k='Creciste',v='De 17 a 62',m=True,s='acciones al mes, de septiembre a octubre.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu día Harvey',v='Miércoles',s='A las 2 de la tarde.',bg='#F72585'),
 dict(k='Tu semana récord',v='36',s='acciones del 10 al 14 ago; 28 de ellas en Word.',bg='#FFD23F',fg='#0E1230'),
 arq('El Alquimista','Conviertes borradores en documentos: 89 de tus 159 acciones fueron dentro de Word.')],F)
card('zmanzur.html','#7B2FF7','#00C2A8','#FFD23F','Harvey Wrapped 2026','Zurihe<br>Manzur',P,'170','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='58 acciones: tu mejor mes.',bg='#00C2A8',fg='#0E1230'),
 dict(k='Tu constancia',v='16 de 16',s='semanas con Harvey, sin faltar una.',bg='#FFD23F',fg='#0E1230'),
 dict(k='Tu día Harvey',v='Martes',s='A las 5 de la tarde.',bg='#7B2FF7'),
 dict(k='Tu semana récord',v='21',s='acciones, y la repetiste 3 veces: en agosto, octubre y noviembre.',bg='#F72585'),
 arq('La Estratega','Piensas en voz alta con Harvey: Assistant es tu herramienta número uno (46 acciones desde el 24 sep), seguida de cerca por Vault (41).')],F)
# Champions (3 dic 2026)
card('jbelloc.html','#1FA2FF','#00C2A8','#7B2FF7','Harvey Wrapped 2026 · Champion','Jorge<br>Belloc',P,'352','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Septiembre',s='101 acciones: tu mejor mes.',bg='#1FA2FF'),
 dict(k='Tu workflow',v='Generar Alegatos en Respuesta a Oficio',m=True,s='10 corridas desde el 24 sep.',bg='#FFD23F',fg='#0E1230'),
 dict(k='Tu día Harvey',v='Jueves',s='Al mediodía.',bg='#7B2FF7'),
 dict(k='Tu semana récord',v='38',s='acciones del 21 al 25 sep; 19 de ellas en Vault.',bg='#00C2A8',fg='#0E1230'),
 arq('El Guardián del archivo','Tu fuerte es consultar tus expedientes: 191 acciones en Vault, más de la mitad de todo lo que hiciste.')],F)
card('nsotelo.html','#F72585','#FFD23F','#1DB954','Harvey Wrapped 2026 · Champion','Karime<br>Sotelo',P,'582','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Noviembre',s='187 acciones: tu mejor mes.',bg='#F72585'),
 dict(k='Tu workflow',v='Contrato de Donación',m=True,s='28 corridas desde el 24 sep.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu día Harvey',v='Miércoles',s='A las 9 de la mañana.',bg='#1FA2FF'),
 dict(k='Tu semana récord',v='83',s='acciones del 16 al 20 nov; 35 de ellas en workflows.',bg='#FFD23F',fg='#0E1230'),
 arq('La Estratega','Assistant es tu base, con 210 acciones, y a su alrededor usaste 4 herramientas más.')],F)
card('amhernandez.html','#7B2FF7','#FF8C42','#1FA2FF','Harvey Wrapped 2026 · Champion','Amed<br>Hernández',P,'240','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Noviembre',s='88 acciones: tu mejor mes.',bg='#7B2FF7'),
 dict(k='Creciste',v='De 29 a 88',m=True,s='acciones al mes, de septiembre a noviembre.',bg='#1DB954',fg='#0E1230'),
 dict(k='Tu día Harvey',v='Jueves',s='A las 10 de la mañana.',bg='#FF8C42',fg='#0E1230'),
 dict(k='Tu semana récord',v='42',s='acciones del 23 al 27 nov; 33 de ellas en Assistant.',bg='#1FA2FF'),
 arq('El Estratega','Piensas en voz alta con Harvey: 3 de cada 4 de tus acciones fueron en Assistant.')],F)
card('gubernal.html','#00C2A8','#F72585','#FFD23F','Harvey Wrapped 2026 · Champion','Gustavo<br>Bernal',P,'386','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Septiembre',s='154 acciones: tu mejor mes.',bg='#00C2A8',fg='#0E1230'),
 dict(k='Tu revelación',v='Vault',s='48 de tus 103 acciones desde el 24 sep.',bg='#F72585'),
 dict(k='Tu día Harvey',v='Jueves',s='A las 2 de la tarde.',bg='#7B2FF7'),
 dict(k='Tu semana récord',v='87',s='acciones del 14 al 18 sep; 85 de ellas en Assistant.',bg='#FFD23F',fg='#0E1230'),
 arq('El Estratega','Piensas en voz alta con Harvey: 327 acciones en Assistant, tu herramienta número uno.')],F)
card('jnajera.html','#FF8C42','#7B2FF7','#1DB954','Harvey Wrapped 2026 · Champion','Jean Cub<br>Nájera',P,'168','acciones en 16 semanas',[
 dict(k='Tu mes pico',v='Octubre',s='58 acciones: tu mejor mes.',bg='#FF8C42',fg='#0E1230'),
 dict(k='Tu workflow',v='Extraer Datos Laborales Banca',m=True,s='39 corridas desde el 24 sep.',bg='#7B2FF7'),
 dict(k='Tu día Harvey',v='Viernes',s='A las 5 de la tarde.',bg='#1FA2FF'),
 dict(k='Tu constancia',v='16 de 16',s='semanas con Harvey, sin faltar una.',bg='#1DB954',fg='#0E1230'),
 arq('El Arquitecto','Construyes con procesos: 113 corridas de workflows, 2 de cada 3 de tus acciones.')],F)
