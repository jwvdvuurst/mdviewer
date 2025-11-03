#!/usr/bin/env python3
"""
Markdown Viewer

Features:
- View markdown in terminal with curses
- Navigation: j/k, arrows, PageUp/PageDown, g/G, q/ESC
- Search: '/', n/N
- Jump to section: -j "Section"
- Optional color mode
"""

import argparse
import curses
import os
import re
import sys
import textwrap
from dataclasses import dataclass
from typing import List, Optional, Tuple


# ----------------------------- Data structures ----------------------------- #


class ElementType:
    TEXT = "text"
    HEADER = "header"
    LIST_ITEM = "list_item"
    ORDERED_LIST = "ordered_list"
    QUOTE = "quote"
    CODE_BLOCK = "code_block"
    HR = "horizontal_rule"
    TABLE = "table"


@dataclass
class Element:
    type: str
    content: str
    line_number: int
    indent_level: int


@dataclass
class Document:
    filename: str
    elements: List[Element]


@dataclass
class Config:
    verbose: bool = False
    debug_level: int = 0
    terminal_width: int = 0
    color_mode: bool = True
    search_term: Optional[str] = None
    jump_section: Optional[str] = None
    input_file: Optional[str] = None


# ------------------------------ Parsing logic ------------------------------ #


def parse_line(line: str, line_number: int) -> Element:
    p = 0
    indent_level = 0
    while p < len(line) and line[p] in (" ", "\t"):
        indent_level += 4 if line[p] == "\t" else 1
        p += 1

    etype = ElementType.TEXT

    # Headers: one or more # followed by a space
    if p < len(line) and line[p] == '#':
        hashes = 0
        while p < len(line) and line[p] == '#':
            hashes += 1
            p += 1
        if p < len(line) and line[p] == ' ':
            p += 1
            etype = ElementType.HEADER
        else:
            p -= hashes  # treat as text

    # Horizontal rule
    elif p < len(line) and line[p] in ('-', '*', '_'):
        rule_char = line[p]
        q = p
        is_rule = True
        while q < len(line) and line[q] in (rule_char, ' '):
            q += 1
        if q >= len(line.strip()):
            etype = ElementType.HR

    # List items
    elif p < len(line) and line[p] in ('-', '*', '+'):
        if p + 1 < len(line) and line[p + 1] == ' ':
            etype = ElementType.LIST_ITEM
            p += 2

    # Ordered list
    elif p < len(line) and line[p].isdigit():
        q = p
        while q < len(line) and line[q].isdigit():
            q += 1
        if q < len(line) and line[q] == '.' and q + 1 < len(line) and line[q + 1] == ' ':
            etype = ElementType.ORDERED_LIST
            p = q + 2

    # Blockquote
    elif p < len(line) and line[p] == '>':
        etype = ElementType.QUOTE
        p += 1
        if p < len(line) and line[p] == ' ':
            p += 1

    # Code block fence
    if line[p:p + 3] == '```':
        etype = ElementType.CODE_BLOCK
        p += 3

    content = line[p:].rstrip('\n')
    return Element(etype, content, line_number, indent_level)


def _is_table_row(line: str) -> bool:
    s = line.strip()
    if not s.startswith('|') or '|' not in s[1:]:
        return False
    # avoid counting code fences or pipes in code blocks (handled elsewhere)
    # very loose check: require at least two cells when splitting
    parts = [p.strip() for p in s.strip('|').split('|')]
    return len(parts) >= 2 and any(p for p in parts)


def _is_table_separator(line: str) -> bool:
    s = line.strip()
    if not s.startswith('|') or '|' not in s[1:]:
        return False
    parts = [p.strip() for p in s.strip('|').split('|')]
    if len(parts) < 2:
        return False
    # Valid separators are composed of dashes and optional leading/trailing colon for alignment
    for p in parts:
        if len(p) == 0:
            return False
        core = p.strip('-:')
        if core != '':
            return False
        if set(p) - set('-:'):
            return False
    return True


