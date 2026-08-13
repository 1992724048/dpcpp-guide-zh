<!-- ==== PAGE 406 ==== -->


内建函数（Intrinsics）

- avx2
- avx512f

## 说明

此关键字指定被调用的函数或变量在目标平台上同样可用。只有标记了此属性的函数或变量才可在目标平台上使用，且只有这些函数可以在目标平台上被调用。

## 内建函数（Intrinsics）

关于 Intel 内建函数的详细介绍和相关信息，请参阅 Intel® C++ Compiler Classic 开发指南与参考（Intel® C++ Compiler Classic Developer Guide and Reference）。Intel® 内建函数指南（Intel® Intrinsics Guide）提供了可用 Intel 内建函数的详细信息以及查找工具。

以下是一些一般性信息：

- 内建函数是汇编级编码的函数，使您可以用 C++ 函数调用和变量来代替汇编指令。
- 内建函数只能在主机上使用。
- 内建函数以内联方式展开，消除了函数调用开销。内建函数与使用内联汇编具有相同的优势，可以提高代码可读性、辅助指令调度，并有助于减少调试工作。
- 内建函数提供了对无法使用 C 和 C++ 语言标准结构生成的指令的访问途径。

**注意：** 要在 Intel® oneAPI DPC++/C++ 编译器中运用基于内建函数的代码，请执行以下操作：

- 包含附带内建函数声明的 `immintrin.h` 头文件。
- 使用 `__attribute__((target(<required target>)))` 来标记打算在特定目标架构上执行的函数。

这样做的好处是：编译单元中不使用内建函数的部分可以用默认架构进行编译，而使用内建函数的函数则可以针对特定架构进行编译。

关于 target 属性的更多信息，请参见 target。

## 内建函数在 Intel 处理器上的可用性

并非所有 Intel® 处理器都支持所有内建函数。关于 Intel® 处理器支持哪些内建函数的信息，请访问产品规范（Product Specification）的处理器（Processors）页面。处理器规格查找工具（Processor Spec Finder）可直接链接到所有处理器文档，数据表（datasheets）则列出了每款处理器支持的功能，包括内建函数。

## 库

Intel® oneAPI DPC++/C++ 编译器允许您使用 Microsoft Visual C++ 附带的全部标准运行时库。本节所述的选项可帮助您确定应用程序使用了哪些库。
