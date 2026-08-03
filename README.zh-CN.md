# inticore-pptx

[English](README.md) | [简体中文](README.zh-CN.md)

[![Validate skill](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml/badge.svg)](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

将用户确认的完整页面视觉蓝图，或用户提供的幻灯片图片，重建为原生、可编辑的 PowerPoint 文件。

核心工作流不绑定单一 Agent。Codex 保留原生 Presentations 与 ImageGen 路径；Claude Code、WorkBuddy、Cursor、Gemini CLI、OpenCode 等 Agent 可以优先使用宿主能力，缺失时回退到随 Skill 提供的 PptxGenJS 与 LibreOffice 可移植工具链。

inticore-pptx 采用两阶段工作流：

1. 当用户从内容、资料或想法开始时，先生成完整页面的视觉蓝图，供用户确认。
2. 用户确认后，将每一页重新制作成可编辑的 PowerPoint 文字、形状、表格、时间轴、连接线和图表。

只有照片、复杂插画或无法合理使用 PowerPoint 原生对象重建的视觉内容才会保留为图片。所有图片都必须拆分为最小语义单元，使每个素材都可以被独立移动、缩放、替换或删除。最终 PPTX 不会嵌入完整页面截图，也不会用一整条复合插画代替多个独立对象。

## 核心能力

- 图片或截图转原生可编辑 PPTX
- 内容先生成 ImageGen 视觉蓝图，再重建为可编辑 PPTX
- 保留原始文字、数据、标点、单位和信息层级
- 使用 PowerPoint 原生文字、表格、图表、流程图、时间轴、边框和连接线
- 背景色、纸张纹理、渐变、裁图底色和透明边缘匹配
- 图片素材按最小语义单元拆分
- 支持原生曲线、场景背景层和信息对象分层
- 导出后使用真实 PPTX 渲染结果进行检查
- 对像素级还原任务执行逐页严格像素差异比较
- Codex、Claude Code 与腾讯 WorkBuddy 运行时适配层
- PptxGenJS 原生对象生成与 LibreOffice/Poppler 渲染降级路径
- 可上传 SkillHub 或手动导入的确定性 Skill ZIP

## 示例

下面的三页四足具身智能报告由 inticore-pptx 生成。展示图片均为最终 PowerPoint 文件的实际渲染结果，不是被嵌入 PPTX 的整页背景图。

### 01 — 封面

![四足具身智能封面](examples/quadruped-embodied-intelligence/slide-01-cover.png)

### 02 — 七层系统架构

![四足具身智能七层系统架构](examples/quadruped-embodied-intelligence/slide-02-architecture.png)

### 03 — 技术演进

![四足具身智能技术演进](examples/quadruped-embodied-intelligence/slide-03-evolution.png)

[下载原生可编辑 PPTX](examples/quadruped-embodied-intelligence/quadruped-embodied-intelligence-editable.pptx)

在可下载文件中，文字、卡片、时间轴、边框、连接线和标签均为 PowerPoint 原生对象。复杂线稿插画会作为相互独立的最小语义素材保留，不会合并为一整条图片。

## 安装

### 通用 Agent Skills 安装方式（推荐）

无需克隆仓库，直接为 Codex 全局安装：

```bash
npx skills add ZYX121212/inticore-pptx -g -a codex -y
```

安装到其他受支持的 Agent：

```bash
npx skills add ZYX121212/inticore-pptx -g -a claude-code -y
npx skills add ZYX121212/inticore-pptx -g -a cursor -y
npx skills add ZYX121212/inticore-pptx -g -a gemini -y
npx skills add ZYX121212/inticore-pptx -g -a opencode -y
```

使用 `-a '*'` 可以安装到安装器检测到的全部 Agent。

### 腾讯 WorkBuddy

可移植发行包兼容 WorkBuddy 的文件型 Skill 运行时。在腾讯 SkillHub 公共条目审核通过前，可以从 GitHub 导入 Skill 目录，或者下载 `Validate skill` 工作流生成的 ZIP：

```text
https://github.com/ZYX121212/inticore-pptx/tree/main/skills/inticore-pptx
```

SkillHub 上架后的安装命令为：

```bash
skillhub install inticore-pptx --dir ~/.workbuddy/skills/
```

### Codex 内置 Skill Installer

在 Codex 任务中输入：

```text
$skill-installer install https://github.com/ZYX121212/inticore-pptx/tree/main/skills/inticore-pptx
```

### Codex Plugin Marketplace

添加 Inticore 上级插件市场，然后安装其中的 `inticore-pptx`：

```bash
codex plugin marketplace add ZYX121212/inticore
codex plugin add inticore-pptx@inticore
```

安装完成后请新建一个 Codex 任务，使新安装的 Skill 被完整加载。

### 手动安装

贡献者仍然可以克隆完整仓库：

```bash
git clone https://github.com/ZYX121212/inticore-pptx.git
```

辅助脚本的 Python 依赖位于 `skills/inticore-pptx/requirements.txt`；可移植 JavaScript 生成环境使用锁定的 `skills/inticore-pptx/package-lock.json`。

## 使用方法

将图片重建为原生可编辑 PPTX：

```text
使用 $inticore-pptx 将这张截图重建为原生可编辑 PPTX。
```

从内容开始设计，并在确认视觉稿后生成 PPTX：

```text
使用 $inticore-pptx 根据这些内容设计幻灯片。先展示完整页面图片，等我确认后再生成原生可编辑 PPTX。
```

像素级还原：

```text
使用 $inticore-pptx 按原始尺寸重建这张幻灯片，并以实际 PPTX 渲染结果进行逐像素比较。不要把整页图片作为背景。
```

Skill 会在开始生成前检测运行时。优先使用宿主提供的演示文稿和图片能力；缺失时使用文档化的可移植降级路径。对于像素级任务，只有实际 PPTX 渲染结果达到严格零差异时，才能声明为“100% 像素级还原”；如果受字体或渲染器限制，应报告实际残差，而不是降低验收标准。

## 工作流程

```text
用户内容或参考图片
        │
        ├─ 内容起步：生成视觉蓝图 → 用户确认 → 冻结蓝图
        │
        └─ 图片起步：直接将图片作为不可变参考
                              │
                              ▼
                    拆解页面与最小语义素材
                              │
                              ▼
                    使用 PowerPoint 原生对象重建
                              │
                              ▼
                    导出 PPTX 并实际渲染
                              │
                              ▼
                    逐页检查、像素比对与修正
```

## 仓库结构

```text
inticore-pptx/
├── .codex-plugin/plugin.json
├── .agents/plugins/marketplace.json
├── skills/
│   └── inticore-pptx/
│       ├── SKILL.md
│       ├── agents/
│       ├── package.json
│       ├── references/
│       └── scripts/
└── examples/
```

## 许可证

MIT
