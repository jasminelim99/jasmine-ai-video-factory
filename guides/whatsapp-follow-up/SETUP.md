# WhatsApp 回头客 follow up：设置步骤

目标：Claude 看你的客人名单，找出该 follow up 的人，用你的语气写好讯息，**打进 WhatsApp 对话框，不按发送**。你自己看过再发。

参考：IG huicychua 的 Story（2026-12-25 Jasmine 录屏）。她用 Claude 桌面 app + 「second brain」资料夹 + WhatsApp Web。

> 菜单名称会随版本更新而改变。如果找不到某个按钮，跟着意思找最接近的。

---

## 需要准备
- 💻 电脑（Windows 或 Mac）。iPad 不行。
- Claude 付费 plan（Pro 或以上）。Claude in Chrome 和桌面 app 的资料夹功能需要付费 plan，以设置页显示为准。
- Google Chrome
- 手机上的 WhatsApp（用来扫 QR code 登入 WhatsApp Web）

---

## 第 1 步：安装 Claude 桌面 app
1. 打开 https://claude.ai/download ，下载 Windows 或 Mac 版。
2. 安装，用你平时的 Claude 帐号登入。

## 第 2 步：建立你的「second brain」资料夹
1. 在电脑上建一个资料夹，例如：`文件 / Jasmine-Second-Brain`
2. 把 `second-brain-template/` 里的 4 个文件放进去：
   - `CLAUDE.md`：给 Claude 的规则和步骤（它每次都会先读）
   - `客人名单.csv`：客人资料（用 Excel 或 Google Sheets 打开、编辑，存回 CSV）
   - `产品.md`：卖什么、价格、配套
   - `我的语气.md`：你讲话的方式、讯息例子
3. 先用示范资料（Melle 蛋糕店，假客人）测试。真的用之前，换成真客人。

## 第 3 步：让 Claude 打开这个资料夹
1. 打开 Claude 桌面 app。
2. 选在资料夹里工作的模式（例如 Cowork / 选择资料夹），选 `Jasmine-Second-Brain`。
3. 问它：「读一下这个资料夹，告诉我你知道什么。」它应该讲得出你的产品、客人人数和 follow up 规则。

## 第 4 步：安装 Claude in Chrome
1. 在 Chrome 打开 Chrome Web Store，搜寻「Claude」，安装 Anthropic 的 Claude 扩展。
2. 登入同一个 Claude 帐号。
3. 在 Claude 桌面 app 的设定里，确认它可以使用 Chrome（连接 / 允许浏览器）。

## 第 5 步：登入 WhatsApp Web
1. 在 Chrome 打开 https://web.whatsapp.com
2. 手机 WhatsApp → 设定 → 已连接的装置 (Linked devices) → 连接装置 → 扫电脑上的 QR code。
3. 保持这个分页开着。

## 第 6 步：第一次测试（只用 1 个人）
1. 在 `客人名单.csv` 放一个测试对象：**你自己的另一个号码，或家人**（先问过他）。
2. 跟 Claude 说：「照 CLAUDE.md 做今天的 follow up，只做名单第 1 个人。」
3. 检查 3 件事：
   - 它先给你看名单，等你 OK 才开始 ✅
   - 讯息打进了对的人的对话框 ✅
   - **没有发出去** ✅
4. 你自己看过、改好，再按发送。

## 第 7 步：每周例行（大约 10 分钟）
1. 更新 `客人名单.csv`（新客人、新订单）。
2. 跟 Claude 说：「做这星期的 follow up。」
3. 看它给的名单 → OK → 它打草稿 → 你一个一个看、改、发。
4. 它会存一份 `follow-up-日期.md`，记录这次 follow up 了谁。

---

## ⚠️ 安全规则（一定要遵守）
1. **只打草稿，永远不自动发送。** 一般 WhatsApp 帐号不允许自动群发，会被封号。
2. **一次不要太多**：一天最多大约 20 个，而且只发给跟你聊过、买过的客人。
3. 客人说「不用了 / 不要再发」→ 在名单的「不要联系」写「是」，以后跳过。
4. 客人资料是隐私：资料夹只放需要的栏位，不要放 IC、地址等。
5. WhatsApp Web 只在你自己的电脑登入；用完可以在手机「已连接的装置」登出。

## 常见问题
- **Claude 按了 Enter 把讯息发出去？** 在 WhatsApp，Enter = 发送。`CLAUDE.md` 已经叫它写成一段、不按 Enter。第一次一定要用测试对象试。
- **找不到客人对话？** 名单里的号码要跟 WhatsApp 里的一样（含 60 开头）。
- **语气不像你？** 在 `我的语气.md` 多放几条你真的发过的讯息。
