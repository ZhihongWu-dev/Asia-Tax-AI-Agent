# 导出（README.md 的中文译本，以英文为准）

把法规库和规则层导出为普通 CSV 和 JSON，给没有项目 Supabase 权限的人用（导师 2026-11-19 的要求）。它独立于系统：只读本地表，不连远程库，系统运行时不调用它。

```
python export/export.py [--out export/out] [--as-of YYYY-MM-DD]
```

输出：`tables/` 原表（不含法条全文，每个数值保留出处和原文引语）；`jurisdictions/<jur>.json` 按辖区列出 `mapping.csv` 的每个概念，状态为 `value`（有值）、`none`（法律没有此规则，附无此规则记录）或 `not_collected`（未采集）；`summary.csv` 同上的平表；`treaties.*` 各协定股息条款；`manifest.json` 生成时间、取值日期、表的提交号与是否有未提交改动、行数和本次写出的每个文件的校验值。`export/out/` 是生成物，不进 git。再次导出到同一文件夹时，上一份 manifest 列过、本次没写的文件会被删除（已不存在的辖区或表），只认文件夹内的名字；文件夹里的其他文件保留，也不列入。`python export/test_export.py` 用本地表检查这一点。

**映射**：`mapping.csv` 是库与外部格式唯一的接口。每行一个概念：`target_field` 是目标格式（TaxSailor）的字段名，正式格式到之前是草稿；`subject`、`slot` 指库里的位置；`names` 按优先顺序列出承载它的参数名，用 `|` 分隔，`@any` 表示该槽位有任何参数即为 yes；`meaning` 说明各辖区记法不同时怎么读。正式格式到了以后：改 `target_field`、增删行，需要换算的在 `export.py` 的 `concept()` 旁边加。导出不改库本身；库里缺的值显示为 `not_collected`，交给采集员。
