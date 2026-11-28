"""Offline HTML parsing helpers for synthetic fixtures; no live fetching."""
from html.parser import HTMLParser
from urllib.parse import urljoin

SOURCE_BASE = "https://navegamaisempregos.empregaja.org"


class _Node:
    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.parent = parent
        self.children = []
        self.parts = []
        if parent:
            parent.children.append(self)

    def text(self):
        chunks = list(self.parts)
        for child in self.children:
            chunks.append(child.text())
        return " ".join(" ".join(chunks).split())


class _TreeParser(HTMLParser):
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node("root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = _Node(tag, attrs, self.stack[-1])
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        _Node(tag, attrs, self.stack[-1])

    def handle_endtag(self, tag):
        for idx in range(len(self.stack) - 1, 0, -1):
            if self.stack[idx].tag == tag:
                del self.stack[idx:]
                break

    def handle_data(self, data):
        self.stack[-1].parts.append(data)


def parse_job_links(html: str, base_url: str = SOURCE_BASE) -> list[dict]:
    """Extract job-link records from HTML, using nearest article/list/div container."""
    parser = _TreeParser()
    parser.feed(html)
    records = []
    for node in _walk(parser.root):
        if node.tag != "a":
            continue
        href = node.attrs.get("href", "")
        if "/oportunidade/" not in href:
            continue
        title = node.text()
        container = node
        while container.parent and container.tag not in {"article", "li", "div"}:
            container = container.parent
        text = container.text()
        records.append({
            "title": title or None,
            "url": urljoin(base_url, href),
            "description": text or None,
        })
    return records


def _walk(node):
    yield node
    for child in node.children:
        yield from _walk(child)
