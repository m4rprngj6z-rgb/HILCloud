import json,glob,sys,re,pandas as pd
sys.path.insert(0,'/home/claude/hilcloud/scripts');from etl import classify
H='/home/claude/hilcloud'
T=['A','Wo','V','W','O','S']
SDS=['ENN','CN','PLD','GC','JC','RL']
R=json.load(open(f'{H}/data/roster.json'))['personas']
# weekly history: union of estado folders, latest wins
hist={};info={}
for d in sorted(glob.glob(f'{H}/estado/2026-*')):
  for sd in SDS:
    fs=glob.glob(f'{d}/{sd}_*.json')
    if not fs: continue
    for r in json.load(open(fs[0]))['rows']:
      info[r['usuario']]=dict(nombre=r['nombre'],sd=sd,champion=r['champion'],puesto=r['puesto'])
      for h in r['historial']:
        h={**{k:0 for k in ['A','Wo','V','W','O','S']},**h}; hist.setdefault(r['usuario'],{})[h['viernes']]=h
U=[u for u in info if u in R and R[u]['sd'] in SDS and not R[u].get('baja_ejecutada')]
print('personas',len(U))
# detail since 24 sep
fs=sorted(glob.glob('/home/claude/up04/harvey-usage-start_*.xlsx'))
df=pd.concat([pd.read_excel(f) for f in fs]).drop_duplicates('ID de uso único')
df['t']=pd.to_datetime(df['Tiempo (Etc/GMT+6)']);df=df[(df.t>='2026-09-24')&(df.t.dt.weekday<5)]
df['u']=df['Usuario'].astype(str).str.split('@').str[0]
df['tool']=[classify(str(a),False,b,False,c) for a,b,c in zip(df['Superficie del producto'],df['Nombre del proyecto Vault'],df['Nombre del espacio'])]
q=pd.read_excel('/home/claude/up04/harvey-queries-2026-12-04T23_24_39.153190.xlsx')
q['u']=q['Usuario'].astype(str).str.split('@').str[0]
out={}
dj={k:0 for k in T}
for u in U:
  for h in hist[u].values():
    if h['viernes']>='2026-08-14':
      for k in T: dj[k]+=h[k]
N=sum(dj.values());djs={k:dj[k]/N for k in T}
for u in U:
  ws=[hist[u][k] for k in sorted(hist[u])]
  wa=[h for h in ws if h['viernes']>='2026-08-14']
  tot={k:sum(h[k] for h in wa) for k in T};n=sum(tot.values())
  mt={}
  for h in wa:
    m=h['viernes'][5:7];mt.setdefault(m,{k:0 for k in T})
    for k in T: mt[m][k]+=h[k]
  meses=[m for m in mt if sum(mt[m].values())>0]
  arq=None;best=0
  for k in T:
    if n==0: break
    sh=tot[k]/n;oi=sh/djs[k] if djs[k] else 0
    sost=sum(1 for m in meses if mt[m][k]/max(1,sum(mt[m].values()))>=0.2)
    if oi>=1.5 and sh>=0.25 and sost>=3 and oi>best: arq,best=k,oi
  if not arq and n and sum(1 for k in T if tot[k]/n>=0.10)>=4: arq='PIÑATA'
  # streaks
  run=mx=0;grun=gmx=0
  for h in ws:
    if h['total']>0: run+=1;mx=max(mx,run)
    elif not h['excepcion']: run=0
    if h['semaforo']=='verde': grun+=1;gmx=max(gmx,grun)
    elif not h['excepcion']: grun=0
  act=[h['total'] for h in ws if not h['excepcion']]
  first=[x for x in act if x>0][:4];last=act[-4:]
  g0=sum(first)/max(1,len(first));g1=sum(last)/max(1,len(last))
  s=df[df.u==u]
  out[u]=dict(**info[u],n=n,n_total=sum(h['total'] for h in ws),tot=tot,arq=arq,arq_oi=round(best,2),racha=mx,verde=gmx,
    sem_max=max((h['total'] for h in ws),default=0),sem_max_f=max(ws,key=lambda h:h['total'])['viernes'] if ws else None,
    crec=(round(g1/max(g0,3),2),round(g0,1),round(g1,1)),
    dia_max=(int(s.t.dt.date.value_counts().max()) if len(s) else 0, str(s.t.dt.date.value_counts().idxmax()) if len(s) else None),
    gallo=int((s.t.dt.hour<9).sum()),
    followups=int(s['Subsuperficie'].astype(str).str.contains('FOLLOWUP').sum()),
    validador=int(s['Nombre del workflow'].astype(str).str.contains('Validador',case=False).sum()),
    wf_distintos=int(s[s.tool=='W']['Nombre del workflow'].nunique()),
    feedback=int(q[q.u==u]['Valoración de los comentarios'].notna().sum()),
    alta=R[u].get('alta'))
pat=r'diapositiva|pptx|presentaci[oó]n|infograf|resumen ejecutivo|lenguaje (sencillo|claro|ciudadano)|reescrib|convi[eé]rt|transforma|tono m[aá]s|versi[oó]n (corta|ejecutiva)|para (un|una) (correo|presentaci)'
q['alq']=q['Consulta'].astype(str).str.contains(pat,case=False,regex=True)
for u in out:
  qq=q[q.u==u];out[u]['alq']=(int(qq.alq.sum()),len(qq),round(qq.alq.mean(),3) if len(qq) else 0)
v=pd.read_excel('/home/claude/up04/vaults_export_2026-12-04.xlsx')
v['u']=v['Propietario'].astype(str).str.split('@').str[0]
vs=v[v['Compartido con'].notna()].groupby('u')['Cantidad de consultas'].sum()
for u in out: out[u]['vault_compartido_q']=int(vs.get(u,0))
json.dump(out,open('/home/claude/premios/metricas.json','w'),ensure_ascii=False,indent=1,default=str)
print('DJ share',{k:round(v*100) for k,v in djs.items()})
