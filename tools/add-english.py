"""Put an English translation into an interview post, next to the Chinese one.

    python -X utf8 tools/add-english.py _posts/<post>.md <english>.txt           # write
    python -X utf8 tools/add-english.py _posts/<post>.md <english>.txt --check   # say what would change

The English lives in the post itself, on the turn it translates (translation_en, pull_en, caption_en,
alt_en, chapter_en), so a turn that is added or moved later takes its English with it. The page-level
words - title, standfirst, summary - go into one `english:` block before parallel_items. The layout
(_layouts/interview-editorial.html) shows the language switch on any post that has that block.

The text file is plain: a line `@<what>` and then the text, up to the next such line.

    @title      @dek      @summary          the page (@from: what it was translated from, if not Japanese)
    @12         turn 12 of parallel_items, counted from 1 (the § number on the page)
    @12.pull    @12.caption    @12.alt    @12.chapter

A blank line in a turn is a paragraph break. Straight quotes are set as curly ones.

Running it again replaces the English that is there. It refuses to write when a turn with an original
has no English, when the file names a turn or a field the post does not have, or when anything but the
English would change in the post's data.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

FIELDS = ("translation", "pull", "caption", "alt", "chapter")
TOP = re.compile(r"^([A-Za-z_]+):")
KEY = re.compile(r"^(?:- |  )([A-Za-z_]+):(.*)$")


def curly(text):
    """' and " as typed -> ’ and “ ” (the markdown renderer does it for turns, not for titles)."""
    text = text.replace("'", "’")
    return re.sub(r'(^|[\s(\[—])"', r"\1“", text, flags=re.M).replace('"', "”")


def read_english(path):
    page, turns, key, buf = {}, {}, None, []

    def flush():
        if key is None:
            return
        text = curly("\n".join(buf).strip())
        if not text:
            sys.exit(f"{path}: @{key} is empty")
        m = re.fullmatch(r"(\d+)(?:\.([a-z]+))?", key)
        box, name = (turns.setdefault(int(m[1]), {}), m[2] or "translation") if m else (page, key)
        if name in box:
            sys.exit(f"{path}: @{key} is there twice")
        box[name] = text

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"@([a-z]+|\d+(?:\.[a-z]+)?)", line.strip())
        if m:
            flush()
            key, buf = m[1], []
        else:
            buf.append(line.rstrip())
    flush()
    return page, turns


def scalar(text, indent):
    """One YAML value: plain where YAML reads it back unchanged, a literal block for paragraphs, else quoted."""
    if "\n" in text:
        pad = " " * indent
        return "|-\n" + "\n".join(pad + l if l else "" for l in text.split("\n"))
    try:
        plain = yaml.safe_load("k: " + text) == {"k": text}
    except yaml.YAMLError:
        plain = False
    if plain:
        return text
    return "'" + text.replace("'", "''") + "'"


def strip_english(lines):
    """The post without any English this tool wrote (supports 0- or 2-space list items)."""
    out, skip, end = [], None, len(lines)
    while end and not lines[end - 1].strip():  # the line end before the closing --- is nobody's
        end -= 1
    for line in lines[:end]:
        if skip is not None:
            if not line.strip() or len(line) - len(line.lstrip(" ")) > skip:
                continue
            skip = None
        if line.startswith("english:"):
            skip = 0
            continue
        m = re.match(r"^( +)(%s)_en:" % "|".join(FIELDS), line)
        if m and len(m.group(1)) in (2, 4):
            skip = len(m.group(1))
            continue
        out.append(line)
    return out + lines[end:]


def list_key_of(data):
    if "parallel_items" in data:
        return "parallel_items"
    if "translation_segments" in data:
        return "translation_segments"
    return None


def without_english(data):
    lkey = list_key_of(data)
    data = {k: v for k, v in data.items() if k != "english"}
    data[lkey] = [{k: v for k, v in it.items() if k not in {f + "_en" for f in FIELDS}}
                  for it in data[lkey]]
    return data


