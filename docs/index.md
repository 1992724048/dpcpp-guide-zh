# Intel® oneAPI DPC++/C++ 编译器开发指南 2025.2（中文版）

> 本网站是 [Intel® oneAPI DPC++/C++ Compiler Developer Guide and Reference 2025.2](https://www.intel.com/content/www/us/en/docs/dpcpp-cpp-compiler/developer-guide-reference/2025-2/overview.html)（976 页英文原版）的完整中文翻译，术语采用「英文（中文）」双语标注，代码与编译器选项保持原文。

## 使用方法

- **查找**：使用右上角搜索框进行中文全文搜索（支持中文分词，如搜索「内建函数」「设备卸载」「过程间优化」等）
- **阅读**：左侧为 26 章导航目录，右侧为当前页内目录；页面中的「第 N 页」标记对应原英文 PDF 的页码，方便对照
- **暗色模式**：右上角可切换亮/暗主题

## 章节目录

| 章节 | 内容 |
| --- | --- |
| [1. 简介](01_introduction.md) | 产品概述、架构与操作系统支持 |
| [2. 编译器设置](02_compiler_setup.md) | 命令行使用、环境变量、集成开发环境 |
| [3. 调用约定](03_calling_conventions.md) | 寄存器与栈的调用约定 |
| [4. 编译器选项](04_compiler_options.md) | 全部编译器选项参考（约 300 个条目） |
| [5. 浮点运算](05_floating_point.md) | 浮点模型、IEEE 754 支持 |
| [6. 属性](06_attributes.md) | 属性与函数修饰 |
| [7. 内建函数](07_intrinsics.md) | 内建函数介绍 |
| [8. 库](08_libraries.md) | 运行时库、SDLT、SIMD 类库等 |
| [9. 宏](09_macros.md) | 预定义宏参考 |
| [10. 编译指令](10_pragmas.md) | pragma 指令参考 |
| [11. 错误与诊断](11_errors.md) | 错误消息与诊断选项 |
| [12. 编译](12_compilation.md) | 编译流程、配置文件、响应文件 |
| [13. OpenMP\* 支持](13_openmp.md) | OpenMP 运行时、环境变量、亲和性 |
| [14. SYCL\* 支持](14_sycl_support.md) | SYCL 扩展与支持 |
| [15. 消毒器](15_sanitizers.md) | AddressSanitizer 等动态分析工具 |
| [16. Level Zero](16_level_zero.md) | 底层 GPU 驱动接口 |
| [17. 向量化](17_vectorization.md) | 自动向量化与显式向量编程 |
| [18. 配置文件引导优化](18_pgo.md) | PGO、采样 PGO、硬件 PGO |
| [19. 高级优化](19_high_level_opt.md) | 循环展开等高级优化 |
| [20. 过程间优化](20_ipo.md) | IPO/LTO 链接时优化 |
| [21. 代码大小](21_code_size.md) | 优化代码大小的方法 |
| [22. 优化报告](22_opt_reports.md) | 优化报告生成与解读 |
| [23. 数学库](23_math_library.md) | 编译器数学库函数参考 |
| [24. SYCL\* 设备库](24_sycl_device_library.md) | 设备内建函数参考 |
| [25. 兼容性](25_compatibility.md) | GCC/MSVC 兼容性与移植 |
| [26. 声明与免责条款](26_notices.md) | 法律声明 |
| [索引](26_index.md) | 全部术语索引（1758 条） |

## 说明

- 翻译基于 2025.2 版官方 PDF，术语策略为「英文保留 + 中文注释」
- 源码仓库包含全部中文 Markdown 与构建脚本，可自行构建部署
- 原文版权归 Intel 所有，本翻译仅用于学习交流
