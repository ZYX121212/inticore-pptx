# inticore-pptx

[English](README.md) | [简体中文](README.zh-CN.md)

[![Validate skill](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml/badge.svg)](https://github.com/ZYX121212/inticore-pptx/actions/workflows/validate-skill.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

将用户确认的完整页面视觉蓝图，或用户提供的幻灯片图片，重建为原生、可编辑的 PowerPoint 文件。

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

仓库遵循开放的 Agent Skills 目录规范。需要安装到其他受支持的 Agent 时，可以修改 `-a codex` 参数。

### Codex 内置 Skill Installer

在 Codex 任务中输入：

```text
$skill-installer install https://github.com/ZYX121212/inticore-pptx/tree/main/skills/inticore-pptx
```

### Codex Plugin Marketplace

将本仓库添加为 Plugin Marketplace，然后安装插件：

```bash
codex plugin marketplace add ZYX121212/inticore-pptx
codex plugin add inticore-pptx@inticore-open-source
```

安装完成后请新建一个 Codex 任务，使新安装的 Skill 被完整加载。

### 手动安装

贡献者仍然可以克隆完整仓库：

```bash
git clone https://github.com/ZYX121212/inticore-pptx.git
```

部分辅助脚本依赖 Pillow。如果当前 Python 环境未提供 Pillow，请运行 `python3 -m pip install Pillow`。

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

该 Skill 需要 Codex 环境提供 Presentations 和 ImageGen 能力。对于像素级任务，只有实际 PPTX 渲染结果达到严格零差异时，才能声明为“100% 像素级还原”；如果受字体或渲染器限制，应报告实际残差，而不是降低验收标准。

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
│       ├── references/
│       └── scripts/
└── examples/
```

## 许可证

MIT