def _collect_table_block(lines: List[str], start_idx: int) -> Tuple[int, str, int]:
    # Assumes lines[start_idx] is a header row and lines[start_idx+1] is a separator
    header_line = lines[start_idx]
    indent_level = 0
    p = 0
    while p < len(header_line) and header_line[p] in (" ", "\t"):
        indent_level += 4 if header_line[p] == "\t" else 1
        p += 1

    block: List[str] = []
    i = start_idx
    # header
    block.append(lines[i].rstrip("\n"))
    i += 1
    # separator must exist
    if i < len(lines) and _is_table_separator(lines[i]):
        block.append(lines[i].rstrip("\n"))
        i += 1
    else:
        # Not a valid table, return just the header line as text
        return start_idx + 1, lines[start_idx].rstrip("\n"), indent_level

    # data rows
    while i < len(lines) and _is_table_row(lines[i]):
        block.append(lines[i].rstrip("\n"))
        i += 1

    content = "\n".join(block)
    return i, content, indent_level


def parse_file(path: str) -> Document:
    elements: List[Element] = []
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i]
        # Attempt to detect a table block: need a row, then a separator
        if _is_table_row(line) and (i + 1) < len(lines) and _is_table_separator(lines[i + 1]):
            next_i, content, indent_level = _collect_table_block(lines, i)
            elements.append(Element(ElementType.TABLE, content, i + 1, indent_level))
            i = next_i
            continue
        elements.append(parse_line(line, i + 1))
        i += 1

    return Document(filename=path, elements=elements)


# --------------------------------- Search --------------------------------- #


def find_text(doc: Document, term: str, start_line: int = 0) -> int:
    if not term:
        return -1
    term_lower = term.lower()
    for idx, el in enumerate(doc.elements):
        if idx >= start_line and el.content and term_lower in el.content.lower():
            return idx
    return -1


def find_section(doc: Document, section_name: str) -> int:
    if not section_name:
        return -1
    needle = section_name.lower()
    for idx, el in enumerate(doc.elements):
        if el.type == ElementType.HEADER and needle in el.content.lower():
            return idx
    return -1


# --------------------------------- UI layer -------------------------------- #


def clamp(value: int, lo: int, hi: int) -> int:
    return max(lo, min(hi, value))


def draw_status(stdscr, width: int, current: int, total: int, filename: str, search_mode: bool):
    # Safely draw status on the last line; avoid writing the bottom-right cell
    height, cur_width = stdscr.getmaxyx()
    if cur_width != width:
        width = cur_width
    if height <= 0 or width <= 0:
        return
    row = max(0, height - 1)
    percent = int((current * 100) / total) if total > 0 else 0
    status = f"Line {current + 1}/{total} ({percent}%) | {os.path.basename(filename)} | {'SEARCH' if search_mode else 'NORMAL'}"
    text = status.ljust(width)
    safe_n = max(0, width - 1)  # avoid writing into bottom-right cell on some terminals
    try:
        stdscr.move(row, 0)
        stdscr.clrtoeol()
        if safe_n > 0:
            stdscr.addnstr(row, 0, text, safe_n)
    except curses.error:
        # Ignore drawing errors on very small terminals
        pass


def wrap_addnstr(win, y: int, x: int, text: str, width: int):
    # Word-aware wrapping with textwrap
    if width <= x:
        return
    available = max(1, width - x)
    lines = textwrap.wrap(text, width=available, replace_whitespace=False, drop_whitespace=False)
    cur_y = y
    for i, line in enumerate(lines):
        win.addnstr(cur_y, x if i == 0 else 0, line, available if i == 0 else width)
        cur_y += 1


def _add_with_highlight(win, y: int, x: int, width: int, text: str, highlight_re: Optional[re.Pattern], color_pair: int):
    if highlight_re is None or not text:
        win.addnstr(y, x, text, max(0, width - x))
        return
    pos = 0
    for m in highlight_re.finditer(text):
        start, end = m.span()
        if start > pos:
            win.addnstr(y, x, text[pos:start], max(0, width - x))
            x += start - pos
        try:
            win.attron(curses.color_pair(color_pair))
            win.addnstr(y, x, text[start:end], max(0, width - x))
        finally:
            win.attroff(curses.color_pair(color_pair))
        x += end - start
        pos = end
    if pos < len(text):
        win.addnstr(y, x, text[pos:], max(0, width - x))


