---
name: business-poster
description: Make a single business poster (services, offer, referral, promo, festival) in the user's brand colours, 1080x1350 PNG. Not for carousels.
---

# 生意 poster

单张 poster，不是轮播图。

## 输出
- PNG，1080×1350，2 倍清晰度（2160×2700）
- 做法：写成单页 HTML，用 Playwright 截图；字体放在本地（例如 npm `@fontsource/manrope`、Noto Sans SC）
- 交出前打开 PNG 检查：没有裁到、重叠、错字

## 颜色
读 `我的品牌资料.md` 的「视觉」。没填就问用户品牌主色和点缀色；还是没有，用默认：
- 主色 #0f2347（文字、主推卡片、按钮）
- 点缀色 #f5c451（线条、标签、深底上的大数字）
- 浅底上的点缀文字 #b58105
- 底色 #faf9f6，次文字 #4a5568，边框 #e6e2d8

## 版型（由上到下，置中）
1. 品牌头：品牌名（后半段用点缀色）、72px 短线、一行小字服务（字距宽）
2. 大标题（粗，54–76px）+ 一行副标题
3. 2–3 张圆角卡片（24px），白底细边框；主推那张用主色底、点缀色框
4. 好处或价钱用大字，清单要短
5. 条款小框（有条件才放）
6. 底部圆角 CTA 按钮，例如「WhatsApp 我免费咨询 →」

边距约上 56px、左右 48px。简洁、干净，点缀色要够亮。

## 内容规矩
- 价钱、优惠、条款只用用户确认过的；不确定就问，不要编
- 有条件的优惠（付清才算、名额、有效期）一定写在 poster 上
- 用户给了 WhatsApp 号码就放进 CTA；没给就提醒一次
- 用户改了什么，同一次回复里记进 `我的品牌资料.md`
