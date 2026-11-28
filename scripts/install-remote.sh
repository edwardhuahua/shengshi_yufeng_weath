#!/usr/bin/env bash
# 一键从 GitHub 拉取并安装 shengshi-wealth-way-skills
#
# 用法（在任意目录执行）：
#   curl -fsSL https://raw.githubusercontent.com/edwardhuahua/shengshi_yufeng_weath/main/scripts/install-remote.sh | bash
#   更新（覆盖已安装技能）：... | bash -s -- --force
#
# 可选环境变量：
#   SKILLS_HOME  目标技能目录，默认 ~/.workbuddy/skills
#   REPO_URL     覆盖拉取地址（fork 后使用）
#   BRANCH       覆盖分支名，默认 main
#   FORCE=1      覆盖已存在的同名技能

set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/edwardhuahua/shengshi_yufeng_weath.git}"
BRANCH="${BRANCH:-main}"
SKILLS_HOME="${SKILLS_HOME:-$HOME/.workbuddy/skills}"
FORCE="${FORCE:-0}"
for arg in "$@"; do
  [ "$arg" = "--force" ] && FORCE=1
done

if ! command -v git >/dev/null 2>&1; then
  echo "错误：需要 git，请先安装 git 再运行本脚本。" >&2
  exit 1
fi

TMP="$(mktemp -d "${TMPDIR:-/tmp}/shengshi-skills.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

echo "仓库：${REPO_URL}（分支：${BRANCH}）"
if ! git clone --depth 1 --branch "$BRANCH" "$REPO_URL" "$TMP/repo" >/dev/null 2>&1; then
  echo "拉取失败：请检查网络、仓库地址或分支名。" >&2
  echo "可通过 REPO_URL 和 BRANCH 环境变量覆盖默认值。" >&2
  exit 1
fi

echo "目标：$SKILLS_HOME"
if [ "$FORCE" = "1" ]; then
  bash "$TMP/repo/scripts/install.sh" --force
else
  bash "$TMP/repo/scripts/install.sh"
fi

echo
echo "安装来源：$REPO_URL"
echo "更新命令：curl -fsSL https://raw.githubusercontent.com/edwardhuahua/shengshi_yufeng_weath/main/scripts/install-remote.sh | bash -s -- --force"