def render_element(win, el: Element, y: int, x: int, width: int, color_mode: bool, highlight_re: Optional[re.Pattern]) -> int:
    attr = curses.A_NORMAL
    color = 0
    if el.type == ElementType.HEADER:
        attr = curses.A_BOLD
        color = 1
    elif el.type in (ElementType.CODE_BLOCK,):
        color = 2
    elif el.type == ElementType.QUOTE:
        color = 6

    if color_mode and curses.has_colors() and color:
        win.attron(curses.color_pair(color))
    if attr != curses.A_NORMAL:
        win.attron(attr)

    indent_x = x + el.indent_level
    indent_x = min(indent_x, width - 1)
    if el.type == ElementType.TABLE and el.content:
        indent_x = x + el.indent_level
        indent_x = min(indent_x, width - 1)
        visible_width = max(1, width - indent_x)
        max_y, _max_x = win.getmaxyx()
        last_drawable_row = max(0, max_y - 1)

        # Parse table rows
        raw_lines = el.content.split("\n")
        if len(raw_lines) < 2:
            raw_lines = [el.content]

        def split_row(row: str) -> List[str]:
            s = row.strip()
            if s.startswith('|') and s.endswith('|'):
                s = s[1:-1]
            cells = [c.strip() for c in s.split('|')]
            return cells

        header_cells = split_row(raw_lines[0]) if raw_lines else []
        sep_cells = split_row(raw_lines[1]) if len(raw_lines) >= 2 else []
        data_rows = [split_row(r) for r in raw_lines[2:]] if len(raw_lines) > 2 else []
        num_cols = max(len(header_cells), len(sep_cells), max((len(r) for r in data_rows), default=0))

        # Normalize row lengths
        def pad(row: List[str]) -> List[str]:
            return row + [""] * (num_cols - len(row))

        header_cells = pad(header_cells)
        sep_cells = pad(sep_cells)
        data_rows = [pad(r) for r in data_rows]

        # Determine alignment from separator cells
        # default left; center if :---:, right if ---:
        aligns: List[str] = []
        for s in sep_cells:
            s = s.strip()
            align = 'left'
            if s.startswith(':') and s.endswith(':'):
                align = 'center'
            elif s.endswith(':'):
                align = 'right'
            elif s.startswith(':'):
                align = 'left'
            aligns.append(align)
        aligns = aligns or ['left'] * num_cols

        # Compute natural widths
        col_widths = [0] * num_cols
        def text_len(t: str) -> int:
            return len(t)

        rows_for_width = [header_cells] + data_rows
        for c in range(num_cols):
            col_widths[c] = max(1, max(text_len(r[c]) for r in rows_for_width))

        # Account for separators: we render with ' | ' between columns
        def total_width(cols: List[int]) -> int:
            if not cols:
                return 0
            return sum(cols) + (len(cols) - 1) * 3

        # Shrink to fit visible_width if necessary by reducing widest columns
        while total_width(col_widths) > visible_width and any(w > 1 for w in col_widths):
            # reduce one char from the current widest column
            widest_idx = max(range(num_cols), key=lambda idx: col_widths[idx])
            if col_widths[widest_idx] > 1:
                col_widths[widest_idx] -= 1
            else:
                # find next reducible
                reducible = [i for i, w in enumerate(col_widths) if w > 1]
                if not reducible:
                    break
                col_widths[reducible[0]] -= 1

        def align_text(text: str, width_c: int, align: str) -> str:
            if len(text) > width_c:
                if width_c <= 1:
                    return text[:width_c]
                if width_c == 2:
                    return text[:2]
                # reserve one char for ellipsis
                return (text[: max(0, width_c - 1)] + '…')[:width_c]
            if align == 'right':
                return text.rjust(width_c)
            if align == 'center':
                left = (width_c - len(text)) // 2
                right = width_c - len(text) - left
                return (' ' * left) + text + (' ' * right)
            return text.ljust(width_c)

        # Render header
        cur_y = y
        def render_row(cells: List[str]) -> None:
            line_parts: List[str] = []
            for idx_c, cell in enumerate(cells):
                line_parts.append(align_text(cell, col_widths[idx_c], aligns[idx_c]))
            line = (' | ').join(line_parts)
            if cur_y >= last_drawable_row:
                return
            draw_x = indent_x
            avail = max(0, width - draw_x)
            if avail <= 0:
                return
            try:
                if highlight_re is not None and color_mode and curses.has_colors():
                    _add_with_highlight(win, cur_y, draw_x, width, line, highlight_re, 7)
                else:
                    win.addnstr(cur_y, draw_x, line, avail)
            except curses.error:
                pass

        # header
        render_row(header_cells)
        cur_y += 1

        # separator line sized to widths
        sep_line = ('-') * max(1, min(visible_width, total_width(col_widths)))
        draw_x = indent_x
        if cur_y < last_drawable_row and width - draw_x > 0:
            try:
                win.addnstr(cur_y, draw_x, sep_line, max(0, width - draw_x))
            except curses.error:
                pass
        cur_y += 1

        # data rows
        for r in data_rows:
            if cur_y >= last_drawable_row:
                break
            render_row(r)
            cur_y += 1

        if color_mode and curses.has_colors() and color:
            win.attroff(curses.color_pair(color))
        if attr != curses.A_NORMAL:
            win.attroff(attr)

        return max(1, cur_y - y)

    # Inline formatting for text-like elements
    def parse_inline_spans(text: str) -> List[Tuple[str, int, int]]:
        # Returns list of (segment_text, attr, color_pair)
        spans: List[Tuple[str, int, int]] = [(text, curses.A_NORMAL, 0)]

        def apply_regex(spans_in: List[Tuple[str, int, int]], pattern: re.Pattern, attr: int, color_p: int,
                        strip_fn) -> List[Tuple[str, int, int]]:
            out: List[Tuple[str, int, int]] = []
            for seg_text, seg_attr, seg_color in spans_in:
                if seg_text and seg_attr == curses.A_NORMAL and seg_color == 0:
                    pos = 0
                    for m in pattern.finditer(seg_text):
                        start, end = m.span()
                        if start > pos:
                            out.append((seg_text[pos:start], seg_attr, seg_color))
                        inner_text = strip_fn(m)
                        out.append((inner_text, attr, color_p))
                        pos = end
                    if pos < len(seg_text):
                        out.append((seg_text[pos:], seg_attr, seg_color))
                else:
                    out.append((seg_text, seg_attr, seg_color))
            return out

        # Links: http(s):// or www.
        link_re = re.compile(r"(https?://[^\s)]+|www\.[^\s)]+)")
        spans = apply_regex(spans, link_re, curses.A_UNDERLINE, 4, lambda m: m.group(1))

        # Bold: **text** or __text__ (non-greedy)
        bold_re = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
        def strip_bold(m: re.Match) -> str:
            return m.group(1) if m.group(1) is not None else (m.group(2) or "")
        spans = apply_regex(spans, bold_re, curses.A_BOLD, 0, strip_bold)

        # Italic: *text* or _text_ (avoid bold which already consumed)
        italic_re = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)|(?<!_)_(?!_)(.+?)(?<!_)_(?!_)")
        def strip_italic(m: re.Match) -> str:
            return m.group(1) if m.group(1) is not None else (m.group(2) or "")
        # Use underline for italic if terminal lacks italic; A_DIM as fallback
        italic_attr = getattr(curses, 'A_ITALIC', curses.A_DIM)
        spans = apply_regex(spans, italic_re, italic_attr, 0, strip_italic)

        return spans

    def slice_spans(spans: List[Tuple[str, int, int]], start: int, end: int) -> List[Tuple[str, int, int]]:
        out: List[Tuple[str, int, int]] = []
        pos = 0
        for text, attr_s, color_s in spans:
            if not text:
                continue
            next_pos = pos + len(text)
            if next_pos <= start:
                pos = next_pos
                continue
            if pos >= end:
                break
            s = max(0, start - pos)
            e = min(len(text), end - pos)
            out.append((text[s:e], attr_s, color_s))
            pos = next_pos
        return out

    def draw_spans(win, y0: int, x0: int, width0: int, spans: List[Tuple[str, int, int]], highlight: Optional[re.Pattern]) -> None:
        # Draw spans with optional highlight overlay
        cur_x = x0
        avail = max(0, width0 - x0)
        if avail <= 0:
            return
        for seg_text, seg_attr, seg_color in spans:
            if not seg_text:
                continue
            try:
                if seg_color and color_mode and curses.has_colors():
                    win.attron(curses.color_pair(seg_color))
                if seg_attr != curses.A_NORMAL:
                    win.attron(seg_attr)
                if highlight is None:
                    win.addnstr(y0, cur_x, seg_text, avail)
                else:
                    # apply highlight within this segment
                    _add_with_highlight(win, y0, cur_x, x0 + width0, seg_text, highlight, 7)
                if seg_attr != curses.A_NORMAL:
                    win.attroff(seg_attr)
                if seg_color and color_mode and curses.has_colors():
                    win.attroff(curses.color_pair(seg_color))
            except curses.error:
                pass
            cur_x += len(seg_text)
            avail = max(0, width0 - cur_x)

    if el.content:
        # Word wrap and highlight per visual line
        if width <= indent_x:
            visible_width = 1
        else:
            visible_width = width - indent_x
        text = el.content
        # Task list checkbox prefix
        checkbox_prefix = None
        if el.type in (ElementType.LIST_ITEM, ElementType.ORDERED_LIST):
            s = text.lstrip()
            if s.startswith('[ ] '):
                checkbox_prefix = ("☐ ", curses.A_NORMAL, 0)
                text = text.replace('[ ] ', '', 1)
            elif s.lower().startswith('[x] '):
                checkbox_prefix = ("☑ ", curses.A_BOLD, 0)
                text = text.replace(s[:3] + ' ', '', 1) if s.lower().startswith('[x] ') else text
        spans = parse_inline_spans(text)
        if checkbox_prefix is not None:
            spans = [checkbox_prefix] + spans

        # Build plain output and wrap
        plain = ''.join(seg for seg, _a, _c in spans)
        wrapped_lines = textwrap.wrap(plain, width=max(1, visible_width), replace_whitespace=False, drop_whitespace=False)
        cur_y = y
        pos = 0
        for i, line in enumerate(wrapped_lines):
            line_len = len(line)
            line_spans = slice_spans(spans, pos, pos + line_len)
            draw_spans(win, cur_y, indent_x if i == 0 else indent_x, width, line_spans, highlight_re)
            cur_y += 1
            pos += line_len

    if color_mode and curses.has_colors() and color:
        win.attroff(curses.color_pair(color))
    if attr != curses.A_NORMAL:
        win.attroff(attr)

    # Approximate lines used (simple wrap calc)
    if el.content:
        visible_width = max(1, width - indent_x)
        lines = (len(el.content) + visible_width - 1) // visible_width
        return max(1, lines)
    return 1


