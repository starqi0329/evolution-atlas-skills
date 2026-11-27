# evolution-atlas-skills

支持联网调研，把任意适合以「时间 + 阶段」这种演进方式展现的主题生成交互式进化链的 Skill。

它输出一个**单文件 HTML 谱系图**：横向是时间，纵向是能力阶段分带，带传承箭头、悬停连线高亮、点击详情、筛选搜索、画布拖拽、数据在线编辑。无 CDN、无构建步骤，双击即可离线打开。

采用通用的 [Agent Skills](https://agentskills.io/) 格式（`SKILL.md` + YAML frontmatter），同一份内容可在多个 AI Agent 中使用。

## 支持的 Agent

| Agent | 全局 skill 目录 | 安装后触发方式 |
|---|---|---|
| WorkBuddy | `~/.workbuddy/skills/evolution-atlas` | 对话中直接描述需求 |
| Claude Code | `~/.claude/skills/evolution-atlas` | 对话中直接描述需求 |
| Cursor | `~/.cursor/skills/evolution-atlas` | `/evolution-atlas` 或 `@evolution-atlas` |
| OpenAI Codex | `~/.codex/skills/evolution-atlas` | 对话中直接描述需求 |
| GitHub Copilot | `~/.copilot/skills/evolution-atlas` | 对话中直接描述需求 |
| OpenClaw | `~/.openclaw/skills/evolution-atlas` | 对话中直接描述需求 |

Cursor / Claude / Codex 也支持项目级安装：把 skill 放进项目的 `.cursor/skills/`、`.claude/skills/`、`.agents/skills/` 即可随仓库共享。

## 安装

### 方式一：一键安装脚本（推荐）

```bash
python install.py                 # 安装到所有已检测到的 agent
python install.py claude cursor   # 只装到指定 agent
python install.py --list          # 列出所有可用目标
python install.py --uninstall     # 从所有 agent 卸载
```

脚本会自动识别本机存在的 agent 目录，跳过已安装的副本，不会覆盖你的改动。

### 方式二：手动 clone

```bash
# 以 Claude Code 为例
git clone https://github.com/starqi0329/evolution-atlas-skills.git ~/.claude/skills/evolution-atlas
```

把路径换成上表中对应 agent 的目录即可。注意 clone 下来的是仓库根目录，skill 文件（`SKILL.md`、`references/`、`assets/`）就在根目录，所以目标目录名用 `evolution-atlas`。

## 使用

直接对 Agent 说：

- 「调研 XX 领域的主流模型，做一张进化谱系图」
- 「给这张谱系图加个新模型 XX」
- 「把悬停高亮去掉 / 把介绍区改成可收起」

第一次使用时，它会先跟你确认四阶段名称、时间起点和交互方式，再开始调研和渲染。

## 目录结构

```
evolution-atlas-skills/
├── SKILL.md                  # 工作流：定 schema → 调研 → 渲染 → 校验（通用入口）
├── README.md                 # 本文档
├── install.py                # 跨平台一键安装/卸载脚本
├── references/
│   └── data-schema.md        # 字段规范、阶段设计原则、调研提示词模板
└── assets/
    └── atlas-template.html   # 完整可运行的 HTML 模板（含全部交互）
```

## 数据格式

所有实体归一成同一结构，新增节点只需往 `MODELS` 数组里追加一个对象：

```js
{
  id: "unique_lower_snake_case",  // 唯一标识，parents 用它引用
  name: "Display Name",
  org: "Organization",
  date: "YYYY-MM",                // 决定横向位置
  category: "stage1|stage2|stage3|stage4",  // 决定纵向分带
  parents: ["predecessor_id"],    // 传承关系，画箭头用；根节点为 []
  why: "它为什么出现，解决了什么痛点",
  core: "进化后的核心能力",
  openSource: true,
  repo: "URL 或空字符串",
  paper: "URL 或空字符串",
  videos: [{title, url, up, desc}], // 可选：教程视频
  region: "cn|global"              // 可选：需要地区筛选时所有节点都要有
}
```

详细字段规则和调研规范见 `references/data-schema.md`。

## 通用化设计

- **入口通用**：`SKILL.md` 遵循 Agent Skills 标准 frontmatter（`name` + `description`），不含任何单一 Agent 的专有工具调用。
- **资产通用**：`references/` 和 `assets/` 是纯 Markdown 与 HTML，任何 Agent 读取后都能执行。
- **渲染通用**：产物是单个自包含 HTML，不依赖任何平台能力。
- **安装通用**：`install.py` 使用 Python 标准库，Windows / macOS / Linux 均可运行。
