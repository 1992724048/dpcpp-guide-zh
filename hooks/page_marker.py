# -*- coding: utf-8 -*-
"""MkDocs hook: render <!-- ==== PAGE N ==== --> markers as visible page dividers."""

import re

PAGE_RE = re.compile(r"<!--\s*====\s*PAGE\s+(\d+)\s*====\s*-->")


def on_page_markdown(markdown, **kwargs):
    return PAGE_RE.sub(
        lambda m: f'<div class="page-marker">—— 第 {m.group(1)} 页 ——</div>', markdown
    )
