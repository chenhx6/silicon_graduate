#!/usr/bin/env bash
# Ubuntu 24.04 / WSL2. Run as the account that will use Codex.
set -Eeuo pipefail

usage() {
    cat <<'EOF'
bash setup.sh          安装或修复 Wiki 科研环境，初始化本地索引
bash setup.sh --check  检查 Python、工具、索引和钩子

请用日常登录账户运行。脚本按需调用 sudo 安装 Ubuntu 软件包。
部署后重新打开 Bash，或在当前终端执行
  source ~/.local/share/silicon-graduate/env.sh
EOF
}

fail() {
    printf 'Wiki 部署失败，%s\n' "$*" >&2
    exit 1
}

case "${1:-}" in
    -h|--help) usage; exit 0 ;;
    ''|--check) ;;
    *) usage >&2; exit 2 ;;
esac
(( $# <= 1 )) || { usage >&2; exit 2; }
if [[ $EUID == 0 && ${SUDO_USER:-root} != root ]]; then
    fail '请直接运行 bash setup.sh，让脚本按需调用 sudo。'
fi

cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")"
wiki_root=$PWD
venv=$HOME/.venvs/wiki
state=$HOME/.local/share/silicon-graduate
node_version=24.24.0
node_dir=$state/node-v$node_version
cli=$state/cli
qmd_version=2.8.3
step='检查 Ubuntu 和工作区'
trap 'printf "步骤「%s」在第 %s 行失败。处理上面的错误后可重新运行 bash setup.sh。\n" "$step" "$LINENO" >&2' ERR

[[ -r /etc/os-release ]] || fail '需要 Ubuntu 24.04。'
# shellcheck source=/dev/null
. /etc/os-release
[[ $ID == ubuntu && $VERSION_ID == 24.04 ]] || fail '此脚本适用于 Ubuntu 24.04。'
for file in requirements.txt raw/code/PDM/GUI/pyproject.toml tools/nndc_mcp/requirements.txt \
            .codex/hooks.json system/scripts/{wiki_lookup,wiki_refresh,local_literature_archive,documents_qa_hook,wiki_lookup_hook}.py; do
    [[ -f $file ]] || fail "缺少 $file，请先迁移完整的 Wiki 工作区。"
done
[[ -d knowledge ]] || fail '缺少 knowledge 目录。'

install_ubuntu_packages() {
    local packages=(
        ca-certificates curl xz-utils git ripgrep build-essential cmake pkg-config
        python3.12 python3.12-dev python3.12-venv
        libgl1 libegl1 libglib2.0-0t64 libdbus-1-3 libxkbcommon-x11-0 libx11-xcb1
        libxcb-cursor0 libxcb-icccm4 libxcb-keysyms1 libxcb-shape0 libxcb-render-util0
        libxcb-randr0 libxcb-sync1 libxcb-xfixes0
        libxrender1 libxext6 libsm6 libxft2 libtbb12
        pandoc poppler-utils fonts-noto-cjk fonts-dejavu-core latexmk biber
        texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-chinese
        texlive-science tesseract-ocr tesseract-ocr-chi-sim
    )
    local package
    local missing=() elevate=()
    for package in "${packages[@]}"; do
        if [[ $(dpkg-query -W -f='${db:Status-Status}' "$package" 2>/dev/null) != installed ]]; then
            missing+=("$package")
        fi
    done
    (( ${#missing[@]} )) || return 0
    if (( EUID != 0 )); then
        elevate=(sudo)
    fi
    "${elevate[@]}" apt-get update
    "${elevate[@]}" apt-get install -y --no-remove --no-install-recommends "${missing[@]}"
}

install_node() {
    local arch checksum archive staging
    if [[ -x $node_dir/bin/node && -x $node_dir/bin/npm ]] &&
        [[ $("$node_dir/bin/node" --version) == "v$node_version" ]]; then
        return
    fi
    # SHA-256 from the official Node.js release SHASUMS256.txt.
    case $(uname -m) in
        x86_64) arch=x64; checksum=e18f625c59096773a08eabc889e41a9b44a265478ca3ad36441b66f8216dde17 ;;
        aarch64) arch=arm64; checksum=1d72b6c0f94bed300f455af7a57c373b1b899cf6768c51176b336a200db5de31 ;;
        *) fail 'Node.js 需要 x86_64 或 arm64。' ;;
    esac
    archive=node-v$node_version-linux-$arch.tar.xz
    staging=$(mktemp -d "$state/node-install.XXXXXXXX")
    (
        cd "$staging"
        curl --fail --location --retry 3 --output "$archive" "https://nodejs.org/dist/v$node_version/$archive"
        printf '%s  %s\n' "$checksum" "$archive" | sha256sum --check -
        /usr/bin/python3.12 -m tarfile --filter data --extract "$archive"
        rm -- "$archive"
    )
    if [[ -e $node_dir ]]; then
        mv -- "$node_dir" "$staging/previous"
    fi
    mv -- "$staging/${archive%.tar.xz}" "$node_dir"
    [[ -d $staging/previous ]] || rmdir "$staging"
}

install_cli() {
    local packages=()
    if ! PATH="$cli/bin:$node_dir/bin:/usr/local/bin:/usr/bin:/bin" codex --version >/dev/null 2>&1; then
        packages+=('@openai/codex')
    fi
    if [[ ! -x $cli/bin/qmd || $("$cli/bin/qmd" --version 2>/dev/null) != "qmd $qmd_version"* ]]; then
        packages+=("@tobilu/qmd@$qmd_version")
    fi
    if (( ${#packages[@]} )); then
        NODE_LLAMA_CPP_SKIP_DOWNLOAD=true npm install --global --prefix "$cli" \
            --no-audit --no-fund --include=optional "${packages[@]}"
        hash -r
    fi
}

configure_qmd() {
    # QMD resolves .qmd/index.yaml before index.yml. Preserve local models and context.
    "$venv/bin/python" - <<'PY'
from pathlib import Path
import shutil
import tempfile
import yaml

root = Path.cwd()
directory = root / ".qmd"
directory.mkdir(exist_ok=True)
config = directory / "index.yaml"
if not config.exists():
    config = directory / "index.yml"
data = yaml.safe_load(config.read_text(encoding="utf-8")) if config.exists() else {}
collections = (data or {}).get("collections", {})
if set(collections) - {"nuclear-knowledge"}:
    raise SystemExit(f"{config} 含有其他集合，请将 Wiki 的项目配置单独存放。")
collection = collections.get("nuclear-knowledge", {})
if collection.get("update"):
    raise SystemExit(f"{config} 中配置了外部更新命令，请先核对该命令。")
target = {"path": str(root / "knowledge"), "pattern": "**/*.md"}
if any(collection.get(key) != value for key, value in target.items()):
    if config.exists():
        with tempfile.NamedTemporaryFile(dir=directory, prefix="index.backup.", delete=False) as backup:
            shutil.copyfile(config, backup.name)
            print("已备份原 QMD 配置", backup.name)
    collection.update(target)
    data = data or {}
    data["collections"] = {"nuclear-knowledge": collection}
    with tempfile.NamedTemporaryFile(dir=directory, mode="w", encoding="utf-8", delete=False) as out:
        yaml.safe_dump(data, out, allow_unicode=True, sort_keys=False)
    Path(out.name).replace(config)
PY
}

append_once() {
    local file=$1 line=$2
    if [[ ! -f $file ]] || ! grep -Fqx -- "$line" "$file"; then
        printf '\n%s\n' "$line" >> "$file"
    fi
}

configure_bash() {
    local profile line temporary
    temporary=$(mktemp "$state/env.XXXXXXXX")
    {
        printf 'export VIRTUAL_ENV=%q\n' "$venv"
        printf 'wiki_path=%q\n' "$venv/bin:$cli/bin:$node_dir/bin"
        printf 'wiki_directory=%q\n' "$wiki_root"
        cat <<'EOF'
case "$PATH:" in
    "$wiki_path:"*) ;;
    *) export PATH="$wiki_path:$PATH" ;;
esac
export PIP_REQUIRE_VIRTUALENV=true
case $- in
    *i*) if [ "$PWD" = "$HOME" ] && [ -d "$wiki_directory" ]; then
             cd "$wiki_directory" || return 1
         fi ;;
esac
unset wiki_path wiki_directory
EOF
    } > "$temporary"
    bash -n "$temporary"
    mv -f -- "$temporary" "$state/env.sh"
    line='[ ! -r ~/.local/share/silicon-graduate/env.sh ] || . ~/.local/share/silicon-graduate/env.sh'
    append_once "$HOME/.bashrc" "$line"
    # Non-interactive login shells can return early from Ubuntu's .bashrc.
    for profile in "$HOME/.bash_profile" "$HOME/.bash_login" "$HOME/.profile"; do
        if [[ -f $profile || $profile == "$HOME/.profile" ]]; then
            append_once "$profile" "$line"
            break
        fi
    done
    # Keep the Markdown and shell variables literal for future Codex sessions.
    # shellcheck disable=SC2016
    append_once AGENTS.local.md 'Ubuntu Wiki 使用 `$HOME/.venvs/wiki/bin/python`。安装 Python 包用该解释器的 `-m pip install`，随后运行 `-m pip check` 并验证实际导入。长期依赖同步到仓库根目录 requirements.txt。非交互任务可先执行 `source "$HOME/.local/share/silicon-graduate/env.sh"`。'
}

check_installation() {
    local tool
    for tool in python python3 pip pip3; do
        [[ $(command -v "$tool") == "$venv/bin/$tool" ]] || fail "$tool 未指向 $venv/bin。"
    done
    for tool in git rg node npm codex qmd pandoc xelatex latexmk biber pdfinfo pdftotext pdftoppm pdffonts tesseract; do
        command -v "$tool" >/dev/null || fail "缺少 $tool。"
    done
    python -m pip check
    python -B - <<'PY'
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import yaml, pymupdf, requests, numpy, scipy, sympy, multipolepdm
from PySide6 import QtWidgets
from system.scripts import wiki_lookup, wiki_refresh

if Path(sys.prefix) != Path(os.environ["VIRTUAL_ENV"]) or sys.version_info[:2] != (3, 12):
    raise SystemExit(f"Python 环境异常 {sys.executable}")
print("Python", sys.executable)
root = Path.cwd()
wiki_refresh._collection(root)
for path, query in (
    (root / wiki_lookup.INDEX, "SELECT count(*) FROM pages"),
    (root / ".qmd/index.sqlite", "SELECT count(*) FROM documents WHERE active=1 AND collection='nuclear-knowledge'"),
):
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        count = db.execute(query).fetchone()[0]
    if not count:
        raise SystemExit(f"空索引 {path}")
    print(f"{path.name} 已索引 {count} 页")
if not (root / wiki_lookup.archive.HOME / "catalog.json").is_file():
    raise SystemExit("缺少本地馆藏目录。")
rendered = subprocess.check_output(
    ["pandoc", "--sandbox", "-f", "gfm+sourcepos", "-t", "html", "--mathml"],
    input="$x^2$\n", text=True)
if "<math" not in rendered:
    raise SystemExit("Pandoc 公式转换失败。")
PY
    node --version
    codex --version
    qmd --version
    python -B -m unittest system.tests.test_wiki_lookup_hook system.tests.test_documents_qa_hook_paths
}

if [[ ${1:-} != --check ]]; then
    mkdir -p "$state"
    exec 9>>"$state/install.lock"
    flock -n 9 || fail '当前用户已有部署任务正在运行。'
    step='安装 Ubuntu 软件包'
    printf '\n%s\n' "$step"
    install_ubuntu_packages

    step='安装 Python 3.12 科研环境'
    printf '\n%s\n' "$step"
    if [[ -e $venv && ! -f $venv/pyvenv.cfg ]]; then
        fail "$venv 已存在且不是 Python 虚拟环境。"
    fi
    /usr/bin/python3.12 -m venv "$venv"
    "$venv/bin/python" -I -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12) or sys.prefix != sys.argv[1])' "$venv" \
        || fail "请检查 $venv 是否为当前用户的 Python 3.12 环境。"
    export VIRTUAL_ENV=$venv PIP_REQUIRE_VIRTUALENV=true
    export PATH="$venv/bin:$cli/bin:$node_dir/bin:$PATH"
    "$venv/bin/python" -m pip install --disable-pip-version-check --retries 4 --timeout 90 -r requirements.txt

    step='安装 Node.js、Codex 和 QMD'
    printf '\n%s\n' "$step"
    install_node
    install_cli

    step='初始化知识检索和本地馆藏'
    printf '\n%s\n' "$step"
    configure_qmd
    python3 -B system/scripts/wiki_lookup.py index
    python3 -B system/scripts/local_literature_archive.py refresh
    qmd update
fi

step='验证工具、索引、文档渲染和钩子'
printf '\n%s\n' "$step"
check_installation
step='配置并验证 Bash 和 Codex 的登录环境'
if [[ ${1:-} != --check ]]; then
    configure_bash
fi
# Expand variables in a new login shell, independently of this installer's PATH.
# shellcheck disable=SC2016
env -u VIRTUAL_ENV -u PIP_REQUIRE_VIRTUALENV PATH=/usr/local/bin:/usr/bin:/bin \
    bash -lc '[[ $VIRTUAL_ENV == "$HOME/.venvs/wiki" && $PIP_REQUIRE_VIRTUALENV == true &&
        $(command -v python3) == "$VIRTUAL_ENV/bin/python3" && $(command -v pip) == "$VIRTUAL_ENV/bin/pip" ]] &&
        command -v codex >/dev/null && command -v qmd >/dev/null' \
    || fail '请检查 Bash 登录启动文件是否加载了 silicon-graduate/env.sh。'
printf '\nWiki 环境检查通过。新开 Bash 后可在 Wiki 目录运行 codex。\n'
printf '当前终端可执行 source ~/.local/share/silicon-graduate/env.sh\n首次使用时按 Codex 提示登录并在 /hooks 核对项目钩子。\n'
