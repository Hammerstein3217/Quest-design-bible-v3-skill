#!/usr/bin/env python3
"""Validate a quest's references and render an offline reading copy (Python 3.8+)."""

import argparse
import json
import re
from html import escape
from pathlib import Path
from string import Template

LAYOUT = Path(__file__).resolve().parents[1] / "assets" / "quest.html"
STOP = {"END": "结束", "FAIL": "失败"}


def require(test, message):
    if not test:
        raise ValueError(message)


def fields(obj, required, optional, where):
    require(isinstance(obj, dict), f"{where} 应为对象")
    missing = set(required.split()) - obj.keys()
    extra = obj.keys() - set((required + " " + optional).split())
    require(not missing, f"{where} 缺少 {sorted(missing)}")
    require(not extra, f"{where} 未知字段 {sorted(extra)}")


def string(value, where):
    require(isinstance(value, str) and value.strip(), f"{where} 需要非空文字")


def rows(value, where, length):
    require(isinstance(value, list), f"{where} 应为数组")
    for row in value:
        require(isinstance(row, list) and len(row) == length, f"{where} 每项应有 {length} 列")
        for item in row:
            string(item, where)
        yield row


def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, f"JSON 字段重复 {key}")
        out[key] = value
    return out


def validate(data):
    fields(data, "title premise nodes", "context entries space pacing checks", "任务")
    for key in ("title", "premise", "context"):
        if key in data:
            string(data[key], key)
    nodes = data["nodes"]
    require(isinstance(nodes, list) and nodes, "nodes 至少需要一个节点")
    graph = {}
    for node in nodes:
        fields(node, "id title body exits", "place production", "节点")
        for key in ("id", "title", "body", "place"):
            if key in node:
                string(node[key], key)
        tag = node["id"]
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", tag) and tag not in STOP,
                f"节点 ID 不合法 {tag}")
        require(tag not in graph, f"节点 ID 重复 {tag}")
        graph[tag] = set()
        require(node["exits"], f"{tag} 缺少去向")
        for condition, target in rows(node["exits"], tag + " exits", 2):
            graph[tag].add(target)
        for _ in rows(node.get("production", []), tag + " production", 2):
            pass
    for tag, targets in graph.items():
        unknown = targets - graph.keys() - STOP.keys()
        require(not unknown, f"{tag} 指向不存在的节点 {sorted(unknown)}")

    entries = data.get("entries", [nodes[0]["id"]])
    require(isinstance(entries, list) and entries, "entries 应为非空数组")
    for tag in entries:
        string(tag, "入口")
        require(tag in graph, f"找不到入口 {tag}")
    reached = set()
    pending = entries.copy()
    while pending:
        tag = pending.pop()
        if tag not in reached and tag in graph:
            reached.add(tag)
            pending.extend(graph[tag])
    require(reached == graph.keys(), f"从入口不可达 {sorted(graph.keys() - reached)}")

    for src, relation, dest, note, tag in rows(data.get("space", []), "space", 5):
        require(tag in graph, f"空间引用不存在 {tag}")
    pacing = data.get("pacing", [])
    require(isinstance(pacing, list), "pacing 应为数组")
    for path in pacing:
        fields(path, "name beats", "", "节奏路径")
        string(path["name"], "路径名")
        require(path["beats"], "节奏路径为空")
        prev = None
        for tag, note in rows(path["beats"], "beats", 2):
            require(tag in graph, f"节奏引用不存在 {tag}")
            if prev:
                require(tag in graph[prev], f"节奏路径缺少连线 {prev} → {tag}")
            prev = tag
    for _ in rows(data.get("checks", []), "checks", 2):
        pass


def jump(tag, label=None):
    return f'<a href="#node-{tag}">{escape(label or tag)}</a>'


def facts(items):
    return '<dl>' + ''.join(
        f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>'
        for label, value in items) + '</dl>'


def render(data):
    validate(data)
    nodes = data["nodes"]
    starts = set(data.get("entries", [nodes[0]["id"]]))
    index, scenes, more = [], [], []
    for node in nodes:
        tag = node["id"]
        title = escape(node["title"])
        place = escape(node.get("place", ""))
        start = '<span>起点</span>' if tag in starts else ''
        index.append(f'<li><a href="#node-{tag}"><b>{tag}</b>{title}</a></li>')
        text = ''.join(f'<p>{escape(line)}</p>' for line in node["body"].splitlines() if line.strip())
        edges = []
        for condition, target in node["exits"]:
            to = escape(STOP[target]) if target in STOP else jump(target)
            edges.append(f'<li>{escape(condition)} <strong>→ {to}</strong></li>')
        notes = ''
        if node.get("production"):
            notes = ('<details><summary>制作说明</summary>' +
                     facts(node["production"]) + '</details>')
        scenes.append(f'<article id="node-{tag}" tabindex="-1"><div class="loc">'
                      f'<b>{tag}</b>{start}{place}</div><h2>{title}</h2>{text}'
                      f'<ul class="edges">{"".join(edges)}</ul>{notes}</article>')

    if data.get("space"):
        index.append('<li><a href="#space">空间关系</a></li>')
        links = ''.join(
            f'<a class="link" href="#node-{tag}"><span>{escape(src)}</span>'
            f'<em>{escape(rel)}</em><span>{escape(dest)}</span>'
            f'<small>{escape(note)} · {tag}</small></a>'
            for src, rel, dest, note, tag in data["space"])
        more.append(f'<section id="space"><h2>空间关系</h2>{links}</section>')
    if data.get("pacing"):
        index.append('<li><a href="#pace">路径与节奏</a></li>')
        tracks = []
        for route in data["pacing"]:
            beats = ''.join(f'<a href="#node-{tag}"><b>{tag}</b>{escape(note)}</a>'
                            for tag, note in route["beats"])
            tracks.append(f'<h3>{escape(route["name"])}</h3><div class="beats">{beats}</div>')
        more.append(f'<section id="pace"><h2>路径与节奏</h2>{"".join(tracks)}</section>')
    if data.get("checks"):
        index.append('<li><a href="#test">复核与试走</a></li>')
        more.append(f'<section id="test"><h2>复核与试走</h2>{facts(data["checks"])}</section>')
    return Template(LAYOUT.read_text(encoding="utf-8")).substitute(
        title=escape(data["title"]), premise=escape(data["premise"]),
        context=escape(data.get("context", "")), index=''.join(index),
        scenes='\n'.join(scenes + more))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path, nargs="?", help="omit to check only")
    args = parser.parse_args()
    try:
        data = json.loads(args.source.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        if args.output is None:
            validate(data)
            print("节点与引用检查通过")
        else:
            require(args.output.suffix.lower() in (".html", ".htm"), "输出应为 HTML")
            require(args.source.resolve() != args.output.resolve(), "不能覆盖输入")
            args.output.write_text(render(data), encoding="utf-8")
            print(args.output)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
