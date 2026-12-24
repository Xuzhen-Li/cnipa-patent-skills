# cnipa-patent-skills：零基础图解指南

[English](README.md)

本指南按步骤说明本仓 12 个编号技能如何把一个技术想法整理成向国家知识产权局（CNIPA）提交前使用的中国发明专利 Word 工作稿。内容依据仓库 [README.md](../../README.md)、[docs/PACK_MANIFEST.md](../../docs/PACK_MANIFEST.md) 和各技能的 `SKILL.md`。本包只处理发明专利，全程使用中文。英文专利（美国发明专利、PCT）请按 README 的说明使用 patent-drafting-skills。

> 本页图片都是**教学示意图**，由 [`scripts/`](scripts/) 中的脚本根据仓库文档绘制。它们不是真实专利文件、不是某项发明的真实附图，也不是审查决定。许可与校验值见 [FIGURE_ATTRIBUTION_20261224.md](../../FIGURE_ATTRIBUTION_20261224.md)。

本流程只提供撰写辅助，不是法律意见。提交前应由注册专利代理师审查，申请提交前应对发明内容保密。

## 1. 十二个节点

![十二个节点与交接](fig01_twelve_nodes_and_handoff.png)

*图 1　节点 01–12、节点之间的交接文件，以及“每个节点完成后停止”的规则。*

| 节点 | 作用 |
|---|---|
| `01-patent-master-control` | 启动门槛与调度 |
| `02-patent-init` | 素材三问、评估、起始节点推荐 |
| `03-invention-status-check` | 复核并动态路由 |
| `04-patent-topic-selector` | 技术披露与检索要素 |
| `05-patent-prior-art-search` | 现有技术检索、新颖性、创造性 |
| `06-innovation-point-finder` | 总的发明构思与创新层级 |
| `07-abstract-generator` | 摘要初稿，不超过 300 字 |
| `08-claims-writer` | 权利要求书，不超过 10 项 |
| `09-patent-drawing-generator` | 母版与 3–7 张候选附图 |
| `10-drawing-consistency-validator` | 附图实质门与形式门 |
| `11-description-writer` | 说明书与摘要定稿 |
| `12-patent-word-generator` | Word 工作稿 |

全包贯穿两条规则：

- **交接文件。** 每个节点写出 `patent-deliverables/<技能名>/handoff/next-node-input.json`，下一节点只读取这个文件。节点写入 `can_continue=false` 时，总控立即停止并说明缺口。
- **每个节点完成后停止。** `01` 先展示启动说明，用户回复 yes 或“确认”后才开始工作。每个节点完成后流程停止；用户回复继续后，下一节点才在新一轮运行。

## 2. 已有素材与动态起步（节点 02–03）

![素材三问与动态路由](fig02_materials_and_dynamic_routing.png)

*图 2　素材三问、编号素材目录，以及 04–12 的起始节点推荐规则。*

`02-patent-init` 先逐项询问：是否已有专利框架？是否已完成专利初稿？是否已有专利相关材料？任一项回答“是”时，创建 `patent-deliverables/02-patent-init/input/<编号>-user-existing-materials/`，并等待用户回复“我已将已有素材放入指定文件夹”。原始文件不会被改动。`03-invention-status-check` 根据实际文件复核评估，分流到 04–12 中最早需要补齐的节点。03 不会被跳过。

## 3. 技术披露、检索与创新点（节点 04–06）

![技术披露、检索与创新点](fig03_disclosure_search_innovation.png)

*图 3　04 的来源标记与披露文件；05 的检索轮次，以及分开进行的新颖性和创造性初评；06 的创新层级。*

- **04** 给每项内容标记“用户明确确认”“材料直接记载”“代理人归纳”“代理人建议设想”或“待发明人确认”，建立技术问题—技术手段—技术效果链，并准备检索要素。本节点不作新颖性或创造性结论。
- **05** 分轮检索，从整体概念到引证网络。新颖性逐篇单独对比，创造性另行分析。可专利性检索不等于 FTO（自由实施）检索。无法访问数据库时，只输出人工检索方案并停止。
- **06** 确定一个总的发明构思，再组织核心、次级、优选和备用创新点，给效果证据分级，并检查单一性。

## 4. 摘要初稿、权利要求与附图（节点 07–09）

![摘要、权利要求与附图](fig04_abstract_claims_drawings.png)

*图 4　07 的摘要初稿、08 的权利要求层级、09 冻结的母版与派生视图。依赖树和形状均为示意。*

- **07** 写不超过 300 字的摘要初稿，用 `validate_abstract.py` 检查，并标记 `abstract_status=preliminary`。摘要定稿在 11 完成。
- **08** 在写权利要求正文前，先设计 `claim-scope-hierarchy.md`、`claim-dependency-tree.json` 和 `claim-feature-map.json`。至少 1 项独立权利要求，总数不超过 10 项。候选项超过 10 项时，合并或排序，其余写入 `backup-protection-points.md`，不直接截断。
- **09** 选择 `drawing_route_type`，建立唯一事实源，先冻结图1母版，再由它派生图2–图7。附图共 3–7 张，按技术表达需要确定。正式候选图来自 CAD、矢量程序或受控编辑等确定性来源。

## 5. 附图校验、说明书与 Word 稿（节点 10–12）

![附图质量门、说明书与 Word](fig05_drawing_gates_description_word.png)

*图 5　10 的两道附图质量门、11 的说明书与摘要定稿、12 的 Word 工作稿。*

- **10** 逐张打开实际图片。第一质量门检查实质一致性（包括 `validate_drawing_manifest.py`），第二质量门检查形式合规。判定 `fail` 时写入 `retry_skill=09-patent-drawing-generator`。任何修改都生成新版本，并重新检查全套 3–7 张图。
- **11** 在两道门都通过后写说明书，审查原始披露，检查支持性和修改超范围风险，并定稿摘要（不超过 300 字，`validate_final_abstract.py`）。
- **12** 嵌入图片前重新计算哈希，写出 `patent-final.docx` 和待代理师确认事项，并设置 `next_skill=END`。拆分的中国申请文件保持中文文件名。

## 6. 复现图片

```bash
cd figures/verified_20261224/scripts
PYTHONDONTWRITEBYTECODE=1 python3 -B generate_figures.py /path/to/empty/output_dir
```

脚本需要 Python 3 和 Pillow，以及 Noto Sans CJK SC 和 DejaVu Sans Mono 字体。脚本不会覆盖已有 PNG，所以请指定一个空的输出目录。
