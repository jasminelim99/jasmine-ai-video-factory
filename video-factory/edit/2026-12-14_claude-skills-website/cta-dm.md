# CTA DM: reply to people who comment "Skills"

Send it as 3 messages, so each one is short enough to copy and paste in IG DMs.

The skill sources were checked on 2026-12-14 against `jasminelim99/jasmine-ai-solutions/.claude/skills/`. Six of the seven files are byte-identical to upstream; ui-ux-pro-max is a different version of the same skill. None of the source folders contains a symlink.

---

## Message 1: thank you + list + steps

谢谢你的关注和留言 🙌
这是我做网站用的 7 个 Claude Skills：

1. design-taste-frontend：提升整体设计品味，避免模板感
2. gpt-taste：版面变化和页面结构（要点名才会启动）
3. impeccable：检查和打磨界面细节
4. frontend-design：定视觉风格、字体和配色
5. landing-page-design：首页结构和 CTA 按钮怎么放
6. responsive-design：手机、平板、电脑都好看
7. ui-ux-pro-max：UI/UX 设计规则和检查

怎么用（3 步）：
① 先订阅 Claude Pro，然后打开 Claude Code，新建一个空文件夹放你的网站
② 把下一则的「安装指令」整段贴给 Claude，它会自己把 7 个 Skills 装好
③ 再把第三则的「网站 Prompt」填好你的资料，贴给 Claude，它就会开始帮你做网站

---

## Message 2: install prompt (paste into Claude Code)

请帮我把下面 7 个 Claude Skills 安装到这个项目的 .claude/skills/ 文件夹。每个 skill 放一个子文件夹，用前面的名字命名，并且复制整个文件夹里的所有文件（不只是 SKILL.md）：

1. design-taste-frontend → github.com/leonxlnx/taste-skill 的 skills/taste-skill
2. gpt-taste → github.com/Leonxlnx/taste-skill-classics 的 skills/gpt-tasteskill
3. impeccable → github.com/pbakaus/impeccable 的 .claude/skills/impeccable
4. frontend-design → github.com/anthropics/skills 的 skills/frontend-design
5. landing-page-design → github.com/inference-sh/skills 的 guides/design/landing-page-design
6. responsive-design → github.com/wshobson/agents 的 plugins/ui-design/skills/responsive-design
7. ui-ux-pro-max → github.com/nextlevelbuilder/ui-ux-pro-max-skill 的 .claude/skills/ui-ux-pro-max

装好后列出 7 个 skill 的名字，确认都能用。

---

## Message 3: website prompt (fill in, then paste into Claude Code)

请用 design-taste-frontend、gpt-taste、impeccable、frontend-design、landing-page-design、responsive-design 和 ui-ux-pro-max 这 7 个 skills，帮我做一个专业的商业网站。

我的资料：
- 品牌名称：
- 我是做什么的（一句话）：
- 我的客户是谁：
- 我提供的服务（3–5 项）：
- 我和别人不一样的地方：
- 联系方式（WhatsApp / Email / IG）：
- 喜欢的颜色或风格（可留空）：
- 网站语言：中文 / 英文 / 双语

网站要有：
1. 首页：一句清楚的大标题、简短说明、主要按钮（例如「预约咨询」）
2. 服务介绍：每项服务能帮客户解决什么问题
3. 合作流程：从联系到完成，分 3–4 步
4. 关于我：我的故事，留照片位置
5. 常见问题（FAQ）
6. 联系区：WhatsApp 按钮和联系表格

要求：
- 先给我 2–3 个设计方向让我选，再开始做
- 不要模板感，配色和字体要有自己的风格
- 手机、平板、电脑都要好看
- 我没给的资料不要乱编（例如客户评价、数字），先留位置让我补
- 做好后在本地打开给我预览，并告诉我怎么上线
