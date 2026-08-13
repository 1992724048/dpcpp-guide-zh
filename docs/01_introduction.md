<!-- ==== PAGE 7 ==== -->


Intel® oneAPI DPC++/C++ 编译器简介（Introduction）

## Clang 选项支持

此编译器支持 Clang 编译器选项。我们不记录这些选项，但你可以在命令行上查看 `-help` 输出，以确认某个特定选项是否受支持。有关 Clang 选项的更多信息，请参阅 Clang 文档。

## 通知与重要信息

- `dpcpp` 驱动程序已弃用，并将在未来版本中移除。对于 SYCL 编译，请使用 C++ 驱动程序的 `-fsycl` 选项。
- 在本文档中，你可能会看到标记为 experimental（实验性）的功能。实验性功能是指需要进一步测试并可能需要改进的功能。根据测试结果，此类功能可能会被完整定义并实现，也可能在未来版本中被移除。
- Intel® oneAPI DPC++/C++ 编译器不支持 macOS*。如需 macOS 或 Xcode* 支持，请使用 Intel® C++ Compiler Classic。更多信息，请参阅 Intel® C++ Compiler Classic Developer Guide and Reference（Intel® C++ Compiler Classic 开发者指南与参考）。

## 使用编译器：其他资源

- 上下文相关/F1 帮助：要使用上下文相关/F1 帮助功能，请访问 Download Documentation: Intel® Compiler（Current and Previous）（英特尔® 编译器文档下载：当前及以前版本）页面，并按照提供的说明操作。
- 开发者指南与参考的以前版本：请访问 Download Documentation: Intel® Compiler（Current and Previous）页面，下载以前版本编译器文档的 PDF 或 FARHTML 版本。

搜索 HTML 文件时，请使用 Google Chrome* 浏览器查看你下载的开发者指南与参考副本。如果使用 Mozilla Firefox*，你可能会遇到"搜索"选项卡无法正常工作的问题。作为变通方法，你可以使用"内容"和"索引"选项卡，或使用第三方搜索工具查找所需内容。

# Intel® oneAPI DPC++/C++ 编译器简介

除非另有说明，否则本文档中的信息适用于所有受支持的架构和所有操作系统。

## 架构支持

该编译器支持 Intel® 64 架构。

## 操作系统支持

编译器应用程序可在以下操作系统上运行：

- 基于 Intel® 64 架构系统的 Linux 操作系统。
- 基于 Intel® 64 架构系统的 Windows 操作系统。

你可以在命令行或受支持的集成开发环境（IDE）中使用该编译器：

- Eclipse*/CDT（仅限 Linux）
- Microsoft Visual Studio*（仅限 Windows）

## 标准支持

该编译器使用最新标准，包括 C++ 20、SYCL、OpenMP 5.2 的大部分功能以及 OpenMP 6.0 TR12 的部分功能。

有关更多信息，请参阅 Standards Conformance（标准一致性）。

<!-- ==== PAGE 8 ==== -->


## 功能要求

下表列出了依赖功能及其对应的必需产品。对于某些编译器选项，如果指定了该选项但未安装所需产品，编译可能会失败。在这种情况下，请从命令行中移除该选项并重新编译。

