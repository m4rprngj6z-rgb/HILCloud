"""Avisa si el export de uso trae valores nuevos en Superficie, Punto de acceso o Subsuperficie
(p. ej. el uso de Harvey desde Microsoft 365 Copilot). Tony, 8 dic 2026.
Uso: python3 scripts/vigilar_valores.py <carpeta_exports> [--salida archivo.md]"""
import glob, json, os, sys
import pandas as pd

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
up = sys.argv[1]
sal = sys.argv[sys.argv.index('--salida') + 1] if '--salida' in sys.argv else None
conoc = json.load(open(os.path.join(R, 'data', 'valores_conocidos.json'), encoding='utf-8'))
fs = sorted(glob.glob(os.path.join(up, 'harvey-usage-start_*.xlsx')))
df = pd.concat([pd.read_excel(f) for f in fs]).drop_duplicates('ID de uso único')
lineas = []
for col, vistos in conoc.items():
    if col.startswith('_') or col not in df.columns:
        continue
    toks = df[col].dropna().astype(str).str.split(r',\s*').explode().str.strip()
    nuevos = sorted(set(toks) - set(vistos) - {''})
    for v in nuevos:
        m = df[df[col].astype(str).str.contains(v, regex=False)]
        quien = ', '.join(sorted(m['Usuario'].astype(str).str.split('@').str[0].unique())[:8])
        lineas.append(f'- {col}: "{v}" aparece en {len(m)} acciones ({quien}); primera {m["Tiempo (Etc/GMT+6)"].min()}')
txt = ('## Valores nuevos en el export de uso\n' + ('\n'.join(lineas) if lineas else '- Ninguno.') + '\n')
print(txt)
if sal:
    open(sal, 'a', encoding='utf-8').write('\n' + txt)
