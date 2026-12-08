const pptxgen = require('pptxgenjs');
const React = require('react'); const RDS = require('react-dom/server'); const sharp = require('sharp');
const fa = { ...require('react-icons/fa'), ...require('react-icons/gi') };
const { applyTheme } = require('/root/.claude/skills/synced/e2bbeef2-bbae-4d47-8a5a-3cd933e34300_d7a65d70-982d-45b7-bcd4-21a0e58ba499/pptx/scripts/apply_theme.js');
const P = require('./premios.json');
const THEME = { name: 'Pastorela DJ', headFontFace: 'Cambria', bodyFontFace: 'Calibri',
  colors: { dk1: '14213D', lt1: 'FFFFFF', dk2: '1F2E52', lt2: 'C9D3E6', accent1: 'E9B949', accent2: 'B3243B', accent3: '2E7D5B', accent4: '8FA3C7', accent5: 'F4E3B5', accent6: '5B6B8C', hlink: 'E9B949', folHlink: 'C9D3E6' } };
const NAVY='14213D', CARD='1F2E52', GOLD='E9B949', RED='B3243B', MUTED='C9D3E6';
async function icon(name, color='14213D') {
  const svg = RDS.renderToStaticMarkup(React.createElement(fa[name], { color: '#'+color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return 'image/png;base64,' + buf.toString('base64');
}
(async () => {
  const pres = new pptxgen(); pres.layout = 'LAYOUT_16x9';
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = 'Premios Harvey 2026'; pres.author = 'José Antonio Bueno Díaz';
  const C = pres.SchemeColor;
  pres.defineSlideMaster({ title: 'NOCHE', background: { color: NAVY },
    objects: [{ text: { text: 'Premios Harvey 2026  |  Dirección Jurídica', options: { x: 0.6, y: 5.15, w: 6, h: 0.3, fontSize: 10, color: '8FA3C7', margin: 0 } } }],
    slideNumber: { x: 9.0, y: 5.15, w: 0.5, h: 0.3, fontSize: 10, color: '8FA3C7', align: 'right' } });
  const star = await icon('FaStar', NAVY);
  function badge(s, img, x, y, d) {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: GOLD }, line: { color: GOLD }, objectName: 'insignia' });
    const p = d * 0.26; s.addImage({ data: img, x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p, objectName: 'icono' });
  }
  // 1 portada
  pres.addSection({ title: 'Apertura' });
  let s = pres.addSlide({ masterName: 'NOCHE', sectionTitle: 'Apertura' });
  badge(s, star, 4.45, 0.7, 1.1);
  s.addText('La Pastorela de la DJ', { x: 0.6, y: 2.0, w: 8.8, h: 0.9, fontFace: 'Cambria', fontSize: 44, bold: true, color: 'FFFFFF', align: 'center', isTextBox: true });
  s.addText('Premios Harvey 2026', { x: 0.6, y: 2.9, w: 8.8, h: 0.6, fontSize: 24, color: GOLD, align: 'center', isTextBox: true });
  s.addText('Dirección Jurídica  |  9 de diciembre de 2026', { x: 0.6, y: 3.6, w: 8.8, h: 0.4, fontSize: 14, color: MUTED, align: 'center', isTextBox: true });
  s.addNotes('Bienvenida. Este año la DJ empezó a trabajar todos los días con inteligencia artificial. Hoy lo celebramos al estilo de una pastorela. Hay 24 trofeos, y ninguno es de adorno: todos salen de cómo cada quien usó Harvey de verdad.');
  // 2 el camino
  s = pres.addSlide({ masterName: 'NOCHE', sectionTitle: 'Apertura' });
  s.addText('Lo que antes tomaba días, hoy toma minutos', { x: 0.6, y: 0.45, w: 8.8, h: 0.7, fontFace: 'Cambria', fontSize: 30, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
  s.addText('ANTES', { x: 0.6, y: 1.3, w: 4.2, h: 0.3, fontSize: 12, bold: true, charSpacing: 2, color: '8FA3C7', isTextBox: true, margin: 0 });
  s.addText('HOY', { x: 5.2, y: 1.3, w: 4.2, h: 0.3, fontSize: 12, bold: true, charSpacing: 2, color: GOLD, isTextBox: true, margin: 0 });
  const filas = [['Tres días de posada','Lo que tardas en romper la piñata'],['Casi un Guadalupe-Reyes','Una semana y media'],['Del recalentado al recalentado','Antes de que se acabe la posada']];
  filas.forEach((f, i) => { const y = 1.7 + i * 0.85;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y, w: 4.2, h: 0.7, rectRadius: 0.1, fill: { color: CARD }, line: { color: CARD }, objectName: 'antes' + i });
    s.addText(f[0], { x: 0.8, y, w: 3.9, h: 0.7, fontSize: 17, color: MUTED, valign: 'middle', isTextBox: true, margin: 0 });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.2, y, w: 4.2, h: 0.7, rectRadius: 0.1, fill: { color: GOLD }, line: { color: GOLD }, objectName: 'hoy' + i });
    s.addText(f[1], { x: 5.4, y, w: 3.9, h: 0.7, fontSize: 17, bold: true, color: NAVY, valign: 'middle', isTextBox: true, margin: 0 }); });
  s.addText('Y así en las seis Subdirecciones. El logro es de toda la DJ.', { x: 0.6, y: 4.4, w: 8.8, h: 0.45, fontSize: 16, italic: true, color: GOLD, isTextBox: true, margin: 0 });
  s.addNotes('Antes de abrir los sobres, déjenme contarles qué pasó este año. En PLD, revisar una figura en listas de control tomaba tres días. Tres días de posada. Hoy toma lo que tardan en romper la piñata. En CN, analizar un oficio de autoridad tomaba casi un Guadalupe-Reyes completo. Hoy, semana y media. Y en RL, el reporte de juicios iba del recalentado al recalentado. Hoy está listo antes de que se acabe la posada. Y así en las seis Subdirecciones. Eso no lo hizo una herramienta sola: lo hicieron ustedes, todos los días, probando, preguntando y atreviéndose a trabajar distinto. Hoy vamos a premiar los casos más icónicos. Pero que quede claro: el logro es de toda la DJ. Ahora sí... que pase la primera mención. [Detalle, por si preguntan: PLD revisión de figuras 3 días a 10 min; CN análisis de oficios 20 a 7.4 días hábiles; RL reporte de juicios 3 días a 3.4 h. Reales de noviembre en Wave.]');
  // premios
  let sec = null;
  for (const a of P) {
    if (a.sec !== sec) { sec = a.sec; pres.addSection({ title: sec }); }
    s = pres.addSlide({ masterName: 'NOCHE', sectionTitle: sec });
    s.addText(a.tag.toUpperCase(), { x: 0.6, y: 0.45, w: 6, h: 0.3, fontSize: 12, bold: true, charSpacing: 2, color: GOLD, isTextBox: true, margin: 0 });
    badge(s, await icon(a.icon, NAVY), 0.6, 0.95, 0.95);
    s.addText(a.premio, { x: 1.8, y: 0.9, w: 7.6, h: 0.65, fontFace: 'Cambria', fontSize: 36, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0, fit: 'shrink' });
    s.addText(a.frase, { x: 1.8, y: 1.55, w: 7.6, h: 0.45, fontSize: 16, italic: true, color: MUTED, isTextBox: true, margin: 0 });
    s.addText(a.stat, { x: 0.6, y: 2.55, w: 4.3, h: 1.1, fontFace: 'Cambria', fontSize: a.stat.length > 5 ? 48 : 60, bold: true, color: GOLD, isTextBox: true, margin: 0 });
    s.addText(a.label, { x: 0.6, y: 3.7, w: 4.3, h: 1.0, fontSize: 15, color: 'FFFFFF', valign: 'top', isTextBox: true, margin: 0 });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.3, y: 2.55, w: 4.1, h: 2.1, rectRadius: 0.12, fill: { color: CARD }, line: { color: CARD }, objectName: 'ganador' });
    s.addText('Y el trofeo es para...', { x: 5.6, y: 2.8, w: 3.5, h: 0.35, fontSize: 13, bold: true, italic: true, color: GOLD, isTextBox: true, margin: 0 });
    s.addText(a.quien, { x: 5.6, y: 3.2, w: 3.5, h: 0.85, fontFace: 'Cambria', fontSize: 26, bold: true, color: 'FFFFFF', valign: 'top', isTextBox: true, margin: 0, fit: 'shrink', objectName: 'revela_nombre' });
    s.addText(a.sd, { x: 5.6, y: 4.05, w: 3.5, h: 0.4, fontSize: 14, color: MUTED, isTextBox: true, margin: 0, objectName: 'revela_sd' });
    s.addNotes(a.mc);
  }
  // Reyes Magos
  pres.addSection({ title: 'Cierre' });
  s = pres.addSlide({ masterName: 'NOCHE', sectionTitle: 'Cierre' });
  s.addText('RECONOCIMIENTO ESPECIAL', { x: 0.6, y: 0.45, w: 6, h: 0.3, fontSize: 12, bold: true, charSpacing: 2, color: GOLD, isTextBox: true, margin: 0 });
  badge(s, await icon('FaCrown', NAVY), 0.6, 0.95, 0.95);
  s.addText('Los Reyes Magos', { x: 1.8, y: 0.9, w: 7.6, h: 0.65, fontFace: 'Cambria', fontSize: 36, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
  s.addText('Le llevaron regalos a cada Subdirección. Aquí fueron seis', { x: 1.8, y: 1.55, w: 7.6, h: 0.45, fontSize: 16, italic: true, color: MUTED, isTextBox: true, margin: 0 });
  const ch = [['Karime Sotelo','ENN'],['Jorge Belloc','CN'],['Israel Márquez','PLD'],['Alejandra Mireles','GC'],['Amed Hernández','JC'],['Jean Cub Nájera','RL']];
  ch.forEach((c, i) => { const x = 0.6 + (i % 3) * 3.0, y = 2.35 + Math.floor(i / 3) * 1.35;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 2.7, h: 1.15, rectRadius: 0.1, fill: { color: CARD }, line: { color: CARD }, objectName: 'champion' + i });
    s.addText(c[0], { x: x + 0.2, y: y + 0.15, w: 2.3, h: 0.5, fontFace: 'Cambria', fontSize: 18, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0, fit: 'shrink' });
    s.addText('Champion ' + c[1], { x: x + 0.2, y: y + 0.65, w: 2.3, h: 0.35, fontSize: 13, color: GOLD, isTextBox: true, margin: 0 }); });
  s.addNotes('Y los que guiaron el camino. Toda pastorela termina con los Reyes Magos, y este año fueron seis. Son quienes le llevaron Harvey a cada Subdirección: capacitaron, resolvieron dudas y armaron workflows. Pido que pasen al frente: Karime Sotelo, de ENN. Jorge Belloc, de CN. Israel Márquez, de PLD. Alejandra Mireles, de GC. Amed Hernández, de JC. Y Jean Cub Nájera, de RL.');
  // Estrella
  s = pres.addSlide({ masterName: 'NOCHE', sectionTitle: 'Cierre' });
  badge(s, star, 4.45, 0.6, 1.1);
  s.addText('La Estrella de Belén', { x: 0.6, y: 1.9, w: 8.8, h: 0.8, fontFace: 'Cambria', fontSize: 40, bold: true, color: 'FFFFFF', align: 'center', isTextBox: true });
  s.addText('La que guía el camino', { x: 0.6, y: 2.7, w: 8.8, h: 0.5, fontSize: 20, italic: true, color: MUTED, align: 'center', isTextBox: true });
  s.addText('Zurihe Manzur', { x: 0.6, y: 3.45, w: 8.8, h: 0.7, fontFace: 'Cambria', fontSize: 32, bold: true, color: GOLD, align: 'center', isTextBox: true, objectName: 'revela_nombre' });

  s.addNotes('Y no hay pastorela sin estrella. La que nos puso en este camino, la que creyó que la DJ podía trabajar distinto, y que además usó Harvey todas las semanas desde agosto. La Estrella de Belén es para... Zurihe Manzur.');
  // Cierre
  s = pres.addSlide({ masterName: 'NOCHE', sectionTitle: 'Cierre' });
  s.addText('Feliz Navidad, DJ', { x: 0.6, y: 1.9, w: 8.8, h: 0.9, fontFace: 'Cambria', fontSize: 44, bold: true, color: 'FFFFFF', align: 'center', isTextBox: true });
  s.addText('El nacimiento no está completo. Nos vemos en 2027, con más figuras', { x: 0.6, y: 2.85, w: 8.8, h: 0.5, fontSize: 18, italic: true, color: GOLD, align: 'center', isTextBox: true });
  s.addText('José Antonio Bueno Díaz  |  Gerente Contratos TI & AI', { x: 0.6, y: 4.2, w: 8.8, h: 0.4, fontSize: 12, color: MUTED, align: 'center', isTextBox: true });
  s.addNotes('Y así llegamos a Belén. Hace un año empezamos este camino sin saber bien a dónde nos llevaba. Hubo Luzbeles, hubo semanas pesadas, y hubo quien nos guió. Hoy, lo que tomaba días toma minutos, y eso lo hicieron ustedes. Pero un nacimiento nunca está completo: cada año se le agregan figuras. En 2027 quiero ver más pastores, más alquimistas, más peregrinos... y a cada uno de ustedes en el nacimiento. Gracias por caminar juntos. Feliz Navidad, DJ.');
  await pres.writeFile({ fileName: 'Premios_Harvey_DJ_2026.pptx' });
  await applyTheme('Premios_Harvey_DJ_2026.pptx', THEME);
})();
