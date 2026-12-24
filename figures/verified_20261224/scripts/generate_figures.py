#!/usr/bin/env python3
"""Generate the cnipa-patent-skills teaching schematics (schematic only; no patent data).

Usage: PYTHONDONTWRITEBYTECODE=1 python3 -B generate_figures.py [output_dir]
Default output_dir is the parent folder of this script's folder. Existing files are never overwritten.
"""
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_helpers import Canvas, PAL, INK, MUTED, LINE, font  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
TAG = "Schematic / 教学示意图 - drawn from the repository docs, not a real patent file"


def out(name):
    return os.path.join(OUT, name)


# ---------------------------------------------------------------- fig 1
def fig1():
    c = Canvas(2100, 1300, "cnipa-patent-skills: 12 nodes for a Chinese invention patent",
               "中国发明专利撰写技能包：12 个节点，全程中文，每个节点做完即停，等用户确认后再进入下一节点", TAG)
    nodes = [
        ("01", "patent-master-control", "总控入口", "start consent; dispatch", "blue"),
        ("02", "patent-init", "初始化", "three material questions", "blue"),
        ("03", "invention-status-check", "状态复核", "review and route", "blue"),
        ("04", "patent-topic-selector", "选题与披露", "technical disclosure", "teal"),
        ("05", "patent-prior-art-search", "现有技术检索", "novelty, inventive step", "teal"),
        ("06", "innovation-point-finder", "创新点梳理", "concept and hierarchy", "teal"),
        ("07", "abstract-generator", "摘要初稿", "draft abstract <= 300", "purple"),
        ("08", "claims-writer", "权利要求书", "claims, at most 10", "purple"),
        ("09", "patent-drawing-generator", "附图生成", "master, 3-7 drawings", "orange"),
        ("10", "drawing-consistency-validator", "附图校验", "two quality gates", "orange"),
        ("11", "description-writer", "说明书", "description, final abstract", "green"),
        ("12", "patent-word-generator", "Word 汇总", "Word draft, then END", "green"),
    ]
    W, H, GAP = 310, 200, 22
    xs = [70 + i * (W + GAP) for i in range(6)]
    ys = [180, 560]
    for i, (n, name, zh, en, col) in enumerate(nodes):
        x = xs[i % 6]
        y = ys[0] if i < 6 else ys[1]
        c.box(x, y, W, H, col)
        o = PAL[col][1]
        c.text(x + 18, y + 14, n, 34, True, o)
        c.text(x + 80, y + 24, zh, 25, True, o)
        # name may be long: split at a hyphen near the middle if needed
        f = font(19, False, True)
        if c.d.textlength(name, font=f) <= W - 36:
            c.text(x + 18, y + 72, name, 19, False, INK, mono=True)
            yb = y + 104
        else:
            cut = name.rfind("-", 0, len(name) // 2 + 3) + 1
            c.text(x + 18, y + 68, name[:cut], 19, False, INK, mono=True)
            c.text(x + 18, y + 94, name[cut:], 19, False, INK, mono=True)
            yb = y + 126
        c.text(x + 18, yb + 8, en, 21, False, MUTED)
        if i % 6 < 5:
            c.arrow((x + W + 2, y + H / 2), (x + W + GAP - 2, y + H / 2))
    # 06 -> 07 connector down the right side and back left
    c.elbow([(xs[5] + W / 2, ys[0] + H), (xs[5] + W / 2, 480), (xs[0] + W / 2, 480), (xs[0] + W / 2, ys[1] - 4)])
    c.text(1050, 444, "continue in number order  /  按编号顺序继续", 22, False, MUTED, anchor="ma")
    # 03 dynamic routing note
    c.text(70, 400, "03 can route directly to any of 04-12: the earliest node that still needs work (see figure 2).   03 可直接分流到 04–12 中最早需要补齐的节点（见图 2）。",
           22, True, PAL["blue"][1])

    # handoff + stop rules
    c.box(70, 800, 960, 400, "gray")
    c.text(95, 818, "Handoff between nodes  节点交接", 28, True, PAL["gray"][1])
    lines = [
        "Each node writes",
        "patent-deliverables/<skill>/handoff/next-node-input.json",
        "The next node reads only that handoff file.",
        "can_continue=false: the controller stops and names the gap.",
        "Each node folder has input/, output/, process-records/,",
        "handoff/, deliverables/, stages/, patent-files/.",
        "下一节点只读取上一节点的交接文件，不依赖聊天口头上下文。",
    ]
    yy = 870
    for ln in lines:
        c.text(95, yy, ln, 22, False, INK, mono=ln.startswith("patent-deliverables"))
        yy += 44
    c.box(1070, 800, 960, 400, "yellow")
    c.text(1095, 818, "Stop after every node  每个节点完成后停止", 28, True, PAL["yellow"][1])
    lines = [
        "Start: 01 shows the disclaimer; work begins only after",
        "the user replies yes or 确认.",
        "After a node finishes, it stops and shows its outputs",
        "and the next-node suggestion.",
        "Only after the user says continue does the next node run,",
        "in a new turn.",
        "启动时同意与节点完成后的继续，是两次不同的确认。",
    ]
    yy = 870
    for ln in lines:
        c.text(1095, yy, ln, 22, False, INK)
        yy += 44
    c.save(out("fig01_twelve_nodes_and_handoff.png"))


# ---------------------------------------------------------------- fig 2
def fig2():
    c = Canvas(2100, 1320, "Existing materials and dynamic start (nodes 02-03)",
               "02 先问素材三问并评估，03 复核后分流到 04–12 中最早需要补齐的节点", TAG)
    c.card(70, 180, 620, 420, "02  Three questions first", "02 优先询问素材三问", [
        "1  是否已有专利框架？",
        "    Do you already have a patent framework?",
        "2  是否已完成专利初稿？",
        "    Have you finished a patent draft?",
        "3  是否已有专利相关材料？",
        "    Do you have related materials?",
        "",
        "Asked one by one, before any system question.",
    ], "blue", hsize=27, lsize=21)
    c.card(740, 180, 620, 420, "If any answer is yes", "任一项回答“是”", [
        "create input/<NN>-user-existing-materials/",
        "user replies:",
        "我已将已有素材放入指定文件夹",
        "then check every file by content",
        "original files are never changed",
        "",
        "all no: start recommendation is 04",
    ], "teal", hsize=27, lsize=21)
    c.card(1410, 180, 620, 420, "03  Review and route", "03 复核并动态分流", [
        "re-checks the 02 assessment",
        "against the actual files",
        "picks the earliest missing node",
        "if different from 02, explains why",
        "in start-node-decision.md",
        "",
        "03 is never skipped",
    ], "purple", hsize=27, lsize=21)
    c.arrow((692, 390), (736, 390))
    c.arrow((1362, 390), (1406, 390))

    c.text(70, 630, "Start-node rules in 02 (the earliest gap wins)  /  02 起始节点推荐规则：多个缺口并存时取编号最小者", 26, True, INK)
    rows = [
        ("04", "only scattered ideas; field, problem or core solution not yet clear", "仅有零散想法，技术方案尚不明确"),
        ("05", "problem and core solution clear, but no checkable search record", "方案基本明确，但缺少可复核检索"),
        ("06", "search evidence exists, but innovation points not yet settled", "已有检索证据，创新点未确定"),
        ("07", "innovation points clear, but no usable abstract", "创新点明确，但缺少可用摘要"),
        ("08", "abstract and core features usable, but claims need work", "摘要可用，权利要求待处理"),
        ("09", "claims usable, but drawings are not 3-7 or have no master", "缺少合格附图、事实源或母版"),
        ("10", "3-7 candidate drawings exist, but no image-by-image check", "候选附图未经逐张实图校验"),
        ("11", "drawings passed the image check, but description needs work", "附图已校验，说明书待处理"),
        ("12", "text, drawings, image check and three-way mapping all complete", "仅待排版与 Word 汇总"),
    ]
    y0 = 680
    rh = 62
    for i, (n, en, zh) in enumerate(rows):
        y = y0 + i * rh
        col = "teal" if int(n) <= 6 else ("purple" if int(n) <= 8 else ("orange" if int(n) <= 10 else "green"))
        c.box(70, y, 90, rh - 10, col, radius=12)
        c.text(115, y + (rh - 10) / 2, n, 26, True, PAL[col][1], anchor="mm")
        c.box(175, y, 1855, rh - 10, "white", radius=12, outline="#D9E2EC", width=2)
        c.text(195, y + (rh - 10) / 2, en, 22, False, INK, anchor="lm")
        c.text(2010, y + (rh - 10) / 2, zh, 22, False, MUTED, anchor="rm")
    c.save(out("fig02_materials_and_dynamic_routing.png"))


# ---------------------------------------------------------------- fig 3
def fig3():
    c = Canvas(2100, 1300, "Disclosure, search and innovation points (nodes 04-06)",
               "技术披露 → 现有技术检索与新颖性/创造性初评 → 总的发明构思与创新层级", TAG)
    W, H, GAP = 630, 760, 35
    xs = [70 + i * (W + GAP) for i in range(3)]
    y = 180
    c.card(xs[0], y, W, H, "04  patent-topic-selector", "选题与技术披露", [
        ("Source labels on every item:", True),
        "用户明确确认 / 材料直接记载 / 代理人归纳",
        "代理人建议设想 / 待发明人确认",
        "a proposal is not a search fact until confirmed",
        "",
        ("Builds:", True),
        "problem-means-effect-chain.json",
        "patentable-subject-screen.md (risk flags only)",
        "candidate-concepts-unity.md",
        "commercial-coverage-detectability.md",
        "search-elements-keywords.json",
        "",
        "no novelty or inventive-step conclusion here",
    ], "teal", hsize=27, lsize=21)
    c.card(xs[1], y, W, H, "05  patent-prior-art-search", "现有技术检索", [
        ("Search rounds:", True),
        "whole concept -> core combination -> key feature",
        "-> IPC/CPC -> applicant/inventor -> citations",
        "",
        ("Preliminary checks, kept apart:", True),
        "novelty: one document at a time,",
        "never combine documents to deny novelty",
        "inventive step: closest prior art, differences,",
        "objective problem, teaching, effect",
        "",
        "patentability search is not an FTO search",
        "no database access: search plan only, stop",
    ], "blue", hsize=27, lsize=21)
    c.card(xs[2], y, W, H, "06  innovation-point-finder", "创新点梳理", [
        ("One general inventive concept, then:", True),
        "core, secondary, preferred, backup points",
        "",
        ("Effect evidence grades:", True),
        "实测证据 / 用户确认经验",
        "可由机理直接推导 / 尚待验证",
        "an unverified effect is not a firm conclusion",
        "",
        "essential / optional / embodiment-only features",
        "unity check: shared special technical feature",
        "a difference is not automatically inventive",
    ], "purple", hsize=27, lsize=21)
    for i in range(2):
        c.arrow((xs[i] + W + 3, y + H / 2), (xs[i + 1] - 3, y + H / 2))

    c.box(70, 980, 1960, 220, "gray")
    c.text(95, 998, "Confirmation and stopping  /  确认与停止", 27, True, PAL["gray"][1])
    rules = [
        "04: the inventor confirms the fact boundary and candidate concepts before handoff to 05.",
        "05: only after checkable document evidence is obtained does the flow go to 06.",
        "06: the inventor confirms facts, effects, parameters and alternatives; then handoff to 07.",
        "Each node stops after writing its handoff; the next node runs only after the user says continue.",
    ]
    yy = 1048
    for r in rules:
        c.text(95, yy, "•  " + r, 22, False, INK)
        yy += 37
    c.save(out("fig03_disclosure_search_innovation.png"))


# ---------------------------------------------------------------- fig 4
def fig4():
    c = Canvas(2100, 1360, "Abstract draft, claims and drawings (nodes 07-09)",
               "先写摘要初稿，再写权利要求（总数不超过 10 项），再由统一母版派生 3–7 张附图", TAG)
    c.card(70, 180, 620, 640, "07  abstract-generator", "摘要初稿", [
        "title candidates",
        "abstract element table with sources",
        "",
        ("Rules:", True),
        "abstract text <= 300 characters",
        "validate_abstract.py",
        "only effects with evidence",
        "no advertising wording",
        "",
        "abstract_status = preliminary",
        "final abstract is written in 11",
        "abstract figure is chosen later from",
        "the drawings that pass 10",
    ], "purple", hsize=27, lsize=21)
    c.card(740, 180, 620, 640, "08  claims-writer", "权利要求书", [
        ("Before any claim text:", True),
        "claim-scope-hierarchy.md",
        "claim-dependency-tree.json",
        "claim-feature-map.json",
        "",
        ("Rules:", True),
        "at least 1 independent claim",
        "total claims <= 10, no need to reach 10",
        "dependent claims cite only earlier claims",
        "trunk + branches, not all citing claim 1",
        "",
        "over 10: merge or rank, move the rest to",
        "backup-protection-points.md; never truncate",
    ], "blue", hsize=27, lsize=21)
    c.card(1410, 180, 620, 640, "09  patent-drawing-generator", "附图生成", [
        ("drawing_route_type:", True),
        "mechanical_device / electrical_circuit",
        "software_system / process_flow",
        "chemical_biological / mixed",
        "",
        "one technical fact source",
        "freeze the 图1 master first",
        "figures 2-7 derive from the same master",
        "3-7 drawings, by technical need",
        "",
        "formal candidates come from deterministic",
        "sources: CAD, vector, controlled editing",
    ], "orange", hsize=27, lsize=21)
    c.arrow((692, 480), (736, 480))
    c.arrow((1362, 480), (1406, 480))

    # claim tree example
    c.text(70, 852, "Claim dependency tree, schematic example", 26, True, INK)
    c.text(70, 890, "权利要求依赖树示意（非真实权利要求）", 22, False, MUTED)
    nodes = [(300, 960, "1"), (170, 1080, "2"), (430, 1080, "3"), (170, 1200, "4"), (430, 1200, "5")]
    for (x, yy, n) in nodes:
        c.d.ellipse((x - 34, yy - 34, x + 34, yy + 34), fill="#FFFFFF", outline=PAL["blue"][1], width=3)
        c.text(x, yy, n, 27, True, PAL["blue"][1], anchor="mm")
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 4)]:
        (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        c.d.line((x1 + dx / L * 32, y1 + dy / L * 32, x2 - dx / L * 36, y2 - dy / L * 36), fill=PAL["blue"][1], width=3)
    c.text(560, 950, "1: independent claim (root)", 22, False, INK)
    c.text(560, 990, "2, 3: parallel branches", 22, False, INK)
    c.text(560, 1030, "4, 5: narrower fallback positions", 22, False, INK)
    c.text(560, 1070, "wide -> medium -> narrow fallback", 22, False, MUTED)
    c.text(560, 1110, "主干 + 平行分支 + 逐层退守", 22, False, MUTED)

    # master derivation
    c.text(1130, 852, "One master, several derived views", 26, True, INK)
    c.text(1130, 890, "同一母版派生多视图", 22, False, MUTED)
    c.box(1130, 930, 300, 280, "orange")
    c.text(1280, 950, "图1 master", 26, True, PAL["orange"][1], anchor="ma")
    c.text(1280, 992, "frozen first", 21, False, INK, anchor="ma")
    c.d.rectangle((1180, 1040, 1380, 1170), outline=PAL["orange"][1], width=4)
    c.d.rectangle((1220, 1075, 1290, 1140), outline=PAL["orange"][1], width=3)
    c.d.ellipse((1310, 1080, 1360, 1130), outline=PAL["orange"][1], width=3)
    for k, lab in enumerate(["图2", "图3", "图4"]):
        x = 1500 + k * 180
        c.box(x, 930, 160, 280, "white", outline=PAL["orange"][1])
        c.text(x + 80, 950, lab, 26, True, PAL["orange"][1], anchor="ma")
        c.d.rectangle((x + 30, 1040, x + 130, 1170), outline=PAL["orange"][1], width=4)
        c.d.rectangle((x + 50, 1075, x + 90, 1140), outline=PAL["orange"][1], width=3)
        c.d.ellipse((x + 95, 1080, x + 122, 1130), outline=PAL["orange"][1], width=3)
        c.arrow((1434, 1070), (1496, 1070)) if k == 0 else None
    c.text(1130, 1230, "Allowed: planned viewpoint, cut, enlargement, state. Not allowed: changed parts, count, links, position.", 20, False, MUTED)
    c.text(1130, 1260, "示意形状，仅说明“同一母版派生”；允许视角等已规划差异，不得改变部件、数量、连接和位置。", 20, False, MUTED)
    c.save(out("fig04_abstract_claims_drawings.png"))


# ---------------------------------------------------------------- fig 5
def fig5():
    c = Canvas(2100, 1320, "Drawing checks, description and Word draft (nodes 10-12)",
               "10 逐张打开实图做双重质量门；11 写说明书并定稿摘要；12 汇总 Word 工作稿", TAG)
    # node 10
    c.box(70, 180, 1250, 700, "orange")
    c.text(95, 198, "10  drawing-consistency-validator  附图一致性校验", 29, True, PAL["orange"][1])
    c.text(95, 248, "Evidence first: open every image at full size, record SHA-256, OCR marks as an aid only, confidence high / medium / low.", 21, False, INK)
    c.card(95, 295, 590, 400, "Gate 1: substantive consistency", "第一质量门：实质一致性", [
        "validate_drawing_manifest.py",
        "five checks:",
        "figure vs fact source",
        "figure vs figure",
        "figure vs claims",
        "marks vs master data",
        "figure vs engineering source",
    ], "red", hsize=24, lsize=21)
    c.card(705, 295, 590, 400, "Gate 2: formal compliance", "第二质量门：形式合规", [
        "checked only after gate 1 passes",
        "continuous figure numbers",
        "black lines on white ground",
        "clear marks and lead lines",
        "readable when scaled",
        "reproducible engineering source",
        "abstract figure from the same set",
    ], "yellow", hsize=24, lsize=21)
    c.arrow((687, 495), (703, 495))
    c.text(95, 715, "Result: pass / warning / fail.   fail -> retry_skill = 09-patent-drawing-generator; any edit means re-checking all 3-7 drawings.", 21, True, INK)
    c.text(95, 752, "判定 pass / warning / fail；fail 退回 09；任何修改都要生成新版本并重新检查全套附图。", 21, False, INK)
    c.text(95, 800, "Hard failures: added or removed parts, changed shape, links, position, orientation, or one mark for two parts.", 21, False, MUTED)

    # node 11 and 12
    c.card(1360, 180, 670, 420, "11  description-writer", "说明书与摘要定稿", [
        "five description sections",
        "original-disclosure audit",
        "background admission review",
        "claims-description-drawings map",
        "support, enablement, added-matter risk",
        "final abstract <= 300 characters",
        "validate_final_abstract.py",
        "uses only drawings that passed 10",
    ], "green", hsize=27, lsize=21)
    c.card(1360, 630, 670, 250, "12  patent-word-generator", "Word 汇总", [
        "recompute image hashes before embedding",
        "patent-final.docx + attorney-review items",
        "optional split files keep Chinese names",
        "next_skill = END",
    ], "blue", hsize=27, lsize=21)
    c.arrow((1322, 400), (1356, 400))
    c.arrow((1695, 602), (1695, 626))

    c.box(70, 920, 1960, 300, "gray")
    c.text(95, 938, "Drawing rules across 09-12  /  附图规则", 27, True, PAL["gray"][1])
    rules = [
        "3-7 drawings, decided by technical need; not fixed at 3 and not padded to 7.",
        "The abstract figure is chosen from the set that passed 10; no separate abstract-only drawing is generated.",
        "11 and 12 use only copies that passed 10 and whose hashes still match.",
        "The Word draft still needs review by a registered patent agent (专利代理师).",
        "附图 3–7 张按表达需要确定；摘要附图从通过校验的图集中选取；终稿仍需专利代理师审查。",
    ]
    yy = 990
    for r in rules:
        c.text(95, yy, "•  " + r, 22, False, INK)
        yy += 44
    c.save(out("fig05_drawing_gates_description_word.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for f in (fig1, fig2, fig3, fig4, fig5):
        f()