| 功能 | 要求 |
| --- | --- |
| `-qtbb`、`-tbb` 和 `/Qtbb` 选项 | 安装 Intel® oneAPI Threading Building Blocks（oneTBB）。 |
| `-mkl`、`-qmkl`、`-qmkl-ilp64`、`/Qmkl` 和 `/Qmkl-ilp64` 选项 | 安装 Intel® oneAPI Math Kernel Library（oneMKL）。 |
| `-daal`、`-qdaal` 和 `/Qdaal` 选项 | 安装 Intel® oneAPI Data Analytics Library（oneDAL）。 |
| `-ipp`、`-qipp` 和 `/Qipp` 选项 | 安装 Intel® Integrated Performance Primitives（Intel® IPP）。 |
| 使用 crypto 链接到 Intel® Cryptography Primitives Library（英特尔® 加密原语库）。 | 安装 Intel® Cryptography Primitives Library。 |
| 线程检查（Thread Checking） | 安装 Intel® Inspector。注意：Intel® Inspector 已弃用。有关更多信息，请参阅 Intel® Inspector End of Life Announcement（Intel® Inspector 生命周期终止公告）。 |
| 追踪分析与收集（Trace Analyzing and Collecting） | 安装 Intel® Trace Analyzer and Collector。与此功能相关的编译器选项可能需要设置脚本。有关更多信息，请参阅产品文档。注意：Intel® Trace Analyzer and Collector 已弃用。有关更多信息，请参阅 Intel® Trace Analyzer and Collector End of Life Announcement（Intel® Trace Analyzer and Collector 生命周期终止公告）。 |

有关本版本支持的架构、操作系统和 IDE 的完整信息，请参阅版本说明（Release Notes）。

## 产品与性能信息

性能因使用情况、配置和其他因素而异。更多信息请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

## 获取帮助与支持

### Intel® 软件文档

你可以在 Explore Our Documentation（浏览我们的文档）页面找到许多已发布产品的产品文档。或者，你可以访问 Intel® oneAPI DPC++/C++ Compiler 主页，滚动到 Documentation and Code Samples（文档与代码示例）部分查看所有可用文档。

<!-- ==== PAGE 9 ==== -->


### 产品网站与支持

要查找产品信息、注册产品或联系英特尔，请访问 Get Help（获取帮助）页面和 Support（支持）页面，以获取各种自助资源。这些页面包含全面的产品信息，包括：

- 指向 Get Started（快速入门）、Documentation（文档）、Individual Support（个人支持）和 Registration（注册）的链接。
- 指向白皮书、文章和用户论坛等信息的链接。
- 指向产品信息的链接。
- 指向新闻和活动的链接。

### 在线服务中心

访问在线服务中心（Online Service Center），创建并管理你的支持与保修请求。

注意：要获得支持，你必须在 Intel Registration Center（英特尔注册中心）注册你的产品。

### 版本说明

有关系统要求、产品的最新变更、受支持的架构、操作系统和集成开发环境（IDE）的详细信息，请参阅该产品的版本说明（Release Notes）。

### 论坛

你可以在英特尔软件用户论坛中找到有用的信息。你也可以向论坛提交问题。要查看可用论坛列表，请访问 Software Development Tools（软件开发工具）论坛获取一般信息，或访问特定论坛：

- Intel® C++ Compilers
- Intel® oneAPI Data Parallel C++

## 相关信息

### 其他产品信息

如需更多技术产品信息（包括程序、工具和文档），请访问 Development Tools（开发工具）页面。

如需更多产品与编程信息：

- Data Parallel C++: Mastering DPC++ for Programming of Heterogeneous Systems using C++ and SYCL（《数据并行 C++：使用 C++ 和 SYCL 进行异构系统编程》）
- Get Started with the Intel® oneAPI DPC++/C++ Compiler（Intel® oneAPI DPC++/C++ 编译器快速入门）
- Intel® oneAPI DPC++/C++ Compiler 主页
- Intel® Guides and Tutorials（英特尔® 指南与教程）
- Intel® Intrinsics Guide（英特尔® 内建函数指南）
- Intel® oneAPI Programming Guide（英特尔® oneAPI 编程指南）
- Intel® Technical Articles and How-Tos（英特尔® 技术文章与操作指南）

### 补充阅读

强烈建议你阅读以下书籍以深入理解线程。每本书都通过讲解一种特定的编程技术来讨论并行编程的一般概念：

- 如需了解 Intel® Threading Building Blocks（Intel® TBB）的相关信息：
- Reinders, James. Intel Threading Building Blocks: Outfitting C++ for Multi-core Processor Parallelism. O'Reilly, July 2007
