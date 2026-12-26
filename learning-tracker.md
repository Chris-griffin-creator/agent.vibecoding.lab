# Agent & Vibecoding 学习进度与掌握度追踪表

> **定位**：本地实时追踪表，与 Obsidian 仓库 `D:\DL-workplace\DL_note\To Agent` 双向联动。
> **专属学习主对话 ID**：`5bd720b9-7cf9-4f40-a096-f8f53af1c454`（🤖 Agent & Vibecoding 实操实验室）
> **掌握度图例**：`⚪ 未开始` | `🔴 待重练` | `🟡 模糊/需巩固` | `🟢 已掌握`

---

## 一、双主线学习地图

### 主线 A：驾驭 Agent 工具（Antigravity & Vibecoding 工程化）

| 编号 | 主题 | 核心理解点 | 掌握度 | 对应实验 / 卡片 |
| :--- | :--- | :--- | :--- | :--- |
| A01 | Rules (`GEMINI.md`) 与上下文分层 | 为什么规则要分层、预算与自动发现机制 | 🟡 | 本工作区 `GEMINI.md` |
| A02 | Skills 按需渐进披露 | 为什么不用把所有手册塞进系统提示词 | ⚪ | `.agents/skills/` |
| A03 | Subagents 与任务隔离 | 何时拆分子代理、上下文隔离的好处 | ⚪ | 待开启 |
| A04 | MCP 与外部工具连接 | Agent 如何通过标准协议调用外部世界 | ⚪ | 待开启 |
| A05 | Automations 定时自动化与权限边界 | Cron、对话复用、最小权限授权 | 🟡 | 双定时复盘任务 |
| A06 | Generative UI 与交互式可视化 | 如何让代码与数据流变成可操作界面 | ⚪ | 待开启 |
| A07 | 高效 Vibecoding 拆解与纠偏 | Plan → 最小闭环 → 读懂差异 → 验收 | ⚪ | 待开启 |

### 主线 B：拆解与手写 Agent 底层原理（Python + HTML/JS 双修）

| 编号 | 主题 | 核心理解点 | 掌握度 | 对应实验 / 卡片 |
| :--- | :--- | :--- | :--- | :--- |
| B00 | ReAct 核心循环（破冰实验） | 思考 → 调工具 → 观察 → 终止条件的本质 | 🟢 | `labs/00-hello-agent-loop/` |
| B01 | LLM API 与消息数组结构 | `system / user / assistant / tool` 角色流转 | ⚪ | 待开启 |
| B02 | Tool Calling（函数调用）底层协议 | JSON Schema 约束 + 工具路由分发器 | ⚪ | 待开启 |
| B03 | 短期记忆与上下文压缩 | 滑动窗口、摘要压缩、Token 预算控制 | ⚪ | 待开启 |
| B04 | RAG 检索增强最小原型 | 切块、向量相似度、召回拼接提示词 | ⚪ | 待开启 |
| B05 | Multi-Agent 协作模式 | 路由分发、审查循环、共享状态管理 | ⚪ | 待开启 |

---

## 二、近期学习日志（供每日 22:00 定时任务校验轮次与内容）

<!-- 格式：- [YYYY-MM-DD] 对话轮次: N | 主题: xxx | 实验: xxx | 关键收获: xxx -->
- [2026-12-26] 对话轮次: 0（初始化） | 主题: 搭建学习工作区、Obsidian PARA 联动与破冰实验 `labs/00-hello-agent-loop` | 状态: 已就绪，等待开启第 1 课
- [2026-12-26] 对话轮次: 3 | 主题: Lab 00 ReAct 与 `scratchpad.append()` 原理 + Google Drive 临时笔记导入 | 实验: `labs/00-hello-agent-loop` | 关键收获: 分清 `print` / `append` / `write_text` 区别；打通 `gdrive` 插件并将前置笔记沉淀为 Obsidian `文件-000.md`
- [2026-12-26] 对话轮次: 5 | 主题: AI 时代 Git & GitHub 体系梳理（B站 BV14TUozyEh8）+ Google Calendar 复盘提醒打通 | 实验: 知识体系梳理与互动可视化 | 关键收获: 沉淀 [[AI时代Git与GitHub实战]]，打通 Git 四区流转、分支、`git worktree` 与多 Agent 并发隔离的关系
