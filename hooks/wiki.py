"""Cả wiki là 1 trang docs/index.md. Lúc build, xuất thêm wiki.json để app Tube Radar đọc cùng nội dung."""
import html
import json
import re
from pathlib import Path

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.utils.meta import get_data

# Cú pháp chỉ web hiểu, app không hiện được
WEB_ONLY = re.compile(r"^\s*(!!!|\?\?\?|===|:::)", re.M)
ID = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def split_sections(body):
    """[(tên mục, chữ)], phần trước mục đầu có tên rỗng. Dòng ## trong khối code không tính."""
    out, fence = [("", [])], False
    for line in body.split("\n"):
        if re.match(r"\s*```", line):
            fence = not fence
        m = None if fence else re.match(r"##\s+(.+?)\s*$", line)
        if m:
            out.append((m.group(1), []))
        else:
            out[-1][1].append(line)
    return [(name, "\n".join(lines)) for name, lines in out]


def read_quiz(config, ids):
    """quiz.yml → {id bài: [câu hỏi]}. Sai thì dừng build."""
    path = Path(config["config_file_path"]).parent / "quiz.yml"
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out = {}
    for lid, items in raw.items():
        if lid not in ids:
            raise PluginError(f"quiz.yml: không có bài nào id '{lid}'")
        out[lid] = []
        for n, q in enumerate(items or [], 1):
            ask, why = str(q.get("hoi") or "").strip(), str(q.get("vi_sao") or "").strip()
            options = [str(x).strip() for x in q.get("chon") or []]
            right = "ABCD".find(str(q.get("dung") or "?"))
            if not ask or not why or not 2 <= len(options) <= 4 or not all(options) or len(set(options)) != len(options):
                raise PluginError(f"quiz.yml: bài '{lid}' câu {n} thiếu hoi, vi_sao hoặc chon (2 tới 4 lựa chọn khác nhau)")
            if not 0 <= right < len(options):
                raise PluginError(f"quiz.yml: bài '{lid}' câu {n}: dung phải là chữ của một lựa chọn")
            out[lid].append({"q": ask, "options": options, "answer": right, "why": why})
    return out


def quiz_html(items):
    """Trắc nghiệm trên web: bấm vào mới hiện đáp án."""
    rows = []
    for q in items:
        opts = "".join(f"<li>{html.escape(x)}</li>" for x in q["options"])
        answer = f"{'ABCD'[q['answer']]}. {html.escape(q['options'][q['answer']])}"
        rows.append(f'<li><p>{html.escape(q["q"])}</p><ol type="A">{opts}</ol><details><summary>Xem đáp án</summary><p><strong>{answer}</strong></p><p>{html.escape(q["why"])}</p></details></li>')
    return f'**Trắc nghiệm**\n\n<ol class="quiz">{"".join(rows)}</ol>\n'


def read_lessons(config, meta, body):
    """Danh sách `bai` ở đầu trang → bài học cho app. Sai thì dừng build."""
    names = [name for name, _ in split_sections(body) if name]
    lessons, ids, used = [], set(), set()
    for b in meta.get("bai") or []:
        lid, section, task = (str(b.get(k) or "").strip() for k in ("id", "muc", "viec"))
        minutes = b.get("phut")
        if not ID.fullmatch(lid):
            raise PluginError(f"index.md: id bài '{lid}' chỉ được có chữ thường không dấu, số, gạch nối")
        if lid in ids:
            raise PluginError(f"index.md: trùng id bài '{lid}'")
        if section in used or names.count(section) != 1:
            raise PluginError(f"index.md: bài '{lid}' phải khớp đúng một mục ## tên '{section}'")
        if not task or not isinstance(minutes, int) or minutes < 1:
            raise PluginError(f"index.md: bài '{lid}' thiếu viec hoặc phut")
        icon = str(b.get("icon") or "").strip()
        if icon and not (ID.fullmatch(icon) and Path(config["docs_dir"], "images/icons", f"{icon}.svg").is_file()):
            raise PluginError(f"index.md: bài '{lid}' không có file docs/images/icons/{icon}.svg")
        ids.add(lid)
        used.add(section)
        lessons.append({"id": lid, "section": section, "minutes": minutes, "task": task, "open": str(b.get("mo") or ""),
                        "icon": f"{config['site_url']}images/icons/{icon}.svg" if icon else ""})
    quiz = read_quiz(config, ids)
    return [{**x, "quiz": quiz.get(x["id"], [])} for x in lessons]


def on_post_build(config):
    body, meta = get_data(Path(config["docs_dir"], "index.md").read_text(encoding="utf-8"))
    missing = [k for k in ("title", "mo_ta", "cap_nhat") if not meta.get(k)]
    if missing:
        raise PluginError(f"index.md: thiếu {', '.join(missing)} ở đầu trang")
    if WEB_ONLY.search(body):
        raise PluginError("index.md: có cú pháp !!! / ??? / === / ::: mà app không hiện được, dùng Markdown thường")
    lessons = read_lessons(config, meta, body)
    # Ảnh đường dẫn tương đối → link đầy đủ để app tải được
    body = re.sub(r"(!\[[^\]]*\]\()(?!https?:)(?:\./)?", lambda m: m.group(1) + config["site_url"], body)
    data = {"version": 3, "title": str(meta["title"]), "summary": str(meta["mo_ta"]), "updated": str(meta["cap_nhat"]), "body": body.strip(), "lessons": lessons}
    Path(config["site_dir"], "wiki.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def on_page_markdown(markdown, page, config, files):
    tasks = {x["section"]: x for x in read_lessons(config, page.meta, markdown)}
    parts = []
    for name, text in split_sections(markdown):
        if name:
            parts.append(f"## {name}\n{text.rstrip()}\n")
            if name in tasks:
                parts.append(f"**Việc làm:** {tasks[name]['task']}\n")
                if tasks[name]["quiz"]:
                    parts.append(quiz_html(tasks[name]["quiz"]))
        else:
            parts.append(text)
    return f"{page.meta['mo_ta']} Cập nhật {page.meta['cap_nhat']}.\n\n" + "\n".join(parts)
