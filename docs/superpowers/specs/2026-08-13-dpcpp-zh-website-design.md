# DPC++ 编译器指南中文版网站 — 设计文档

- 日期：2026-08-13
- 状态：已批准（用户 2026-08-13 确认「开始实施」）

## 目标

将已翻译完成的《Intel oneAPI DPC++/C++ 编译器开发指南 2025.2》中文版（46 个 Markdown 分卷、970 页）构建为可公网访问的中文文档网站，方便阅读与全文查找。

## 需求（用户确认）

1. 部署到 GitHub Pages 公网
2. 技术栈：MkDocs + Material for MkDocs
3. 中文全文搜索（jieba 分词）
4. 保留页码标记（对照原 PDF）
5. 三层导航（章节树 + 页内目录 + 上下页）
6. 代码高亮与暗色模式
7. GitHub Actions 自动部署流水线

## 架构

```
dpcpp-guide-zh/
├── docs/                        # MkDocs 源（26 章，构建脚本生成）
│   ├── index.md                 # 首页：封面 + 使用说明 + 章节入口
│   └── 01_introduction.md ... 26_notices.md
├── scripts/build_docs.py        # 46 md → 26 章（PAGE 去重合并）
├── hooks/page_marker.py         # hook：PAGE 注释 → 可见页码分隔
├── overrides/main.html          # 自定义模板扩展（页码 CSS 注入可选）
├── stylesheets/extra.css        # 页码分隔样式等
├── mkdocs.yml                   # Material 配置
├── requirements.txt             # mkdocs / mkdocs-material / jieba / pymdown-extensions
├── .github/workflows/pages.yml  # 自动构建发布
└── .gitignore
```

## 关键设计决策

| 决策 | 选择 | 理由 |
| --- | --- | --- |
| 页面组织 | 26 章 = 26 页 | 导航即原书目录，阅读连贯；04 章单页约 3MB HTML 可接受 |
| 分卷合并 | 复用已验证的 PAGE 编号去重逻辑（首现保留） | 与 Word 合并脚本同源，杜绝重复页 |
| 页码显示 | MkDocs hook 将 `<!-- PAGE N -->` 替换为 `<div class="page-marker">第 N 页</div>` | 源 md 零改动；CSS 居中灰色 |
| 中文搜索 | `plugins.search.lang: [zh]` + jieba | Material 内置支持，搜中文词可命中 |
| 字体 | 系统字体栈优先 HarmonyOS Sans SC | 本机已装；网页按用户系统回退，不嵌字体文件 |
| 代码高亮 | pymdownx.highlight（Material 内置） | 零配置 |
| 暗色模式 | Material palette toggle | 内置 |
| 部署 | Actions：checkout → setup-python → pip install → mkdocs gh-deploy | 标准流程，push 即发布 |

## 内容处理

- `build_docs.py`：读 46 个 zh md → 按章节顺序合并、PAGE 去重 → 输出 26 个章节 md 到 docs/，`<!-- ==== PAGE N ==== -->` 注释保留原样（由 hook 渲染）
- index.md：手写首页（项目介绍、章节列表、使用方法、原文链接）
- 26_index.md（英文索引 1758 条）作为独立页面保留（查找入口）
- 26_notices.md 正常收录

## 构建与部署流程

1. `pip install -r requirements.txt`
2. `python scripts/build_docs.py` → 生成 docs/
3. `mkdocs build` 验证零错误；检查 HTML 含页码标记、搜索索引含中文分词
4. `mkdocs serve` 本地预览
5. `git init` + 初始提交（当前目录非 git 仓库）
6. 创建 GitHub 仓库（gh CLI，需登录）→ push main
7. Actions 运行 → Pages 发布 → 验证 URL 可访问

## 验证标准

- mkdocs build 零错误零警告
- 生成的 HTML：页码分隔可见、代码高亮生效、表格完整
- 搜索：搜索「内建函数」「设备卸载」等中文词能命中
- GitHub Actions 构建通过，Pages URL 200 可访问
- 手机/浏览器访问正常（响应式）

## 前提与环境

- Windows + PowerShell，Python 3.14.6（系统可用）
- 需安装：mkdocs、mkdocs-material、jieba、pymdown-extensions（pip）
- 需 GitHub 账号登录 gh CLI；若未登录需引导用户

## 风险

- 04 章单页 HTML 较大（约 3MB）——可接受；若体验不佳后续可拆分
- alpha 功能不在本方案内（不引入 Zensical）
- GitHub 未登录 → 部署受阻时询问用户登录
