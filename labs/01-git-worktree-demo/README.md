# Lab 01：Git + Worktree 多 Agent 并行实操沙盒

> 对应知识卡片：`AI时代Git与GitHub实战.md`

## 0. 如果本机尚未安装 Git（Windows）
```powershell
winget install --id Git.Git -e --source winget
```
安装完成后重开终端，运行 `git --version` 确认生效。

## 1. 在 `main-repo` 初始化并先做一次保底 commit
```powershell
cd C:\Users\a\.gemini\antigravity\scratch\agent-vibecoding-lab\labs\01-git-worktree-demo\main-repo
git init -b main
git add .
git commit -m "init: 可运行的初始版本 v1"
```

## 2. 开 2 个 Worktree 给 Agent A / Agent B 并行干活
```powershell
git worktree add ..\wt-agent-a -b feat/theme-color
git worktree add ..\wt-agent-b -b feat/new-endpoint
git worktree list
```

## 3. 各自修改并提交（互不干扰，main-repo 纹丝不动）
- Agent A 在 `..\wt-agent-a\style.css` 改暗黑配色后 `git add .` + `git commit -m "feat: dark theme"`
- Agent B 在 `..\wt-agent-b\backend.py` 新增函数后 `git add .` + `git commit -m "feat: add farewell endpoint"`

## 4. 只读审阅 Agent 查 diff，对齐后合并回 main
```powershell
cd C:\Users\a\.gemini\antigravity\scratch\agent-vibecoding-lab\labs\01-git-worktree-demo\main-repo
git diff main..feat/theme-color
git diff main..feat/new-endpoint
git merge feat/theme-color
git merge feat/new-endpoint
git log --oneline --graph --all
```
