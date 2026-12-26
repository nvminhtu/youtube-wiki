"""Cả wiki là 1 trang docs/index.md. Lúc build, xuất thêm wiki.json để app Tube Radar đọc cùng nội dung."""
import json
import re
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.utils.meta import get_data

# Cú pháp chỉ web hiểu, app không hiện được
WEB_ONLY = re.compile(r"^\s*(!!!|\?\?\?|===|:::)", re.M)


def on_post_build(config):
    body, meta = get_data(Path(config["docs_dir"], "index.md").read_text(encoding="utf-8"))
    missing = [k for k in ("title", "mo_ta", "cap_nhat") if not meta.get(k)]
    if missing:
        raise PluginError(f"index.md: thiếu {', '.join(missing)} ở đầu trang")
    if WEB_ONLY.search(body):
        raise PluginError("index.md: có cú pháp !!! / ??? / === / ::: mà app không hiện được, dùng Markdown thường")
    # Ảnh đường dẫn tương đối → link đầy đủ để app tải được
    body = re.sub(r"(!\[[^\]]*\]\()(?!https?:)(?:\./)?", lambda m: m.group(1) + config["site_url"], body)
    data = {"version": 2, "title": str(meta["title"]), "summary": str(meta["mo_ta"]), "updated": str(meta["cap_nhat"]), "body": body.strip()}
    Path(config["site_dir"], "wiki.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def on_page_markdown(markdown, page, config, files):
    return f"{page.meta['mo_ta']} Cập nhật {page.meta['cap_nhat']}.\n\n{markdown}"
