# 迁移计划与核验

计划用 UTF-8 JSON，计划和工具状态保存在各次工具调用均可访问的位置，状态文件放在迁移根之外。先完成真实目标树，按目录组记录范围，不逐个展开大型目录。另保留可恢复的副本或逆操作，状态中的哈希不能用于恢复。

```json
{
  "scope": "同一工作目录内两个已结项项目及其散落交付物",
  "objective": "reshape",
  "survey_roots": ["."],
  "inventory": [
    {"path": "old/cli", "purpose": "研究项目运行入口", "project": "study", "issues": ["与同项目模块分散"], "decision": "move", "basis": "入口配置与运行说明均指向 study"}
  ],
  "projects": [{"id": "study", "current": "旧入口和各组 source", "target": "projects/study", "tree": "projects/study/{code,deliverables}/"}],
  "items": [
    {"id": "cli", "project": "study", "action": "move", "source": "old/cli", "target": "projects/study/code", "references": ["settings.json 中的输入路径"], "edits": ["settings.json"]}
  ],
  "checks": [{"id": "layout", "criterion": "审批范围内的旧混放已消除，配置和入口通过离线检查"}]
}
```

上述是单组格式片段，实际计划要覆盖所有项目、需要调整的文件组和验收检查。项目记录 `current`、实际目标根和目标树。所有路径相对迁移根并用 `/`。共享项的 `project` 可用 `shared`。每个组使用不同源和目标，组不能互相嵌套。动作 `move`、`copy`、`retain`、`remove` 分别表示迁移、集中副本、原位保留和经授权的清理。后三种写具体 `reason`。引用改写只在 `edits` 声明相对本组的文件，单文件组使用 `"."`。VERIFY 仍需核对这些文件的实际引用。纯原位保留的项目使用 `already-organized`，记录为什么原结构满足每项标准，并报告无需重组。

盘点和计划保存在同一个 JSON。`survey_roots` 列出实际授权的检查根，全根用 `"."`。每个源文件或目录由一个 `inventory` 组覆盖。目录组停止外层扫描，混合或疑似错误归属的目录要拆组并查到能确定用途为止。`issues` 无问题时用空列表。`basis` 写实际依据，包括整组调查的依据。归属未知可用 `unknown`。`decision` 可用 `retain`、`move`、`merge`、`archive`、`copy`、`cleanup`、`investigate` 或 `defer`。前六项分别绑定同一 `source` 的实际计划项，其中 `merge` 可拆为各自不冲突的 `move`，`archive` 对应 `move`，`cleanup` 对应 `remove`。`investigate` 和 `defer` 不绑定操作，始终阻止整体验收通过。真正需要已有目标的内容合并时，按本页末的等效核验办法记录合并前后证据。

`python <Skill>/scripts/organize_check.py <命令> --root <迁移根> --plan <计划.json> --state <状态.json>`。每次用同一组参数，Python 3.9+，标准库即可。

| 命令 | 时点与行为 |
| --- | --- |
| `seal` | PLAN 收尾。检查调查根是否有未盘点的源路径，封存盘点、处理决定和原有迁移基线。 |
| `begin` | 恢复材料确认后、第一次目录变动前运行。重新比对源基线并核对目标尚未占用。 |
| `record --id <ID> --status <pending/done/blocked> --evidence "<证据>"` | 将每个迁移组或验收项进度写入状态。只在实际核验后标 done。 |
| `revise --evidence "<变更理由>"` | 编辑计划后登记修订。保留原计划和旧目标记录。已封存工作组不能删除、改换源或动作，验收项不能删除或替换。变更既有组前先恢复该组。无法迁移的事项标 blocked 并说明原因。 |
| `verify` | 检查原有迁移验收，以及最终调查范围中未分类的条目和未决盘点组。迁移后空的旧目录如需保留，仍须说明其用途。非零退出表示未通过。 |

工具按盘点组边界检查文件系统，不执行迁移，也不推断文件含义。v7 已封存任务仍可用原版工具完成；v8 新建计划须带盘点。目标合理性、遗漏归属、例外依据及允许改写的引用由 Agent 根据实际证据独立复核。目录组必须可读且不含链接或挂载重解析点。遇到工具不支持的拓扑、已有目标合并或环境无 Python 时，使用同等的执行前快照、逐项状态和独立验收，交代人工核验范围和未覆盖项。工具报出计划或现场不一致时按错误修复，不能用人工结果顶替失败。