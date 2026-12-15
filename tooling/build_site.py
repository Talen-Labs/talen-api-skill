#!/usr/bin/env python3
"""Render only the public legacy Agent downloads, from a single core checkout."""

import argparse
import hashlib
import io
import re
import zipfile
from pathlib import Path

SKILL = "talen-social-tools"
GITHUB = "https://github.com/Talen-Labs/talen-api-skill"
# The legacy MCP examples are public templates. Never publish an edited local credential.
PUBLIC_CONFIG = {
    "codex.toml": "f27a4085652ed7243d666bc3640d427b4b1269e3a570f7bb6bc82c8ef4d885f0",
    "workbuddy.json": "4777c250710bb50e04c5cc034514ca1146bad80bc959cd7766a8806c4997b4e3",
}
COMPATIBILITY = """## 官网下载版与现有接入

官网版沿用 `talen-social-tools` 目录。将 [cli.mjs](https://api.talenlabs.com/api-hub/agent/cli.mjs) 和本文件放在同一目录，命令从该目录运行。已安装同一版本的 GitHub 技能时，无需重复安装。

- 本地运行需要 Node.js 18.12 或更高版本。按平台、数据源、一级或二级分类查接口时，给 `discover` 传 `--platform`、`--provider`、`--category-l1` 或 `--category-l2`。用 `inspect -p 平台 -e /接口 -i '{}'` 核对参数。作品和账号编号按字符串传入。读取作品详情、账号资料或处理公开音频时先看当前接口、计价单位和授权条件。
- 凭据仅在本机配置。远程 MCP 使用 `https://api.talenlabs.com/api-hub/mcp`，本地 stdio 使用 `node`、`cli.mjs` 的绝对路径及 `mcp`。MCP 需要已授权的账号，未登录试用走本地 CLI。支持旧版人民币限价的接口仅在用户明确选择时使用 `--max-cny`，不能与 `--max-points` 混用。
- REST 请求使用 `https://api.talenlabs.com/api-hub` 作为根地址。普通接口调用 `/v1/tools/discover`、`/v1/tools/inspect` 和 `/v1/tools/run`。查询已提交的普通任务用 `/v1/tools/runs/<runId>`，官网任务使用 `site-status`。在同一账号查询历史用 `node cli.mjs runs --scope all`。保留任务编号和幂等键，勿因超时重复提交。
"""

GUIDE = """# 在 AI 助手中使用 TalenLabs

## 直接用技能

解压后把 `talen-social-tools` 整个文件夹交给支持本地技能的客户端。该文件夹包含 `SKILL.md` 和 `cli.mjs`。本地运行需要 Node.js 18.12 或更高版本。在 WorkBuddy 电脑端可直接[下载单技能包](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talenlabs.zip)，进入「技能 → 添加技能 → 上传技能」导入。两种安装方式选择一种即可。

可以先问「请用 TalenLabs 查看支持哪些查询，先别执行」。也可在技能目录运行 `node cli.mjs catalog` 查看工具，运行 `node cli.mjs plans` 查看当前套餐。查询公开链接时先预估本次用量，再在预算内执行。官网任务与普通 API 的示例及查进度方式见技能说明。

## 连接 MCP

远程 MCP 选择 Streamable HTTP，地址为 `https://api.talenlabs.com/api-hub/mcp`。使用客户端支持的 OAuth 登录，或在私有配置里绑定本人的 [API Key](https://api.talenlabs.com/api-hub/console/token)。本地 CLI 的免注册试用和远程 MCP 授权是两种接入方式。

- 在 Codex 中参考 `codex.toml`。配置环境变量 `TALEN_API_KEY` 后也可使用 `codex mcp add talen --url https://api.talenlabs.com/api-hub/mcp --bearer-token-env-var TALEN_API_KEY`。
- 允许导入远程 MCP 的 WorkBuddy 版本可参考 `workbuddy.json`。只在自己的私有配置里替换占位文本，保留 `Bearer ` 前缀和空格。保留现有的其他连接。
- 只支持本地命令的客户端使用 stdio，启动命令为 `node`，两个参数依次是 `cli.mjs` 的绝对路径和 `mcp`。在客户端给该进程配置 `TALEN_API_KEY`。
"""


def read_public(root, path):
    source = root / path
    if source.resolve() != source or not source.is_file():
        raise ValueError("Expected a regular release file: " + str(source))
    return source.read_bytes()


def flatten(text):
    """The public /SKILL.md URL has no adjacent references/ or scripts/ routes."""
    text = text.replace("scripts/cli.mjs", "cli.mjs")
    text = text.replace("`scripts/estimate-transcript.mjs`",
                        "[GitHub 版的离线估算脚本](" + GITHUB + "/blob/main/scripts/estimate-transcript.mjs)")
    return re.sub(r"\]\((?:\./)?((?:references|guides|scripts)/[^)]+)\)",
                  r"](" + GITHUB + r"/blob/main/\1)", text)


def heading(text):
    title, sep, body = text.partition("\n")
    if not (title.startswith("# ") and sep):
        raise ValueError("Expected a Markdown title in each shared reference")
    return "## " + title[2:] + "\n\n" + body.strip("\n") + "\n"


def render_docs(repo):
    main, billing, tasks = [read_public(repo, path).decode("utf-8")
                            for path in ("SKILL.md", "references/billing.md", "references/website.md")]
    if not main.startswith("---\n") or "\n---\n" not in main[4:]:
        raise ValueError("SKILL.md needs YAML front matter")
    meta, body = main[4:].split("\n---\n", 1)
    meta, replacements = re.subn(r"(?m)^name:.*$", "name: " + SKILL, meta)
    if replacements != 1:
        raise ValueError("Expected one skill name")
    shared = []
    for key, ref in (("billing", billing), ("website", tasks)):
        section = heading(ref)
        body = re.sub(r"\]\((?:\./)?references/" + key + r"\.md\)", "](#" + section.splitlines()[0][3:] + ")", body)
        shared.append(section)
    skill = "---\n" + meta + "\n---\n\n" + body.strip() + "\n\n"
    skill += COMPATIBILITY + "\n" + "\n".join(shared)
    return flatten(skill).encode(), flatten(GUIDE + "\n" + shared[0]).encode()


def build_site(agent, repo, output):
    agent, repo, output = map(lambda p: Path(p).resolve(), (agent, repo, output))
    if output in (agent, repo) or (output.exists() and any(output.iterdir())):
        raise ValueError("Use a new, empty output directory")
    cli = read_public(repo, "scripts/cli.mjs")
    docs, guide = render_docs(repo)
    files = {"接入说明.md": guide}
    for name, sha in PUBLIC_CONFIG.items():
        payload = read_public(agent, "connect/" + name)
        if hashlib.sha256(payload).hexdigest() != sha:
            raise ValueError("Check that this template is public before changing its hash: " + name)
        files[name] = payload
    files[SKILL + "/SKILL.md"] = docs
    files[SKILL + "/cli.mjs"] = cli
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as z:
        for name, data in files.items():
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    output.mkdir(parents=True, exist_ok=True)
    (output / "connect").mkdir()
    for name, data in (("cli.mjs", cli), ("SKILL.md", docs), ("connect/接入说明.md", guide),
                       ("talen-agent.zip", archive.getvalue())):
        with (output / name).open("xb") as file:
            file.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("agent", "repo", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    build_site(args.agent, args.repo, args.output)
