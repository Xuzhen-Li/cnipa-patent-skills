# cnipa-patent-skills: illustrated beginner's guide

[中文版](README.zh.md)

This guide explains, step by step, how the twelve numbered skills in this repository turn a technical idea into a Chinese invention-patent Word working draft for CNIPA (China National Intellectual Property Administration). It follows the repository [README.md](../../README.md), [docs/PACK_MANIFEST.md](../../docs/PACK_MANIFEST.md) and each skill's `SKILL.md`. The pack handles invention patents only, and everything is in Chinese. For English drafts (US utility patent, PCT) the README points to patent-drafting-skills.

> The figures on this page are **teaching schematics**. They were drawn by the scripts in [`scripts/`](scripts/) from the repository documentation. They are not real patent files, not real drawings of an invention and not examination decisions. Licences and checksums: [FIGURE_ATTRIBUTION_20261224.md](../../FIGURE_ATTRIBUTION_20261224.md).

This flow is drafting assistance, not legal advice. A registered patent agent (专利代理师) reviews the draft before filing, and the invention should stay confidential before filing.

## 1. The twelve nodes

![Twelve nodes and handoff](fig01_twelve_nodes_and_handoff.png)

*Figure 1. Nodes 01-12, the handoff file between nodes, and the stop-after-each-node rule.*

| Node | Role |
|---|---|
| `01-patent-master-control` | Start gate and dispatch |
| `02-patent-init` | Three material questions, assessment, start-node recommendation |
| `03-invention-status-check` | Re-check and dynamic routing |
| `04-patent-topic-selector` | Technical disclosure and search elements |
| `05-patent-prior-art-search` | Prior-art search, novelty, inventive step |
| `06-innovation-point-finder` | General inventive concept and innovation hierarchy |
| `07-abstract-generator` | Draft abstract, at most 300 characters |
| `08-claims-writer` | Claims, at most 10 in total |
| `09-patent-drawing-generator` | Master and 3-7 candidate drawings |
| `10-drawing-consistency-validator` | Substantive gate and formal gate for drawings |
| `11-description-writer` | Description and final abstract |
| `12-patent-word-generator` | Word working draft |

Two rules run through the whole pack:

- **Handoff file.** Each node writes `patent-deliverables/<skill>/handoff/next-node-input.json`, and the next node reads only that file. If a node writes `can_continue=false`, the controller stops and names the gap.
- **Stop after each node.** `01` shows a disclaimer first, and work starts only after you reply yes or 确认. After each node the flow stops; the next node runs in a new turn only after you say continue.

## 2. Existing materials and dynamic start (nodes 02-03)

![Materials and dynamic routing](fig02_materials_and_dynamic_routing.png)

*Figure 2. The three material questions, the numbered materials folder, and the start-node rules for 04-12.*

`02-patent-init` first asks, one by one: 是否已有专利框架？是否已完成专利初稿？是否已有专利相关材料？ If any answer is yes, it creates `patent-deliverables/02-patent-init/input/<NN>-user-existing-materials/` and waits for 我已将已有素材放入指定文件夹. Original files are never changed. `03-invention-status-check` re-checks the assessment against the actual files and routes to the earliest node in 04-12 that still needs work. Node 03 is never skipped.

## 3. Disclosure, search and innovation points (nodes 04-06)

![Disclosure, search and innovation points](fig03_disclosure_search_innovation.png)

*Figure 3. Source labels and disclosure files in 04, search rounds and separate novelty and inventive-step checks in 05, and the innovation hierarchy in 06.*

- **04** labels every item 用户明确确认, 材料直接记载, 代理人归纳, 代理人建议设想 or 待发明人确认, builds a problem-means-effect chain, and prepares search elements. It gives no novelty or inventive-step conclusion.
- **05** searches in rounds, from the whole concept to citation networks. It checks novelty one document at a time and analyses inventive step separately. A patentability search is not an FTO (freedom-to-operate) search. If no database can be reached, it outputs only a manual search plan and stops.
- **06** settles one general inventive concept (总的发明构思), then organises core, secondary, preferred and backup innovation points, grades effect evidence, and checks unity.

## 4. Abstract draft, claims and drawings (nodes 07-09)

![Abstract, claims and drawings](fig04_abstract_claims_drawings.png)

*Figure 4. The draft abstract in 07, claim hierarchy in 08, and the frozen master and derived views in 09. The tree and shapes are schematic examples.*

- **07** writes a draft abstract of at most 300 characters, checked by `validate_abstract.py`, and marks it `abstract_status=preliminary`. The final abstract is written in 11.
- **08** designs `claim-scope-hierarchy.md`, `claim-dependency-tree.json` and `claim-feature-map.json` before writing claim text. There is at least one independent claim, and the total is at most 10. If candidates exceed 10, it merges or ranks them and moves the rest to `backup-protection-points.md`; it never simply truncates.
- **09** chooses a `drawing_route_type`, builds one technical fact source, freezes the 图1 master, and derives figures 2-7 from it. The set has 3-7 drawings, by technical need. Formal candidates come from deterministic sources such as CAD, vector programs or controlled editing.

## 5. Drawing checks, description and Word draft (nodes 10-12)

![Drawing gates, description and Word](fig05_drawing_gates_description_word.png)

*Figure 5. The two drawing quality gates in 10, the description and final abstract in 11, and the Word draft in 12.*

- **10** opens every actual image. Gate 1 checks substantive consistency (including `validate_drawing_manifest.py`); gate 2 checks formal compliance. A `fail` sets `retry_skill=09-patent-drawing-generator`. Any edit creates a new version and means re-checking all 3-7 drawings.
- **11** writes the description after both gates pass, audits the original disclosure, checks support and added-matter risk, and finalises the abstract (at most 300 characters, `validate_final_abstract.py`).
- **12** recomputes image hashes before embedding, writes `patent-final.docx` and a list of items for the patent agent, and sets `next_skill=END`. Split CN filing files keep their Chinese names.

## 6. Reproduce the figures

```bash
cd figures/verified_20261224/scripts
PYTHONDONTWRITEBYTECODE=1 python3 -B generate_figures.py /path/to/empty/output_dir
```

The scripts need Python 3 with Pillow, and the Noto Sans CJK SC and DejaVu Sans Mono fonts. They refuse to overwrite existing PNG files, so give them an empty output directory.
