#!/usr/bin/env python3
"""Build standalone WorkBuddy archives from one client. No network access."""

import argparse
import hashlib
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "tooling/templates"
COMMON = ("LICENSE", "scripts/cli.mjs", "references/billing.md")
# Explicit public file list. Never package a directory, local settings or git files.
EXTRAS = {
    "talenlabs": (),
    "social-comment-insight-pro": (
        "references/feishu.md", "scripts/analyze.py",
        "scripts/check-link.mjs", "scripts/feishu.py",
    ),
    "talen-douyin-radar": ("scripts/rank.mjs",),
    "talen-creator-budget": ("scripts/compare.mjs",),
    "talen-subtitle-kit": ("scripts/subtitles.mjs",),
    "talen-hot-digest": ("scripts/digest.mjs",),
    "talen-xhs-keywords": ("scripts/keywords.mjs",),
    "talen-channels-research": ("scripts/benchmark.mjs",),
    "talen-account-benchmark": ("scripts/benchmark.mjs",),
    "talen-bili-learning": ("scripts/timeline.mjs",),
    "talen-global-video": ("scripts/topics.mjs",),
    "talen-media-report": ("scripts/delta.mjs",),
    "talen-live-scout": ("scripts/scout.mjs",),
}
PRIVATE = re.compile(
    r"/Users/[^/\s]+/|/home/[^/\s]+/|[A-Z]:\\Users\\[^\\]+\\"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:sk-|trl_wb_|gh[pousr]_|github_pat_)[\w-]{16,}"
    r"|(?:TALEN_API_KEY|FEISHU_APP_SECRET|app_secret|api_key)[\"']?\s*[:=]\s*[\"']?[\w.-]{16,}"
    r"|Bearer\s+[A-Za-z0-9._-]{20,}", re.I,
)


def public_file(path):
    if ROOT not in path.resolve().parents or path.is_symlink():
        raise ValueError(f"Invalid public file: {path.name}")
    data = path.read_bytes()
    if not data.strip() or PRIVATE.search(data.decode("utf-8")):
        raise ValueError(f"Empty file or possible private data: {path.relative_to(ROOT)}")
    return data


def fragments(billing):
    # Only add exact amounts to short descriptions when stated in the shared policy.
    # A wording change must never leave a stale default amount on the market page.
    trial = re.search(r"(?:共享一次|一次性赠送)\s*([0-9,]+)\s*点", billing)
    monthly = re.search(r"每月(?:免费|赠送)?\s*([0-9,]+)\s*点", billing)
    summary = "在线查询按官网扣点。同设备共享一次免注册试用，注册后每月有免费点数。"
    if trial and monthly:
        summary = f"在线查询按官网扣点。同设备免注册共享一次 {trial[1]} 点，注册后每月免费 {monthly[1]} 点。"
    plans = re.search(r"\((https://api\.talenlabs\.com/[^\s)]+/plans)\)", billing)
    wechat = re.search(r"微信\s*([a-zA-Z0-9_-]+)", billing)
    contact = "用量规则中的官网套餐链接和微信号"
    if plans and wechat:
        contact = f"[官网套餐]({plans[1]})和微信 {wechat[1]}"
    return {
        "query": public_file(TEMPLATES / "query.md.in").decode().strip(),
        "trial": f"免注册赠送 {trial[1]} 点" if trial else "免注册可试用",
        "summary": summary,
        "billing": f"执行[用量规则](references/billing.md)。点数不足或成功后余量为零时，务必显示剩余点数、{contact}，不得自动充值。",
    }


def skill_text(slug, fields):
    text = public_file(TEMPLATES / slug / "SKILL.md.in").decode()
    if slug == "talenlabs":
        # The full product uses the GitHub instructions with WorkBuddy discovery metadata.
        body = public_file(ROOT / "SKILL.md").decode().split("\n---\n", 1)[1]
        text = text.split("\n---\n", 1)[0] + "\n---\n" + body
    text = re.sub(r"{{(\w+)}}", lambda m: fields[m[1]], text)
    if not text.startswith(f"---\nname: {slug}\n") or not re.search(r"(?m)^version: \d+\.\d+\.\d+$", text):
        raise ValueError(f"Check name and version for {slug}")
    if "{{" in text or "references/billing.md" not in text:
        raise ValueError(f"Incomplete template for {slug}")
    return text.encode()


def archive(dest, slug, files):
    with ZipFile(dest, "w", compression=ZIP_DEFLATED) as package:
        for name, data in sorted(files.items()):
            # ZipInfo's fixed date, fixed permissions and stable order omit host metadata.
            member = ZipInfo(f"{slug}/{name}")
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            package.writestr(member, data, compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as package:
        if dest.stat().st_size > 3_000_000 or package.testzip():
            raise ValueError(f"Invalid WorkBuddy archive: {slug}")


def build(output):
    shared = {name: public_file(ROOT / name) for name in COMMON}
    website = public_file(ROOT / "references/website.md")
    fields = fragments(shared["references/billing.md"].decode())
    output.mkdir(parents=True, exist_ok=True)
    # Stage every package before replacing any previous archives.
    with TemporaryDirectory(dir=output) as tmp:
        for slug, names in EXTRAS.items():
            files = {**shared, "SKILL.md": skill_text(slug, fields)}
            if slug == "talenlabs":
                files["references/website.md"] = website
                for item in ("references/protocols.md", "references/routing.md",
                             "references/transcription.md", "scripts/estimate-transcript.mjs"):
                    files[item] = public_file(ROOT / item)
            for name in names:
                files[name] = public_file(TEMPLATES / slug / name)
            archive(Path(tmp) / f"{slug}.zip", slug, files)
        for slug in EXTRAS:
            filename = f"{slug}.zip"
            src = Path(tmp) / filename
            digest = hashlib.sha256(src.read_bytes()).hexdigest()
            src.replace(output / filename)
            print(f"{digest}  {filename}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="directory for the five WorkBuddy ZIP files")
    build(parser.parse_args().output)
