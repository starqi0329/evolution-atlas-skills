# evolution-atlas-skills

支持联网调研，把任意适合以「时间 + 阶段」这种演进方式展现的主题生成交互式进化链的 Skill。

把任意「按时间演进 + 能力阶段升级」的主题，变成一张可交互的进化谱系图。

这是一个 WorkBuddy 用户级 Skill。给它一个主题（AI 模型、编程语言、技术栈、产品史……），它会完成联网调研、数据归一，并生成单文件 HTML 谱系图；也可以往已有谱系图里追加新节点，而不改动任何现有内容。

## 它能做什么

- **双轴布局**：横向 = 时间，纵向 = 4 个能力阶段分带，一眼看出进化方向
- **传承箭头**：SVG 贝塞尔曲线表示「谁影响了谁」，支持多对多交汇
- **悬停高亮**：鼠标移到节点上，相关连线高亮、其余淡出
- **点击详情**：右侧抽屉展示进化动因、核心能力、前驱/后继（可点击跳转）、开源地址、论文、教程视频
- **筛选与搜索**：按阶段 / 地区 / 仅开源过滤，支持关键词搜索
- **画布操作**：拖拽平移、缩放、适应宽度、顶部介绍区一键折叠
- **数据面板**：内置 JSON 编辑器，可直接改数据、导入导出，无需碰代码

输出是**单个 HTML 文件**，无 CDN、无构建步骤，双击即可离线打开。

## 安装

```bash
git clone <你的仓库地址> ~/.workbuddy/skills/evolution-atlas
```

也可以把仓库内容放到 `~/.workbuddy/skills/evolution-atlas/`，重启会话后生效。

## 使用

在 WorkBuddy 里直接说：

- 「调研 XX 领域的主流模型，做一张进化谱系图」
- 「给这张谱系图加个新模型 XX」
- 「把悬停高亮去掉 / 把介绍区改成可收起」

第一次使用时，它会先跟你确认四阶段名称、时间起点和交互方式，再开始调研和渲染。

## 目录结构

```
evolution-atlas/
├── SKILL.md                  # 工作流：定 schema → 调研 → 渲染 → 校验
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
