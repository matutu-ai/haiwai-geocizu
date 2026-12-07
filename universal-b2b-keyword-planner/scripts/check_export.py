"""Validate a plain keyword export or the fenced text exports in a Markdown file."""
import argparse
from pathlib import Path
import re
import sys


def check_block(block):
    lines = [line.strip() for line in block.splitlines() if line.strip()]
    if len(lines) < 3 or not re.fullmatch(r"核心词(?:（1个）)?", lines[0]):
        raise ValueError("需要一个核心词标题和一行核心词")
    count = re.fullmatch(r"(\d+)个细分词|细分词（(\d+)个）", lines[2])
    if not count:
        raise ValueError("需要包含实际数量的细分词标题")
    expected = int(count.group(1) or count.group(2))
    if len(lines[3:]) != expected:
        raise ValueError(f"标题 {expected} 个，实际 {len(lines[3:])} 个细分词")
    seen = set()
    for line in [lines[1], *lines[3:]]:
        fields = [part.strip() for part in line.split("｜")]
        if len(fields) != 2 or not re.search("[A-Za-z]", fields[0]) or not re.search("[一-鿿]", fields[1]):
            raise ValueError(f"需要 英文关键词｜中文含义：{line}")
        if re.match(r"^(?:[-*]\s|\d+[.)、]\s*)", fields[0]):
            raise ValueError(f"请去掉编号或项目符号：{line}")
        term = " ".join(fields[0].casefold().split())
        if term in seen:
            raise ValueError(f"关键词重复：{fields[0]}")
        seen.add(term)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="UTF-8 Markdown or plain text; defaults to stdin")
    args = parser.parse_args()
    try:
        text = args.file.read_text(encoding="utf-8-sig") if args.file else sys.stdin.read()
        blocks = re.findall(r"^```text[ \t]*\n(.*?)^```[ \t]*$", text, re.M | re.S)
        for block in blocks or [text]:
            check_block(block)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print("词表数量与格式检查通过")


if __name__ == "__main__":
    main()
