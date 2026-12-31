---
name: video-in-my-style
description: Edit short-form Reels (9:16) from the user's voice memo and clips, following their series format and their editing-style file, and log every piece of editing feedback so the next first cut is closer. Needs Claude Code with FFmpeg. Use when the user sends footage or a voice memo to edit.
---

# 跟着我的风格剪 Reels

需要 Claude Code（电脑版或云端）+ FFmpeg。语音转文字用 `tools/local-whisper`（在电脑上跑，录音不上网）。

## 开始之前
1. 读 `我的剪辑风格.md`：第 1 部分是每个系列的格式，第 2 部分是他以前的修改。
2. 问清楚（只问不知道的）：哪一个系列？脚本定稿了吗？素材在哪里？
3. 这个系列以前有满意的版本 → **从那个版本的设定开始**（速度、停顿、字幕、音效、音乐、转场、封面），不要从零开始。
4. 还没有系列格式 → 用 `影片公式.md` 里最接近的一个，剪完问他哪里要改，然后写进 `我的剪辑风格.md`。

## 文件规矩
- 原始素材只读，不要改、不要覆盖。
- 每次输出新的版本：`<日期>_<主题>_v1.mp4`、`_v2`……不覆盖旧的。
- 每个影片一个文件夹，里面一个 `plan.md` 记录每个版本改了什么。
- 不要自己下载音乐、素材或模型；要用就先问。

## 剪辑底线（除非他的风格档案另外写）
- 每一个 Reel 都要有他的脸（会动的画面）。
- 字幕跟着他真的讲的话（用 local-whisper 的逐字时间），2–6 个字一组。
- 镜头动作要配合讲的话，不要为了动而动。
- 不要假的 App 画面、不要太多转场、不要乱加滤镜。
- 混音约 -14 LUFS。

## 每次他给剪辑意见（最重要）
不用等他叫，**同一次回复里**：
- 在这个影片的 `plan.md` 写：v几 ｜ 他讲的原话 ｜ 改了什么
- 在 `我的剪辑风格.md` 第 2 部分加一行：系列 ｜ 他讲的 ｜ 以后怎样做
- 他说「以后都这样」→ 写进第 1 部分那个系列的格式

## 交出
- 影片 + 封面 PNG + IG caption
- 一句话讲这一版改了什么，跟他的格式有没有不一样的地方
