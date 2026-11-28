#!/usr/bin/env python3
"""仓库自检：结构、frontmatter、引用死链、评测用例、免责声明。"""
import os
import re
import sys
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
EVALS = os.path.join(ROOT, "evals")

EXPECTED = [
    "shengshi-wealth-way", "ss-fit-and-entry", "ss-stock-screening",
    "ss-valuation-buy", "ss-hold-and-accumulate", "ss-sell-decision",
    "ss-rotation", "ss-mindset-discipline",
]
SEGMENTS = ["## R", "## I", "## A1", "## A2", "## E", "## B"]

errors = []
notes = []

def check(cond, msg):
    if not cond:
        errors.append(msg)

# 1. 技能目录与 SKILL.md
for name in EXPECTED:
    p = os.path.join(SKILLS, name, "SKILL.md")
    check(os.path.isfile(p), f"缺少技能文件: {p}")
    if not os.path.isfile(p):
        continue
    s = open(p, encoding="utf-8").read()
    check(s.startswith("---"), f"{name}: SKILL.md 缺少 YAML frontmatter")
    fm_end = s.find("---", 3)
    fm = s[:fm_end] if fm_end > 0 else ""
    check(re.search(r"^name:\s*\S+", fm, re.M) is not None, f"{name}: frontmatter 缺 name")
    check(re.search(r"^description:\s*\|", fm, re.M) is not None, f"{name}: frontmatter 缺 description")
    check("不构成投资建议" in s, f"{name}: 缺风险提示")
    # 分技能必须有六段；总入口用路由表代替
    if name != "shengshi-wealth-way":
        for seg in SEGMENTS:
            check(seg in s, f"{name}: 缺 {seg} 段")

# 2. 总入口 references 文件存在且被路由表引用
router = open(os.path.join(SKILLS, "shengshi-wealth-way", "SKILL.md"), encoding="utf-8").read()
for rel in re.findall(r"references/[\w\-/]+\.md", router):
    target = os.path.join(SKILLS, "shengshi-wealth-way", rel)
    check(os.path.isfile(target), f"总入口引用死链: {rel}")

# 3. 评测用例
for name in EXPECTED[1:]:
    p = os.path.join(EVALS, name, "test-prompts.json")
    check(os.path.isfile(p), f"缺少评测用例: {p}")
    if not os.path.isfile(p):
        continue
    try:
        d = json.load(open(p, encoding="utf-8"))
        cases = d.get("test_cases", [])
        check(len(cases) >= 8, f"{name}: 评测用例不足 8 条")
        types = {c.get("type") for c in cases}
        check("should_trigger" in types, f"{name}: 缺 should_trigger")
        check("should_not_trigger" in types, f"{name}: 缺 should_not_trigger")
        check("edge_case" in types, f"{name}: 缺 edge_case")
        ids = [c.get("id") for c in cases]
        check(len(ids) == len(set(ids)), f"{name}: 用例 id 在文件内重复")
    except Exception as e:
        errors.append(f"{name}: 评测 JSON 解析失败: {e}")

# 4. 必备文档
for rel in ["README.md", "LICENSE", "CHANGELOG.md", "docs/DIGEST.md",
            "docs/GLOSSARY.md", "docs/SCENARIO_PLAN.md", "evals/test-results.md"]:
    check(os.path.isfile(os.path.join(ROOT, rel)), f"缺少文件: {rel}")

# 5. markdown 内部相对链接死链（仅 docs/README）
for rel in ["README.md"] + [f"docs/{n}" for n in os.listdir(os.path.join(ROOT, "docs")) if n.endswith(".md")]:
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        continue
    s = open(p, encoding="utf-8").read()
    for target in re.findall(r"\]\((?!https?://|#)([^)]+)\)", s):
        t = target.split("#")[0]
        if not t:
            continue
        base = os.path.dirname(p)
        resolved = os.path.normpath(os.path.join(base, t))
        check(os.path.exists(resolved), f"{rel}: 死链 {target}")

print(f"检查技能: {len(EXPECTED)} 个")
print(f"错误: {len(errors)}")
for e in errors:
    print("  ✗", e)
if not errors:
    print("✓ 仓库自检通过：结构完整、无死链、六段齐全、风险提示齐全。")
sys.exit(1 if errors else 0)
