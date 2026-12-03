# Project Maintainer · 项目维护者

**Start clean. Stay organized. Resume anywhere.**

从整洁的项目开始，持续保持秩序，在任何会话中接续工作。

一个面向 AI Agent 驱动的软件开发、科研和自动化项目的可复用 Skill，帮助项目长期保持整洁、可理解、可接续。

[English](README.md) · [版本记录](CHANGELOG.md)

## 为什么做这个 Skill？

AI 可以很快创建代码、实验结果和交付文件，但项目不断推进时，重要决策可能散落在不同聊天中，文件也可能堆积在多个目录里。新会话接手时，用户往往还要重新解释一遍。

Project Maintainer 希望让项目自身保存必要的知识，并在日常工作中持续维护文件结构。

- 根据真实需求建立目录，不强制套用统一模板。
- 及时记录重要决策、约束、研究发现和下一步，即使没有代码修改。
- 新会话从项目文档和实际证据恢复上下文，继承已有分类与命名惯例。
- 让正式成果有明确的位置，协调其他 Skill 的生成与交付路径。
- 对遗留项目按需进行实际目录重组、迁移规划和验收。

适合经常使用 AI Agent 推进长期项目的个人开发者和科研人员，不要求使用 Git。

## 安装

**让 Agent 安装：** 复制下面这段话发给 Codex 即可：

```text
请从官方仓库安装 project-maintainer Skill：
https://github.com/AloneXY95/project-maintainer
使用 v0.1.0 发布标签，仅安装仓库内层 project-maintainer/ 文件夹，
包含 SKILL.md、references/、scripts/ 和 agents/。
请安装到你实际运行环境中的用户级 Skill 目录，使用当前 Codex 确实能发现的
位置（通常为 ~/.agents/skills/project-maintainer/）。如果有内置 Skill
安装器，优先使用，并明确指定版本、子目录和安装位置。
如果已经安装，先比较内容，存在差异时在覆盖前询问我。
安装后检查文件结构，告诉我实际安装路径、Codex 是否发现该 Skill，
以及是否需要开启新会话。安装过程中不要初始化或整理我的项目。
```

Agent 需要具备联网和写入安装目录的权限。以上提示词面向 Codex，其他 Agent 宿主的安装方式尚未验证。

**手动安装：**

下载并解压发布包，或取得本仓库副本。将仓库内层的 **`project-maintainer/` 文件夹**（包括 `SKILL.md`、`references/`、`scripts/` 和 `agents/`）复制到下列位置之一：

| 范围 | 安装位置 |
| --- | --- |
| 用户级 | `~/.agents/skills/project-maintainer/` |
| 项目级 | `<项目根目录>/.agents/skills/project-maintainer/` |

