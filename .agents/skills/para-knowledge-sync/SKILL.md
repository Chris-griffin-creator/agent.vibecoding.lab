---
name: para-knowledge-sync
description: >-
  用于将 Agent & Vibecoding 学习过程中的碎片知识按 PARA 方法归类沉淀到 Obsidian 仓库
  (D:\DL-workplace\DL_note\To Agent)，并执行每日 22:00 轻量总结（需满足当日 >= 2 轮有效对话门槛）
  与每周日 08:00 深度知识图谱周报（含 3 道回顾自测题）。
---

# PARA Knowledge Sync — Obsidian 知识沉淀与定时复盘工作流

## 仓库与目录映射

- **Obsidian 仓库根目录**：`D:\DL-workplace\DL_note`（Vault ID：`02004320ca719207`）
- **PARA 根目录**：`D:\DL-workplace\DL_note\To Agent`
  - `00_Inbox\Agent学习碎片收件箱.md`：碎片速记入口
  - `01_Projects\Agent-Vibecoding-Lab\项目总览.md`：当前实战项目与实验索引
  - `02_Areas\Antigravity工程.md`：长期领域主控页（MOC + 掌握度看板）
  - `02_Areas\Agent学习复盘\每日复盘\YYYY-MM-DD-日结.md`：每日轻量复盘
  - `02_Areas\Agent学习复盘\周报\YYYY-Www-周报.md`：每周深度周报
  - `02_Areas\Agent学习复盘\Agent知识图谱.canvas`：Obsidian Canvas 可视化知识图谱
  - `03_resources\Agent知识卡片\<主题>.md`：可复用的原子知识卡片
  - `03_resources\Glossary\`：新术语补充
  - `03_resources\Prompt\`：可复用 Prompt / 规则模板
  - `99_Archive\Agent学习归档\YYYY-MM-已消化碎片.md`：已整理清空的碎片归档
- **本地实验工作区**：`C:\Users\a\.gemini\antigravity\scratch\agent-vibecoding-lab`
  - `learning-tracker.md`：本地学习进度与轮次追踪
  - `labs/`：实操代码目录

> **写作规范**：生成所有 Obsidian `.md` 笔记前遵循 `obsidian-markdown` 技能（包含 YAML frontmatter `title/date/tags/para/mastery`、`[[双链]]`、Callouts）；生成或更新 `.canvas` 文件时严格遵循 `json-canvas` 技能并校验 JSON 合法性（中文节点宽度按 1.5x 留足空间）。

---

## 模式 A：随时“记一下”碎片速记

当用户发“记一下：xxx”或学完一个小知识点时：
1. 追加到 `00_Inbox\Agent学习碎片收件箱.md` 的 `## 待整理碎片` 下方，格式：
   `- [ ] [YYYY-MM-DD HH:mm] #待归类 <核心内容>（来源：对话/实验；掌握度：🟢/🟡/🔴）`
2. 同步在本地 `learning-tracker.md` 的「近期学习日志」中记录一条简短条目。

---

## 模式 B：每日 22:00 轻量总结（硬门槛：当日 >= 2 轮有效学习对话）

执行前必须先做 **门槛判定**：

1. **检查当日学习活跃度**：
   - 读取 `C:\Users\a\.gemini\antigravity\scratch\agent-vibecoding-lab\learning-tracker.md` 中当日（`YYYY-MM-DD`）的记录；
   - 读取 `D:\DL-workplace\DL_note\To Agent\00_Inbox\Agent学习碎片收件箱.md` 中当日新增的碎片条目；
   - 检查 `C:\Users\a\.gemini\antigravity\scratch\agent-vibecoding-lab\labs\` 当日是否有新建或修改的实验文件；
   - 如有可读取的当日专属学习对话记录（通过 Conversations API 定位带 `agent-learning` 标签的对话或读取其当日 transcript），统计当日用户实际发出的学习轮次。
2. **硬门槛判断**：
   - 如果 **当日有效学习对话轮次 < 2** 且 **当日没有至少 2 条有实质内容的新碎片/新实验** → **直接跳过！**
   - 跳过时：**不要创建空白日结文件**，不要改动 Obsidian 笔记，仅在自动化运行对话中输出一句简短日志：`YYYY-MM-DD 今日学习记录不足 2 轮，已按规则静默跳过。`
3. **达标时执行归档与日结**：
   - **提炼与分类（PARA）**：
     - 独立、可复用的概念/代码逻辑/踩坑 → 在 `03_resources\Agent知识卡片\` 创建或更新原子卡片（带 YAML frontmatter、`[[双链]]`、关键代码逻辑摘要）。
     - 新术语 → 补充到 `03_resources\Glossary\`；好用的 Prompt/工作流模板 → 补充到 `03_resources\Prompt\`。
     - 实战项目进展 → 更新 `01_Projects\Agent-Vibecoding-Lab\项目总览.md`。
   - **生成当日轻量日结**：写入 `02_Areas\Agent学习复盘\每日复盘\YYYY-MM-DD-日结.md`，结构包含：
     - 今日核心收获（3~5 条精炼要点）
     - 代码背后的关键逻辑（用大白话+小流程图/要点总结）
     - 今日踩坑与避坑法则
     - 掌握度更新（🟢 / 🟡 / 🔴）与明日 10 分钟微行动建议
     - 关联双链（链接到新建/更新的 `[[原子卡片]]`）
   - **清空已消化碎片**：将 `00_Inbox\Agent学习碎片收件箱.md` 中已归类的条目标记移入 `99_Archive\Agent学习归档\YYYY-MM-已消化碎片.md`，保持 Inbox 清爽。
   - **更新主控页**：在 `02_Areas\Antigravity工程.md` 的「近期复盘」列表追加当日日结双链。

---

## 模式 C：每周日 08:00 深度知识图谱周报（含 3 道自测题）

1. **汇总范围**：回看过去 7 天内的全部每日复盘（`02_Areas\Agent学习复盘\每日复盘\`）、新增/修改的原子卡片（`03_resources\Agent知识卡片\`）、未归类碎片（`00_Inbox\Agent学习碎片收件箱.md`）、本地 `learning-tracker.md` 与 `labs/` 实验代码。
2. **若整周完全无任何新内容**：简短输出本周无新学习记录，给出 1 个下周 15 分钟重启微实验建议，不强行编造进度。
3. **若有本周学习记录，产出 3 项交付物**：
   - **① 周报笔记**（`02_Areas\Agent学习复盘\周报\YYYY-Www-周报.md`）：
     - 本周学习脉络总览（双主线进度 + Mermaid 知识关联图）
     - 本周高价值知识卡片索引（`[[双链]]` 表格 + 一句话核心原理）
     - 掌握度雷达（🟢已稳固 / 🟡需巩固 / 🔴易错点清单）
     - **3 道周日回顾自测题**（固定结构：① 概念类比与辨析题、② 读代码猜结果/找 Bug 题、③ 真实 Agent 场景设计题；每道题用 Obsidian 折叠 Callout `> [!success]- 点击查看参考解析` 隐藏答案，方便主动回忆自测！）
     - 下周聚焦建议（1 个工具用法 + 1 个底层原理实验）
   - **② 更新 Obsidian 可视化知识图谱**：更新 `02_Areas\Agent学习复盘\Agent知识图谱.canvas`，将本周新沉淀的知识卡片节点按主题分组接入图谱并连线（必须校验 JSON 合法且节点不重叠）。
   - **③ 更新主控页**：同步最新掌握度与本周周报双链至 `02_Areas\Antigravity工程.md`。
