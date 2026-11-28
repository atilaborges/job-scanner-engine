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


def _walk(node):
    yield node
    for child in node.children:
        yield from _walk(child)


def _has_class(node, class_name):
    return class_name in node.attrs.get("class", "").split()


def _find_all(node, predicate):
    return [candidate for candidate in _walk(node) if predicate(candidate)]


def parse_job_links(html: str, base_url: str = SOURCE_BASE) -> list[dict]:
    """Extract links and enclosing text from local HTML."""
    parser = _TreeParser()
    parser.feed(html)
    records = []
    for node in _walk(parser.root):
        if node.tag != "a":
            continue
        href = node.attrs.get("href", "")
        if "/oportunidade/" not in href:
            continue
        container = node
        while container.parent and container.tag not in {"article", "li", "div"}:
            container = container.parent
        records.append({
            "title": node.text() or None,
            "url": urljoin(base_url, href),
            "description": container.text() or None,
        })
    return records


def parse_job_cards(html: str, base_url: str = SOURCE_BASE) -> list[dict]:
    """Parse generic semantic job-card fixtures into provisional listing records."""
    parser = _TreeParser()
    parser.feed(html)
    cards = _find_all(parser.root, lambda node: _has_class(node, "job-card"))
    records = []
    for card in cards:
        links = _find_all(card, lambda node: node.tag == "a" and "/oportunidade/" in node.attrs.get("href", ""))
        if not links:
            continue
        link = links[0]
        def field(class_name):
            found = _find_all(card, lambda node: _has_class(node, class_name))
            return found[0].text() or None if found else None
        records.append({
            "title": link.text() or None,
            "url": urljoin(base_url, link.attrs.get("href", "")),
            "company": field("company"),
            "location": field("location"),
            "description": field("description"),
        })
    return records
