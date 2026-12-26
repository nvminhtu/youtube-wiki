"""Đọc phần đầu (front matter) của từng bài trong docs/ rồi tự sinh: menu, danh sách bài ở trang chủ, wiki.json cho app."""
import json
import re
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.utils.meta import get_data

NEED = ("title", "mo_ta", "nhom", "thu_tu", "cap_nhat")
# Cú pháp chỉ web hiểu, app không hiện được
WEB_ONLY = re.compile(r"^\s*(!!!|\?\?\?|===|:::)", re.M)


def read_pages(docs_dir):
    pages = []
    for f in sorted(Path(docs_dir).glob("*.md")):
        if f.name == "index.md":
            continue
        body, meta = get_data(f.read_text(encoding="utf-8"))
        missing = [k for k in NEED if meta.get(k) in (None, "")]
        if missing:
            raise PluginError(f"{f.name}: thiếu {', '.join(missing)} ở đầu bài")
        if not re.fullmatch(r"[a-z0-9-]+", f.stem):
            raise PluginError(f"{f.name}: tên file chỉ dùng chữ thường không dấu, số và gạch ngang")
        if WEB_ONLY.search(body):
            raise PluginError(f"{f.name}: có cú pháp !!! / ??? / === / ::: mà app không hiện được, dùng Markdown thường")
        pages.append({
            "slug": f.stem, "title": str(meta["title"]), "summary": str(meta["mo_ta"]), "group": str(meta["nhom"]),
            "order": int(meta["thu_tu"]), "updated": str(meta["cap_nhat"]), "body": body.strip(),
        })
    return sorted(pages, key=lambda p: (p["order"], p["slug"]))


def grouped(pages):
    out = {}
    for p in pages:
        out.setdefault(p["group"], []).append(p)
    return out


def on_config(config):
    pages = read_pages(config["docs_dir"])
    config["nav"] = [{"Trang chủ": "index.md"}] + [
        {g: [{p["title"]: f"{p['slug']}.md"} for p in ps]} for g, ps in grouped(pages).items()
    ]
    return config


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "index.md":
        blocks = []
        for g, ps in grouped(read_pages(config["docs_dir"])).items():
            blocks.append(f"## {g}\n\n" + "\n".join(f"- **[{p['title']}]({p['slug']}.md)**: {p['summary']}" for p in ps))
        return markdown.replace("<!-- danh-sach-bai -->", "\n\n".join(blocks))
    return f"*{page.meta['mo_ta']}*\n\n{markdown}\n\n---\n\nCập nhật {page.meta['cap_nhat']}"


def on_post_build(config):
    site = config["site_url"]
    pages = read_pages(config["docs_dir"])
    for p in pages:
        # Ảnh đường dẫn tương đối → link đầy đủ để app tải được
        p["body"] = re.sub(r"(!\[[^\]]*\]\()(?!https?:)(?:\./)?", lambda m: m.group(1) + site, p["body"])
        del p["order"]
    data = {"version": 1, "updated": max((p["updated"] for p in pages), default=""), "pages": pages}
    Path(config["site_dir"], "wiki.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
