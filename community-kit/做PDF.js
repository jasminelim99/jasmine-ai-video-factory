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
  ['1_先看这里', 'README.md'], ['2_安装指南', '安装指南.md'], ['3_每个部分要装什么', '每个部分要装什么.md'],
  ['4_技能_写文案', 'skills/copy-in-my-style/SKILL.md', '写文案'],
  ['5_技能_轮播图设计', 'skills/carousel-designer/SKILL.md', '轮播图设计'],
  ['6_技能_生意poster', 'skills/business-poster/SKILL.md', '生意 poster'],
  ['7_技能_剪影片', 'skills/video-in-my-style/SKILL.md', '剪影片', true],
  ['8_表格_我的品牌资料', 'templates/我的品牌资料.md'], ['9_表格_我的文案风格', 'templates/我的文案风格.md'],
  ['10_表格_我的剪辑风格', 'templates/我的剪辑风格.md'],
  ['11_公式_文案8步', 'formulas/文案8步公式.md'], ['12_公式_3种Reels', 'formulas/影片公式.md'],
];
(async () => {
  const browser = await chromium.launch(); const page = await browser.newPage();
  for (const [name, rel, skillTitle, desktop] of docs) {
    const md = fs.readFileSync(path.join(kit, rel), 'utf8');
    let body;
    if (skillTitle) {
      const how = desktop
        ? `<p><b>这个技能要用 Claude 电脑版（Code）。</b>把这份 PDF 拖进 Code 的对话，跟它讲：<b>Install this skill for me</b>（帮我装这个 skill）。装好后关掉 Claude 再打开。</p>`
        : `<p><b>怎样用：</b>把下面虚线框里的字<b>全部复制</b>（从「复制这里开始」到「复制到这里结束」），贴进 Claude Project 的 <b>Instructions</b>，按 Save。</p><p>用 Claude 电脑版的话，也可以把这份 PDF 拖进 Code，跟它讲：<b>Install this skill for me</b>。</p>`;
      body = `<h1>技能：${skillTitle}</h1><div class="how">${how}</div>
        <div class="mark">✂ 复制这里开始</div><div class="copy">${esc(md.trim())}</div><div class="mark">✂ 复制到这里结束</div>`;
    } else body = marked.parse(md);
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><base href="file://${path.resolve(kit)}/"><style>${css}</style></head><body>${body}<div class="foot">Jasmine AI 工具包 · @jasminelim_99</div></body></html>`;
    const f = path.join(out, name + '.html'); fs.writeFileSync(f, html);
    await page.goto('file://' + f); await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(out, name + '.pdf'), format: 'A4', printBackground: true, margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' } });
    fs.unlinkSync(f); console.log(name);
  }
  await browser.close();
})();
