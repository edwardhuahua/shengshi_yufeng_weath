#!/usr/bin/env bash
# 安装 shengshi-wealth-way-skills 到 WorkBuddy / Claude 技能目录
# 用法：
#   bash scripts/install.sh                # 安装，已存在则跳过
#   bash scripts/install.sh --force        # 覆盖已存在的同名技能
#   SKILLS_HOME=/path/to/skills bash scripts/install.sh

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_HOME="${SKILLS_HOME:-$HOME/.workbuddy/skills}"
FORCE="${1:-}"

SKILLS=(shengshi-wealth-way ss-fit-and-entry ss-stock-screening ss-valuation-buy ss-hold-and-accumulate ss-sell-decision ss-rotation ss-mindset-discipline)

mkdir -p "$SKILLS_HOME"
echo "目标目录: $SKILLS_HOME"
echo

installed=0
skipped=0
for name in "${SKILLS[@]}"; do
  src="$REPO_ROOT/skills/$name"
  dst="$SKILLS_HOME/$name"
  if [ ! -f "$src/SKILL.md" ]; then
    echo "[跳过] 源目录缺少 SKILL.md: $src"
    continue
  fi
  if [ -e "$dst" ] && [ "$FORCE" != "--force" ]; then
    echo "[跳过] 已存在: $dst  （使用 --force 覆盖）"
    skipped=$((skipped + 1))
    continue
  fi
  rm -rf "$dst"
  cp -R "$src" "$dst"
  echo "[安装] $name -> $dst"
  installed=$((installed + 1))
done

echo
echo "完成：安装 $installed 个，跳过 $skipped 个。"
if [ "$installed" -gt 0 ]; then
  echo "提示：重启 Agent 会话后新技能才会被加载。"
fi
