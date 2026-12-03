# v8 独立正向测试

合成工作区原本已有 Catalog 和 Stock 两个项目根。盘点覆盖全根，按文件内容和项目说明判断归属。Catalog 的 `output` 同时存了本项目构建证据和 Stock 的已取代结果，`outputs` 同时存了两个项目的签发成果。Stock 的运行入口也落在 Catalog 内。两层同名输出目录按实际用途拆开处理。

- 签发成果归入各自项目的 `deliverables`。Catalog 的构建记录归入 `evidence`。Stock 的早期结果和签发成果分发副本归入 `history`，保留字节。确认分发副本 SHA-256 和现行签发成果一致，两份关闭说明均未把它列为正式成果入口。
- Stock 的运行入口归入 `code`。按批次说明和全部 1,024 条记录确认原始数据目录同质，连批次说明共 1,025 个文件在计划中只占一个盘点组，实际整组移动至 `raw`。
- 整理覆盖了盘点的 10 组和 1,034 个文件，实际移动 7 组、1,031 个文件。修改了两份项目说明的链接，其余 1,032 个文件的哈希一致。5 条链接的目标仍是原 payload，Stock 离线入口仍输出相同结果。
- `seal` 和 `begin` 均成功。完成实体迁移、独立核验和逐项记录后，`verify` 返回 `STRUCTURE VERIFIED: 10 groups, 3 recorded acceptance checks`。恢复副本经逆操作恢复原结构、全部哈希和文档链接。
- 在恢复副本中第一次用 Python 重命名大批次目录时遇到 Windows 拒绝访问。同一源和目标用 PowerShell 立即重试成功，随后完成剩余逆操作和整树核验。原因未确认。正式迁移未发生此问题。

计划、执行记录、前后树、门槛命令日志和统计分别见 plan.json、applied.jsonl、before-tree.txt、after-tree.txt、gates.txt 和 verification.json。测试仅使用本地合成数据。撤销实际发生在独立副本中。