def merge(front, page, turns):
    lines = strip_english(front.split("\n"))
    start = next(i for i, l in enumerate(lines) if l.startswith("parallel_items:") or l.startswith("translation_segments:"))
    head, body, tail = lines[:start], lines[start + 1:], []
    for i, l in enumerate(body):
        if TOP.match(l):
            body, tail = body[:i], body[i:]
            break
    block = ["english:"]
    for k in page:
        block += f"  {k}: {scalar(page[k], 4)}".split("\n")
    while body and not body[-1].strip():  # the line end before the closing ---, not part of the last turn
        tail.insert(0, body.pop())

    first_item = next((l for l in body if re.match(r"^ *- ", l)), "- ")
    base_pad = len(first_item) - len(first_item.lstrip(" "))
    item_prefix = " " * base_pad + "- "
    field_pad = base_pad + 2
    item_key_re = re.compile(r"^(?:%s|%s)([A-Za-z_]+):(.*)$" % (re.escape(item_prefix), " " * field_pad))

    out, n, pending = [], 0, None

    def settle():
        nonlocal pending
        if pending:
            out.extend(pending)
            pending = None

    for line in body:
        m = item_key_re.match(line)
        is_new_item = line.startswith(item_prefix)
        if m or is_new_item:
            settle()
            if is_new_item:
                n += 1
            text = m and turns.get(n, {}).get(m[1])
            if text:
                pad_str = " " * field_pad
                pending = f"{pad_str}{m[1]}_en: {scalar(text, field_pad + 2)}".split("\n")
        out.append(line)
    settle()
    return "\n".join(head + block + lines[start:start + 1] + out + tail)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("post")
    ap.add_argument("english")
    ap.add_argument("--check", action="store_true", help="report only, write nothing")
    args = ap.parse_args()

    post = Path(args.post)
    raw = post.read_bytes().decode("utf-8")
    eol = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    _, front, rest = text.split("---\n", 2)
    before = yaml.safe_load(front)
    lkey = list_key_of(before)
    items = (before.get(lkey) if lkey else None) or sys.exit(f"{post}: no parallel_items or translation_segments")
    page, turns = read_english(args.english)

    problems = [f"the page has no @{k}" for k in ("title", "dek") if k not in page]
    for i, it in enumerate(items, 1):
        have = turns.get(i, {})
        if it.get("translation") and "translation" not in have:
            problems.append(f"@{i} has no English: {str(it['translation'])[:40]}")
        problems += [f"@{i}.{k} has no English" for k in ("pull", "caption", "chapter") if it.get(k) and k not in have]
        problems += [f"@{i}.{k}: the post has no such field there" for k in have if k not in it]
        zh, en = (len(re.split(r"\n\s*\n", str(t))) for t in (it.get("translation") or "", have.get("translation") or ""))
        if zh != en:
            print(f"  note: @{i} has {zh} paragraph(s) in Chinese and {en} in English")
    problems += [f"@{i}: the post has {len(items)} turns" for i in turns if not 1 <= i <= len(items)]
    if problems:
        sys.exit("\n".join([f"{post.name}: not written"] + ["  " + p for p in problems]))

    merged = merge(front, page, turns)
    if not merged.endswith("\n"):
        sys.exit(f"{post.name}: not written - the front matter would run into the closing ---")
    after = yaml.safe_load(merged)
    if without_english(after) != without_english(before):
        sys.exit(f"{post.name}: not written - something other than the English would change")
    wanted = [{f + "_en": t for f, t in turns.get(i, {}).items()} for i in range(1, len(items) + 1)]
    got = [{k: v for k, v in it.items() if k.endswith("_en")} for it in after[lkey]]
    if got != wanted or after["english"] != page:
        sys.exit(f"{post.name}: not written - the English would not read back as it was given")

    words = sum(len(t.get("translation", "").split()) for t in turns.values())
    print(f"{post.name}: {len(items)} turns, {words:,} English words" + (" (check only)" if args.check else ""))
    if not args.check:
        with open(post, "w", encoding="utf-8", newline="") as f:
            f.write(("---\n" + merged + "---\n" + rest).replace("\n", eol))


if __name__ == "__main__":
    main()
