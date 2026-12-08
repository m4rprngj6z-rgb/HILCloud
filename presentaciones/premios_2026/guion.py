import json
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
P=json.load(open('premios.json'))
d=Document(); s=d.sections[0]; s.orientation=WD_ORIENT.LANDSCAPE; s.page_width,s.page_height=Inches(11),Inches(8.5)
s.left_margin=s.right_margin=Inches(0.5); s.top_margin=s.bottom_margin=Inches(0.45)
st=d.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(8.5)
h=d.add_paragraph(); r=h.add_run('Premios Harvey 2026: guion del M.C.'); r.bold=True; r.font.size=Pt(15); r.font.color.rgb=RGBColor(0x14,0x21,0x3D)
p=d.add_paragraph('Fiesta de la DJ, miércoles 9 de diciembre. Hilo conductor: el camino de la pastorela (el camino, los personajes, los que llegaron más lejos, los que guiaron, la invitación). 24 trofeos, 24 personas. En cada premio: lees la entrada y el dato, dices "y el trofeo es para..." y das clic: aparece el nombre. El texto completo está en las notas de cada lámina.'); p.runs[0].italic=True
rows=[('1','Apertura','','Bienvenida.'),('2','El camino','','Lo que antes tomaba días, hoy toma minutos: tres días de posada / romper la piñata (PLD); casi un Guadalupe-Reyes / semana y media (CN); del recalentado al recalentado / antes de que acabe la posada (RL). El logro es de toda la DJ.')]
for i,a in enumerate(P): rows.append((str(i+3),a['premio'],f"{a['quien']} ({a['sd']})",a['stat']+' '+a['label']))
rows.append(('20','Los Reyes Magos (6 trofeos)','Karime Sotelo, Jorge Belloc, Israel Márquez, Alejandra Mireles, Amed Hernández, Jean Cub Nájera','Pasan al frente los 6 Champions.'))
rows.append(('21','La Estrella de Belén','Zurihe Manzur (clic para revelar)','La que guía el camino. Cierre de premios.'))
rows.append(('22','Cierre','','Llegamos a Belén. El nacimiento no está completo: en 2027, más figuras. Feliz Navidad, DJ.'))
t=d.add_table(rows=1,cols=4); t.style='Light Grid Accent 1'; t.autofit=False
for c,txt in zip(t.rows[0].cells,['Lámina','Premio','Se lo lleva','El dato']): c.text=txt; c.paragraphs[0].runs[0].bold=True
for r_ in rows:
  for c,txt in zip(t.add_row().cells,r_): c.text=txt
W=[0.55,2.0,3.0,4.45]
for gc,w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')),W): gc.set(qn('w:w'),str(int(w*1440)))
for row in t.rows:
  for c,w in zip(row.cells,W):
    c.width=Inches(w)
    for pp in c.paragraphs:
      pp.paragraph_format.space_after=Pt(0)
      for rr in pp.runs: rr.font.size=Pt(8.5)
f=d.add_paragraph(); f.paragraph_format.space_before=Pt(6); rr=f.add_run('José Antonio Bueno Díaz  |  Gerente Contratos TI & AI'); rr.font.size=Pt(8)
d.save('Guion_MC_Premios_Harvey.docx')