def viewer(stdscr, doc: Document, cfg: Config) -> None:
    curses.curs_set(0)
    stdscr.nodelay(False)
    stdscr.keypad(True)
    curses.raw()
    curses.noecho()

    if cfg.color_mode and curses.has_colors():
        curses.start_color()
        curses.init_pair(1, curses.COLOR_BLUE, curses.COLOR_BLACK)   # header
        curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)  # code
        curses.init_pair(6, curses.COLOR_MAGENTA, curses.COLOR_BLACK)  # quote
        curses.init_pair(7, curses.COLOR_RED, curses.COLOR_WHITE)    # search highlight

    current_line = 0
    total_elements = len(doc.elements)
    search_mode = False
    search_buffer = ""
    show_toc = True
    toc_width = 24

    # Build TOC (headers)
    headers: List[Tuple[int, str, int]] = []  # (index, title, level)
    header_re = re.compile(r"^(#+)\s+(.*)")
    for idx, el in enumerate(doc.elements):
        if el.type == ElementType.HEADER and el.content:
            m = header_re.match(el.content)
            level = len(m.group(1)) if m else 1
            title = (m.group(2) if m else el.content).strip()
            headers.append((idx, title, level))

    if cfg.jump_section:
        pos = find_section(doc, cfg.jump_section)
        if pos >= 0:
            current_line = pos

    while True:
        stdscr.erase()
        height, width = stdscr.getmaxyx()

        # Render elements
        y = 0
        # Determine content area considering TOC
        content_x = 0
        content_width = width
        if show_toc and width > toc_width + 10:
            content_x = toc_width + 1
            content_width = max(1, width - content_x)

            # Draw TOC border and entries
            try:
                stdscr.vline(0, toc_width, '|', max(0, height - 1))
            except curses.error:
                pass
            # Determine current section
            cur_section = 0
            for i, (idx_h, _title, _lvl) in enumerate(headers):
                if idx_h <= current_line:
                    cur_section = i
                else:
                    break
            # Render headers list
            vy = 0
            for i, (idx_h, title, lvl) in enumerate(headers):
                if vy >= height - 1:
                    break
                indent = min(3, max(0, lvl - 1)) * 2
                prefix = '• '
                line = (' ' * indent) + prefix + title
                trimmed = line[: max(0, toc_width - 1)]
                if i == cur_section and curses.has_colors():
                    stdscr.attron(curses.A_REVERSE)
                    stdscr.addnstr(vy, 0, trimmed.ljust(toc_width - 1), toc_width - 1)
                    stdscr.attroff(curses.A_REVERSE)
                else:
                    stdscr.addnstr(vy, 0, trimmed.ljust(toc_width - 1), toc_width - 1)
                vy += 1

        # Prepare search highlight
        highlight_re = None
        if cfg.search_term:
            try:
                highlight_re = re.compile(re.escape(cfg.search_term), re.IGNORECASE)
            except re.error:
                highlight_re = None

        for el in doc.elements[current_line:]:
            if y >= height - 1:
                break
            used = render_element(stdscr, el, y, content_x, content_width, cfg.color_mode, highlight_re)
            y += used

        # Status line
        draw_status(stdscr, width, current_line, total_elements, doc.filename, search_mode)

        stdscr.refresh()

        ch = stdscr.getch()

        if cfg.debug_level > 0:
            # Minimal debug overlay in top-left
            stdscr.addnstr(0, 0, f"Key: {ch}", width)

        if ch in (ord('q'), ord('Q'), 27):
            return
        elif ch in (ord('h'), ord('H')):
            # Inline help overlay
            help_lines = [
                "Markdown Viewer (Help)",
                "",
                "Navigation:",
                "  j / k, Arrow Up/Down    Move up/down",
                "  PageUp / PageDown       Page navigation",
                "  g / G                   Go to start / end",
                "  ] / [                   Next / previous header",
                "  t                       Toggle TOC sidebar",
                "",
                "Search:",
                "  /                       Enter search mode",
                "  Enter                   Confirm search",
                "  n / N                   Next / previous match",
                "  u                       Clear highlights",
                "",
                "General:",
                "  h                       Show this help",
                "  q or ESC                Quit help / quit viewer",
            ]
            # Centered help box
            box_h = min(len(help_lines) + 4, max(6, height - 2))
            box_w = min(max(len(max(help_lines, key=len)) + 4, 40), max(20, width - 4))
            top = max(0, (height - box_h) // 2)
            left = max(0, (width - box_w) // 2)
            try:
                win = curses.newwin(box_h, box_w, top, left)
                win.box()
                title = " Help "
                if box_w > len(title) + 4:
                    try:
                        win.addnstr(0, 2, title, box_w - 4)
                    except curses.error:
                        pass
                inner_w = box_w - 4
                y = 2
                for line in help_lines:
                    if y >= box_h - 2:
                        break
                    try:
                        win.addnstr(y, 2, line[:inner_w].ljust(inner_w), inner_w)
                    except curses.error:
                        pass
                    y += 1
                win.refresh()
                # Wait for 'q' or ESC to close
                while True:
                    k = stdscr.getch()
                    if k in (ord('q'), ord('Q'), 27):
                        break
            except curses.error:
                # Fallback: do nothing if cannot create window
                pass
        elif ch in (curses.KEY_UP, ord('k')):
            current_line = clamp(current_line - 1, 0, max(0, total_elements - 1))
        elif ch in (curses.KEY_DOWN, ord('j')):
            current_line = clamp(current_line + 1, 0, max(0, total_elements - 1))
        elif ch == curses.KEY_PPAGE:
            current_line = clamp(current_line - (height - 2), 0, max(0, total_elements - 1))
        elif ch == curses.KEY_NPAGE:
            current_line = clamp(current_line + (height - 2), 0, max(0, total_elements - 1))
        elif ch in (curses.KEY_HOME, ord('g')):
            current_line = 0
        elif ch in (curses.KEY_END, ord('G')):
            current_line = max(0, total_elements - 1)
        elif ch == ord('t'):
            show_toc = not show_toc
        elif ch == ord(']'):
            # Next header
            for idx_h, _title, _lvl in headers:
                if idx_h > current_line:
                    current_line = idx_h
                    break
        elif ch == ord('['):
            # Previous header
            prev = None
            for idx_h, _title, _lvl in headers:
                if idx_h >= current_line:
                    break
                prev = idx_h
            if prev is not None:
                current_line = prev
        elif ch == ord('/'):
            search_mode = True
            search_buffer = ""
        elif ch == ord('n'):
            if cfg.search_term:
                pos = find_text(doc, cfg.search_term, current_line + 1)
                if pos >= 0:
                    current_line = pos
        elif ch == ord('N'):
            if cfg.search_term:
                pos = find_text(doc, cfg.search_term, 0)
                if 0 <= pos < current_line:
                    current_line = pos
        elif ch == ord('u'):
            # Clear current search term and remove highlights
            cfg.search_term = None
        else:
            if search_mode:
                if ch in (10, 13):
                    cfg.search_term = search_buffer or cfg.search_term
                    search_mode = False
                elif ch in (27,):  # ESC
                    search_mode = False
                elif ch in (curses.KEY_BACKSPACE, 127, 8):
                    search_buffer = search_buffer[:-1]
                elif 32 <= ch <= 126:
                    search_buffer += chr(ch)


def run(cfg: Config) -> int:
    if not cfg.input_file:
        print("Usage: mdviewer.py [options] <markdown_file>")
        return 0

    if not os.path.exists(cfg.input_file):
        print(f"File not found: {cfg.input_file}", file=sys.stderr)
        return 2

    doc = parse_file(cfg.input_file)
    curses.wrapper(viewer, doc, cfg)
    return 0


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Markdown Viewer")
    p.add_argument("markdown_file", nargs="?", help="Markdown file to view")
    p.add_argument("-v", action="store_true", dest="verbose", help="Verbose output")
    p.add_argument("-d", dest="debug_level", type=int, default=0, help="Debug level (0-3)")
    p.add_argument("-s", dest="search_term", help="Search for text in document")
    p.add_argument("-j", dest="jump_section", help="Jump to specific section")
    p.add_argument("-w", dest="terminal_width", type=int, default=0, help="Set terminal width (hint)")
    p.add_argument("-c", action="store_true", dest="color_mode", help="Enable color mode")
    p.add_argument("-n", action="store_true", dest="no_color", help="Disable color mode")
    return p


def main(argv: List[str]) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv[1:])

    cfg = Config()
    cfg.verbose = bool(args.verbose)
    cfg.debug_level = int(args.debug_level)
    cfg.terminal_width = int(args.terminal_width)
    cfg.color_mode = True
    if args.no_color:
        cfg.color_mode = False
    if args.color_mode:
        cfg.color_mode = True
    cfg.search_term = args.search_term
    cfg.jump_section = args.jump_section
    cfg.input_file = args.markdown_file

    try:
        return run(cfg)
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main(sys.argv))