Windows 下 `~` 对应用户主目录，通常是 `%USERPROFILE%`。可参照 [OpenAI 安装参考](https://learn.chatgpt.com/docs/build-skills)，若实际 Codex 配置使用其他可发现路径，以实际配置为准。安装后应能直接在该目录中找到 `SKILL.md`，不要重复嵌套一层同名目录。

在目标项目中启动新 Codex 会话，尝试：

```text
使用 $project-maintainer 检查当前项目，说明后续应该如何维护。此次只读。
```

远程执行时，应在实际运行 Agent 的环境中安装或提供 Skill，不假定两台机器自动同步。

### 运行要求

- 支持 Skill 且有适当文件权限的 Codex 环境。
- ORGANIZE 的内置核验工具需要 Python 3.9+，仅使用标准库。
- Skill 本身不要求 Git、第三方 Python 包或额外 API Key。
- 考虑了 Windows 与 macOS 的路径差异；历史迁移测试报告来自 Windows，本次准备也在 macOS / Python 3.9.6 上重跑了两套内置合成测试。这不代表其他 Agent 宿主或完整 Agent 工作流已经验证。
- 当前 Skill 指令和参考文档主要为中文；英文会话的效果尚未系统评估。

## 快速开始

**新项目**

```text
使用 $project-maintainer 初始化这个科研项目。
保持结构轻量，并建立新会话的接续入口。
```

**已有项目**

```text
使用 $project-maintainer 为当前项目建立持续维护机制。
尽量沿用合理的已有目录结构。
```

**换对话继续工作**

如果项目已经建立了适用的 `AGENTS.md` 接续入口，在同一个项目中新建对话，直接提出任务即可：

```text
按照项目当前状态，继续下一项实验。
```

Agent 应先恢复与当前任务相关的上下文和目录约定。若没有自动调用 Skill，可以显式指定 `$project-maintainer`。

平时按正常方式提出开发、科研或文档任务，不需要每次都发出完整的整理指令。

## 六种工作模式

| 模式 | 功能 | 使用示例 |
| --- | --- | --- |
| INIT | 初始化项目结构与文档入口 | 初始化这个项目。 |
| RESUME | 恢复任务上下文、决策、进度和目录惯例 | 接着上次的工作做。 |
| MAINTAIN | 日常文件归类、知识记录和成果管理 | 保存这次决策，完成报告。 |
| ORGANIZE | 调查并重组混乱的实际文件结构 | 将这两个旧项目按归属整理。 |
| CHECKPOINT | 阶段存档、证据记录和交接 | 为下一个会话留下交接。 |
| AUDIT | 核对实际文件、文档、引用和成果 | 只读检查目录和交付物。 |

INIT、RESUME、MAINTAIN 融入日常项目工作，其他模式按需调用，可以在一次任务中组合。普通阶段存档更新项目记录；独立 ZIP 或快照按请求制作。

## 示例目录

以下只是示意，不是固定模板。

```text
科研项目/
├── AGENTS.md
├── README.md
├── STATUS.md
├── docs/
│   ├── decisions.md
│   └── experiments.md
├── scripts/
├── data/
├── results/
└── deliverables/
```

`AGENTS.md` 负责项目约定和接续入口，`README.md` 负责项目概况和真实运行入口，`STATUS.md` 负责当前状态和下一步。存在多个成果或版本追踪需求时，可以使用 `DELIVERABLES.md` 或已有成果索引。

简单项目不必创建这么多文件。已有文件承担相同职责时直接复用，不为形式上的统一创建空目录或重复文档。

### 与其他 Skill 协同

表格、PDF、报告等 Skill 可能有自己的生成路径。Project Maintainer 区分构建暂存位置、项目长期存放位置和用户交付位置。

例如，某个表格 Skill 在临时输出目录生成成品后，应在满足原 Skill 强制要求的前提下沿用项目既有成果分类，修复受影响的引用，避免无必要的平行目录和重复副本。

## 可选的项目级与全局指令

可让 Agent 在已有项目的 `AGENTS.md` 中追加下面的简短入口（根据实际文件名调整），不覆盖原有约定：

```text
本项目使用 project-maintainer。新会话先读取项目 README、当前状态
及任务相关证据，再直接执行请求。沿用已有目录职责和命名习惯。
及时保存有持续价值的决策，并登记和核验正式成果。
```

若希望引导多个长期项目的日常维护，也可以在 Codex 全局自定义指令中追加：

```text
接手已有长期项目时，先通过项目文件恢复必要上下文。
已启用 project-maintainer 的项目，按该 Skill 维护知识、文件和交付物。
```

全局设置不是必需项，Skill 不会在后台持续运行，自动调用取决于实际宿主与模型行为。

## 高级功能：旧项目重组

```text
使用 $project-maintainer 整理这个已有项目。
判断文件实际归属，沿用合理结构，保留研究证据，并展示真实的前后目录对比。
```

只想看方案时，请明确要求只读盘点与目标目录设计。

ORGANIZE 按 `DISCOVER → PLAN → EXECUTE → VERIFY → FINALIZE` 工作，包括项目间和项目内盘点、目标树设计、计划封存、实体迁移、引用修复及验收。

内置 `organize_check.py` 对照计划检查实际路径、盘点覆盖率和文件完整性。它不直接移动文件、不推断语义归属，也不自动回滚文件；恢复需要实际备份或逆操作记录。

详细规则见 [文件整理](project-maintainer/references/organization.md) 和 [迁移计划与核验](project-maintainer/references/organize-plan.md)。

## 使用边界与当前局限

- 仅在授权范围内维护；重要批量调整前应有可恢复的材料。
- 删除重要原始数据、不可恢复的结果和用途未明文件需要单独授权，Git、上传、同步及配置变更同样需要相应授权。
- 核验器不能证明文件语义归属正确，也无法保证模型始终遵循规则或调用核验工具。
- 已有目标合并、链接、junction、授权范围外的路径消费者等需要特殊处理。
- 整理科研项目不会自动重新运行实验、模型或付费 API。
- 复杂旧项目的重组仍属探索性能力。维护者早期真实使用反馈中，新项目持续维护的效果优于复杂旧项目的彻底整理。

它不是后台文件监控器、自动备份工具、同步系统或强制安全边界。

## 反馈与贡献

欢迎通过 Issue 或 Pull Request 提供反馈。建议附 Skill 版本、使用平台、实际指令、期望结果及匿名化的前后目录树。请勿提交私人路径、凭据、未公开科研数据或无关项目源码。

## 许可证

详见 [LICENSE](LICENSE)。
