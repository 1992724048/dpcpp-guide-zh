# -*- coding: utf-8 -*-
"""Build docs/ from zh/*.md:
- Merge split files back into chapters (PAGE dedupe, first occurrence wins)
- Normalize chapter H1 titles
- Keep <!-- ==== PAGE N ==== --> markers (rendered by hooks/page_marker.py)
"""
import glob
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZH = os.path.join(BASE, "zh")
DOCS = os.path.join(BASE, "docs")
PAGE_RE = re.compile(r"<!--\s*====\s*PAGE\s+(\d+)\s*====\s*-->")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*)$")

# chapter -> [split files in order] ; standard H1 title
CHAPTERS = [
    ("01_introduction", ["01_introduction"], "Intel® oneAPI DPC++/C++ 编译器简介（Introduction）"),
    ("02_compiler_setup", ["02_compiler_setup_a", "02_compiler_setup_b"], "编译器设置（Compiler Setup）"),
    ("03_calling_conventions", ["03_calling_conventions"], "调用约定（Calling Conventions）"),
    ("04_compiler_options", ["04_compiler_options_a1", "04_compiler_options_a2",
                             "04_compiler_options_b", "04_compiler_options_c",
                             "04_compiler_options_d", "04_compiler_options_e",
                             "04_compiler_options_f", "04_compiler_options_g",
                             "04_compiler_options_h"], "编译器选项（Compiler Options）"),
    ("05_floating_point", ["05_floating_point"], "浮点运算（Floating-Point Operations）"),
    ("06_attributes", ["06_attributes"], "属性（Attributes）"),
    ("07_intrinsics", ["07_intrinsics"], "内建函数（Intrinsics）"),
    ("08_libraries", ["08_libraries_a", "08_libraries_b", "08_libraries_c",
                      "08_libraries_d", "08_libraries_e", "08_libraries_f"], "库（Libraries）"),
    ("09_macros", ["09_macros"], "宏（Macros）"),
    ("10_pragmas", ["10_pragmas"], "编译指令（Pragmas）"),
    ("11_errors", ["11_errors"], "错误与诊断（Errors）"),
    ("12_compilation", ["12_compilation_a", "12_compilation_b"], "编译（Compilation）"),
    ("13_openmp", ["13_openmp_a", "13_openmp_b", "13_openmp_c"], "OpenMP* 支持（OpenMP* Support）"),
    ("14_sycl_support", ["14_sycl_support"], "SYCL* 支持（SYCL* Support）"),
    ("15_sanitizers", ["15_sanitizers"], "消毒器（Sanitizers）"),
    ("16_level_zero", ["16_level_zero"], "Level Zero"),
    ("17_vectorization", ["17_vectorization_a", "17_vectorization_b"], "向量化（Vectorization）"),
    ("18_pgo", ["18_pgo"], "配置文件引导优化（Profile-Guided Optimization）"),
    ("19_high_level_opt", ["19_high_level_opt"], "高级优化（High-Level Optimization）"),
    ("20_ipo", ["20_ipo"], "过程间优化（Interprocedural Optimization）"),
    ("21_code_size", ["21_code_size"], "代码大小（Code Size）"),
    ("22_opt_reports", ["22_opt_reports"], "优化报告（Optimization Reports）"),
    ("23_math_library", ["23_math_library"], "数学库（Math Library）"),
    ("24_sycl_device_library", ["24_sycl_device_library_a", "24_sycl_device_library_b",
                                "24_sycl_device_library_c"], "SYCL* 设备库（SYCL* Device Library）"),
    ("25_compatibility", ["25_compatibility"], "兼容性（Compatibility）"),
    ("26_notices", ["26_notices"], "声明与免责条款（Notices and Disclaimers）"),
    ("26_index", ["26_index"], "索引（Index）"),
]

# special H1 cleanup rules: (old exact title fragment -> action)
BOILERPLATE_H1 = "产品与性能信息"  # page-header boilerplate rendered as H1 -> demote to H2


def collect_chunks(files):
    seen = set()
    chunks = []
    for name in files:
        with open(os.path.join(ZH, name + ".md"), encoding="utf-8") as f:
            text = f.read()
        parts = PAGE_RE.split(text)
        for i in range(1, len(parts), 2):
            num = int(parts[i])
            if num in seen:
                continue
            seen.add(num)
            marker = f"<!-- ==== PAGE {num} ==== -->\n"
            chunks.append((num, marker + parts[i + 1]))
    return chunks


def normalize_title(merged, std_title):
    """Ensure the chapter starts with exactly one sensible H1."""
    lines = merged.split("\n")
    # find first non-empty, non-marker line
    first_idx = None
    for idx, ln in enumerate(lines):
        if ln.strip() and not PAGE_RE.match(ln.strip()):
            first_idx = idx
            break
    if first_idx is None:
        return std_title + "\n\n" + merged

    m = HEAD_RE.match(lines[first_idx].strip())
    if not m:
        # no heading at all -> insert H1
        lines.insert(first_idx, "")
        lines.insert(first_idx, std_title)
        return "\n".join(lines)
    level, text = m.group(1), m.group(2).strip()
    if level == "#":
        if "分卷" in text:
            lines[first_idx] = "# " + std_title
        elif BOILERPLATE_H1 in text:
            lines[first_idx] = "## " + text
            lines.insert(first_idx, "")
            lines.insert(first_idx, std_title)
        # else: keep existing H1 (it is the standard title)
        return "\n".join(lines)
    if level == "##":
        # promote the first section if it matches std title words, else insert H1
        key = std_title.split("（")[0].strip()
        if text.split("（")[0].strip() == key:
            lines[first_idx] = "# " + std_title
            return "\n".join(lines)
    lines.insert(first_idx, "")
    lines.insert(first_idx, std_title)
    return "\n".join(lines)


def main():
    os.makedirs(DOCS, exist_ok=True)
    for chap, files, std_title in CHAPTERS:
        chunks = collect_chunks(files)
        body = "".join(content for _, content in chunks)
        body = normalize_title(body, std_title)
        out = os.path.join(DOCS, chap + ".md")
        with open(out, "w", encoding="utf-8") as f:
            f.write(body)
        pages = [num for num, _ in chunks]
        print(f"{chap}: {len(chunks)} pages ({pages[0]}-{pages[-1]}), {len(body)} chars")
    print("done ->", DOCS)


if __name__ == "__main__":
    main()
