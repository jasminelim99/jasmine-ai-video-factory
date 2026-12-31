// Build the community kit PDFs (needs: npm i marked@12; Playwright; @fontsource/noto-sans-sc).
// Usage: node 做PDF.js KIT_DIR OUT_DIR FONT_PACKAGE_DIR
const fs = require('fs'), path = require('path');
const { marked } = require('marked');
const { chromium } = require('playwright');
const [kit, out, fontDir] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const css = `
@import url("file://${fontDir}/400.css"); @import url("file://${fontDir}/700.css");
@page { size: A4; margin: 18mm 16mm; }
body { font-family: 'Noto Sans SC', sans-serif; color:#1F1D1A; font-size: 11.5pt; line-height: 1.7; }
h1 { font-size: 22pt; margin: 0 0 6mm; padding-bottom: 3mm; border-bottom: 2px solid #B4643C; }
h2 { font-size: 15pt; margin-top: 8mm; } h3 { font-size: 12.5pt; margin-top: 6mm; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 10pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #CFC7BA; padding: 2mm 2.5mm; vertical-align: top; text-align: left; }
th { background: #EDE6DA; }
code { background:#F5F1EA; padding: 0 1mm; border-radius: 2px; font-family: 'Noto Sans SC', monospace; }
pre { background:#F5F1EA; padding: 3mm; border-radius: 2mm; white-space: pre-wrap; word-break: break-word; font-family: 'Noto Sans SC', monospace; font-size: 10pt; }
pre code { background: none; padding: 0; }
td code { word-break: break-all; font-size: 8.5pt; }
th:first-child, td:first-child { white-space: nowrap; }
img { border: 1px solid #CFC7BA; border-radius: 6px; margin: 2mm 0; page-break-inside: avoid; }
a { color: #B4643C; text-decoration: underline; }
blockquote { margin: 3mm 0; padding: 2mm 4mm; border-left: 3px solid #B4643C; background:#F5F1EA; }
.how { background:#EDE6DA; padding: 4mm 5mm; border-radius: 2mm; margin-bottom: 5mm; }
.mark { color:#B4643C; font-weight:700; text-align:center; margin: 4mm 0 2mm; }
.copy { white-space: pre-wrap; font-size: 10pt; line-height: 1.6; border: 1.5px dashed #B4643C; padding: 4mm; border-radius: 2mm; }
.foot { color:#6B655C; font-size: 9pt; margin-top: 8mm; }
`;
const docs = [
  ['1_安装指南', '安装指南.md'], ['2_每个部分要装什么', '每个部分要装什么.md'], ['3_我的技能包', 'PACK'], ['4_常见问题', '常见问题.md'], ['5_进阶_云端设定', '云端设定.md'],
];
const pack = {
  intro: `# 我的技能包\n\n**这一份主要是给 Claude 读的。** 你不用看懂，跟着「1 安装指南」第 5 步，把它拖进 Claude 就好。\n\n**只用网页版的人：** 开 New project 的时候，把这份 PDF 拖进 Context 就好（看「1 安装指南」最后一段）。\n\n里面有：4 个技能、3 份风格表格、2 份公式。`,
  skills: [['skills/copy-in-my-style/SKILL.md','写文案'],['skills/carousel-designer/SKILL.md','轮播图设计'],['skills/business-poster/SKILL.md','生意 poster'],['skills/video-in-my-style/SKILL.md','剪影片（只能电脑版）']],
  rest: ['templates/我的品牌资料.md','templates/我的文案风格.md','templates/我的剪辑风格.md','formulas/文案8步公式.md','formulas/影片公式.md'],
};
(async () => {
  const browser = await chromium.launch(); const page = await browser.newPage();
  for (const [name, rel] of docs) {
    let body;
    if (rel === 'PACK') {
      const parts = [marked.parse(pack.intro)];
      for (const [f, t] of pack.skills) {
        const md = fs.readFileSync(path.join(kit, f), 'utf8');
        parts.push(`<h2 style="page-break-before:always">技能：${t}</h2><div class="mark">✂ 复制这里开始</div><div class="copy">${esc(md.trim())}</div><div class="mark">✂ 复制到这里结束</div>`);
      }
      for (const f of pack.rest) parts.push(`<div style="page-break-before:always"></div>` + marked.parse(fs.readFileSync(path.join(kit, f), 'utf8')));
      body = parts.join('\n');
    } else body = marked.parse(fs.readFileSync(path.join(kit, rel), 'utf8'));
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><base href="file://${path.resolve(kit)}/"><style>${css}</style></head><body>${body}<div class="foot">Jasmine AI 工具包 · @jasminelim_99</div></body></html>`;
    const f = path.join(out, name + '.html'); fs.writeFileSync(f, html);
    await page.goto('file://' + f); await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(out, name + '.pdf'), format: 'A4', printBackground: true, margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' } });
    fs.unlinkSync(f); console.log(name);
  }
  await browser.close();
})();
