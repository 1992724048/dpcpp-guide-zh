<!-- ==== PAGE 948 ==== -->

兼容性（Compatibility）

调用接口：
默认精度：
int       sycl::ext::intel::math::signbit ( float x );
int       sycl::ext::intel::math::signbit ( double x );
## 兼容性与可移植性（Compatibility and Portability）

本节包含有关语言标准一致性（conformance）、语言兼容性（language compatibility）与可移植性（portability）的信息。

### 标准一致性（Standards Conformance）

#### C/C++ 标准（C/C++ Standards）

Intel® oneAPI DPC++/C++ 编译器通过 Clang 前端支持以下 C/C++ 标准。与你所安装编译器版本对应的 Clang 版本，请参阅编译器发行说明（release notes）。

| 标准 | Intel 功能支持 |
| ---- | ---- |
| C++23 标准（ISO/IEC 14882:2023） | 部分支持 |
| C++20 标准（ISO/IEC 14882:2020） | 部分支持 |
| C++17 标准（ISO/IEC 14882:2017） | 完全支持 |
| C++14 标准（ISO/IEC 14882:2014） | 完全支持 |
| C++11 标准（ISO/IEC 14882:2011） | 完全支持 |
| C++98 标准（ISO/IEC 14882:1998） | 完全支持（export 除外） |
| C23 标准（ISO/IEC 9899:2018） | 部分支持 |
| C17 标准（ISO/IEC 9899:2018） | 部分支持 |
| C11 标准（ISO/IEC 9899:2011） | 部分支持 |
| C99 标准（ISO/IEC 9899:1999） | 完全支持 |

有关 C/C++ 标准的更多信息，请访问 ISO 标准网站（ISO Standards）并搜索你感兴趣的具体标准，例如 ISO/IEC 14882:2020。

C++17 和 C17 是编译器的默认语言标准。你可以使用 `-std` 命令行选项选择其他版本。

#### SYCL 标准（SYCL Standards）

Intel® oneAPI DPC++ 编译器支持 SYCL 2020 规范，并且符合 SYCL 2020 一致性要求。SYCL 标准基于 C++ 标准，Intel® oneAPI DPC++/C++ 编译器的头文件包含部分 C++ 标准头文件。当前适用于 C/C++ 标准的、与库头文件相关的所有限制和约束也同样适用于 SYCL 头文件。

#### SYCL 内核中经测试的标准 C++ API（Tested Standard C++ APIs within SYCL Kernels）

除支持在主机代码中使用外，一组标准 C++17 API 也已在 SYCL 内核中经过测试。有关已测试 API 的完整列表，请参阅 Tested Standard C++ APIs（经测试的标准 C++ API）。

<!-- ==== PAGE 949 ==== -->

#### OpenMP 标准（OpenMP Standards）

Intel® oneAPI DPC++/C++ 编译器支持 OpenMP 应用程序编程接口（Application Programming Interface）5.0 和 5.1 版本的大部分内容。

有关编译器对 OpenMP 5.0 和 5.1 功能支持现状的信息，请参阅 OpenMP Features（OpenMP 功能）。

#### 浮点格式的 IEEE 754-2008 标准（IEEE 754-2008 Standard for Floating-Point Formats）

Intel® IEEE 754-2008 二进制浮点一致性库（Binary Floating-point Conformance Library）符合 IEEE 754-2008 标准中关于 binary32 和 binary64 二进制浮点交换格式的规定。

#### 其他语言与标准信息（Additional Language and Standards Information）

- 有关 C 标准的信息，请访问 http://www.open-std.org/jtc1/sc22/wg14/
- 有关 C++ 标准的信息，请访问 http://www.isocpp.org/
- 有关 OpenMP 标准的信息，请访问 http://www.openmp.org/
- 有关 SYCL 标准的信息，请访问 https://www.khronos.org/sycl/

### GCC 兼容性与互操作性（GCC Compatibility and Interoperability）

#### GCC 兼容性（GCC Compatibility）

Intel® oneAPI DPC++/C++ 编译器与大多数版本的 GNU 编译器集合（GNU Compiler Collection，GCC）兼容。系统要求（System Requirements）中包含兼容版本列表。

使用该编译器创建的 C 语言目标文件与 GCC 及 C/C++ 语言库二进制兼容。你可以使用 Intel® oneAPI DPC++/C++ 编译器或 GCC 编译器将目标文件传递给链接器。

注意：使用带 Clang 前端的编译器（属于某个 Intel 软件开发产品）时，你也可以使用 icx 或 icpx。

Intel® oneAPI DPC++/C++ 编译器支持 GNU 编译器提供的许多语言扩展。

支持语句表达式（statement expressions），但在其中禁止以下内容：

- 动态初始化的局部静态变量
- 局部非 POD 类定义
- try/catch
- 变长数组（variable length arrays）

不允许从语句表达式中分支跳出，也不允许在构造函数初始化器中使用语句表达式。语句表达式中不再允许使用变长数组。

如果汇编代码使用 AT&T* System V/386 语法，Intel® oneAPI DPC++/C++ 编译器支持 GCC 风格的内联汇编（inline ASM）。

#### GCC 互操作性（GCC Interoperability）

如果 C++ 编译器能够将一个编译器生成的目标文件和库与另一个编译器生成的目标文件和库链接起来，且生成的可执行文件能够成功运行，则称这两个 C++ 编译器具有互操作性。

Intel® oneAPI DPC++/C++ 编译器与 GNU 编译器高度兼容。

Intel® oneAPI DPC++/C++ 编译器和 GCC 支持以下预定义宏：

- `__GNUC__`
- `__GNUG__`
- `__GNUC_MINOR__`
- `__GNUC_PATCHLEVEL__`

<!-- ==== PAGE 950 ==== -->

警告：不定义这些宏会导致系统头文件的处理路径不同。这些替代路径可能未经充分测试或可能不兼容。

#### 编译器如何使用 GCC（How the Compiler Uses GCC）

Intel® oneAPI DPC++/C++ 编译器使用系统中的 GNU 工具，例如 GNU 头文件（包括 stdio.h）以及 GNU 链接器和库。因此，编译器必须与你系统上安装的 GCC 或 G++* 版本兼容。

默认情况下，编译器通过 PATH 环境变量确定你安装的是哪个版本的 GCC 或 G++。

如果你希望使用系统默认版本以外的 GCC 或 G++ 版本，则需要使用 `--gcc-toolchain` 编译器选项来指定基础工具链的位置。例如：

- 你想构建某个无法由系统编译器默认版本编译的内容，因此需要使用旧版本以获得兼容性，例如你想使用与系统编译器默认版本不兼容的第三方库时。
- 你想使用比系统默认编译器更新的 GCC 或 G++ 版本。

Intel® oneAPI DPC++/C++ 编译器驱动程序使用默认版本的 GCC/G++（或你指定的版本）来提取头文件和库的位置。

#### 与开源工具的兼容性（Compatibility with Open Source Tools）

Intel® oneAPI DPC++/C++ 编译器改进了对以下开源工具的支持：

- GNU Libtool：一个允许软件包开发者提供通用共享库支持的脚本。
- Valgrind：一个用于调试和分析 x86 处理器上运行的可执行文件的灵活系统。
- GNU Automake：一个从名为 Makefile.am 的文件自动生成 Makefile.in 的工具。

### Microsoft 兼容性（Microsoft Compatibility）

Intel® oneAPI DPC++/C++ 编译器与 Microsoft Visual C++（MSVC）完全源代码兼容且二进制兼容（仅限本机代码）。你可以在 Microsoft Visual Studio 环境中调试使用 Intel® oneAPI DPC++/C++ 编译器构建的二进制文件。

编译器支持使用 `/GS` 选项进行安全检查。你可以在 Microsoft Visual Studio IDE 中通过 C/C++ > Code Generation > Security Check 控制此选项。

#### Microsoft Visual Studio 集成（Microsoft Visual Studio Integration）

该编译器与 Microsoft Visual Studio 2019 和 2022 项目兼容。

#### 不支持的功能（Unsupported Features）

不支持的项目类型：

- Intel® oneAPI DPC++/C++ 编译器不支持基于 .NET 的 CLR C++ 项目类型。具体项目类型因你的 Visual Studio 版本而异，例如：
  - CLR Class Library（CLR 类库）
  - CLR Console App（CLR 控制台应用程序）
  - CLR Empty Project（CLR 空项目）

<!-- ==== PAGE 951 ==== -->

不支持的主要功能：

- COM 属性（COM Attributes）
- C++ Accelerated Massive Parallelism（C++ AMP）
- C++ 的托管扩展（Managed extensions for C++）（新的编译指令（pragma）、关键字和命令行选项）
- 事件处理（新关键字）

部分关键字：

- `__abstract`
- `__box`
- `__delegate`
- `__gc`
- `__identifier`
- `__nogc`
- `__pin`
- `__property`
- `__sealed`
- `__try_cast`
- `__w64`

不支持的预处理器功能：

- 针对带属性代码的 `#import` 指令更改
- `#using` 指令
- managed、unmanaged 编译指令（pragma）
- `_MANAGED` 宏
- runtime_checks 编译指令（pragma）

#### 混合托管与非托管代码（Mix Managed and Unmanaged Code）

如果你在 Microsoft Visual Studio .NET 中使用了 C++ 语言的托管扩展，则可以为你的非托管代码使用本编译器，以获得更好的应用程序性能。请确保托管关键字不要出现在你的非托管代码中。

有关如何混合托管与非托管代码的信息，请参阅 Microsoft 网站上的文章《An Overview of Managed/Unmanaged Code Interoperability》（托管/非托管代码互操作性概述）。

#### 预编译头文件支持（Precompiled Header Support）

在预编译头文件（PCH）的支持方式上，Intel® oneAPI DPC++/C++ 编译器与 Microsoft Visual C++ 编译器之间存在一些差异：

- 由 Intel oneAPI DPC++/C++ 编译器生成的 PCH 信息与 Microsoft Visual Studio 编译器生成的 PCH 信息不兼容。
- Intel oneAPI DPC++/C++ 编译器不支持在同一个编译单元（translation unit）中生成和使用 PCH。

#### 编译与执行差异（Compilation and Execution Differences）

虽然 Intel® oneAPI DPC++/C++ 编译器与 Microsoft Visual C++ 编译器兼容，但一些差异可能会妨碍成功编译。某些源文件在 Intel oneAPI DPC++/C++ 编译器下还可能出现不兼容的生成代码行为。在大多数情况下，修改用户源文件即可让代码在 Intel oneAPI DPC++/C++ 编译器和 Microsoft Visual C++ 编译器下都能成功编译。两个编译器之间的差异如下：

##### 内联标记为 dllimport 的函数（Inlining Functions Marked for dllimport）

Intel oneAPI DPC++/C++ 编译器会尝试内联任何标记为 dllimport 的函数，而 Microsoft 不会。因此，dllimport 例程内部使用的任何调用或变量都需要在链接时可用，否则将导致未解析符号。

以下示例包含两个文件：header.h 和 bug.cpp。

header.h：
```
#ifndef _HEADER_H
#define _HEADER_H
namespace Foo_NS { 
        class Foo2 { 
        public: 
                Foo2(){}; 
                ~Foo2(); 
                static int test(int m_i); 
        }; 
} 
#endif
```
bug.cpp：
```
#include "header.h"
struct Foo2 { 
  static void test(); 
}; 
struct __declspec(dllimport) Foo 
{ 
   void getI() { Foo2::test(); }; 
}; 
struct C  { 
  virtual void test(); 
}; 
void C::test() { Foo p;  p->getI(); } 
int main() { 
   return 0; 
} 
```

##### 枚举位域的有符号性（Enum Bit-Field Signedness）

对于以枚举类型声明的位域的有符号性归属，Intel® oneAPI DPC++/C++ 编译器与 Microsoft Visual C++ 有所不同。Microsoft Visual C++ 始终认为枚举位域是有符号的，即使枚举类型的所有值并非都能由该位域表示。

Intel oneAPI DPC++/C++ 编译器认为枚举位域是无符号的，除非该枚举类型至少有一个值为负的枚举常量。无论何种情况，如果位域声明的位数太少而无法表示枚举类型的所有值，Intel oneAPI DPC++/C++ 编译器都会产生警告。

#### 另请参阅

- `/GS` 编译器选项

<!-- ==== PAGE 952 ==== -->

### 从 Microsoft Visual C++* 移植到 Intel® oneAPI DPC++/C++ 编译器（Port from Microsoft Visual C++* to the Intel® oneAPI DPC++/C++ Compiler）

本节介绍将应用程序从 Windows* 平台的 Microsoft Visual C++* 移植到 Windows 平台的 Intel® oneAPI DPC++/C++ 编译器的基本方法。

<!-- ==== PAGE 953 ==== -->

如果你从 Windows 命令行构建应用程序，可以通过修改 makefile 来调用 Intel® oneAPI DPC++/C++ 编译器（而不是 Microsoft Visual C++），从而将应用程序从 Microsoft Visual C++ 移植到 Intel® oneAPI DPC++/C++ 编译器。

Intel® oneAPI DPC++/C++ 编译器与 Microsoft Visual Studio 的集成提供了一条转换到 Intel® oneAPI DPC++/C++ 编译器的途径，使你能够使用 Intel® oneAPI DPC++/C++ 编译器构建 Visual C++ 项目。本版本的 Intel® oneAPI DPC++/C++ 编译器支持：

- Microsoft Visual Studio 2022
- Microsoft Visual Studio 2019

有关在 Microsoft Visual Studio 中使用 Intel® oneAPI DPC++/C++ 编译器的详细信息，请参阅本文档中的相应章节。

Intel® oneAPI DPC++/C++ 编译器还支持许多你在 Microsoft 工作中已经在使用的编译器选项、宏和环境变量。

#### 修改 Microsoft 应用程序的 makefile（Modify makefiles for Microsoft Applications）

如果你使用 makefile 构建 Microsoft* 应用程序，则需要更改编译器变量的值，改用 Intel® oneAPI DPC++/C++ 编译器。你可能还需要检查 CPPFLAGS 指定的选项。

例如，一个示例 Microsoft makefile：

```
# name of the program 
  PROGRAM = area.exe 
# names of source files 
  CPPSOURCES = area_main.cpp area_functions.cpp 
# names of object files 
  CPPOBJECTS = area_main.obj area_functions.obj 
# Microsoft(R) compiler options 
  CPPFLAGS = /RTC1 /EHsc 
# Use Microsoft C++(R)  
  CPP = cl 
# link objects 
  $(PROGRAM): $(CPPOBJECTS)
     link.exe /out:$@ $(CPPOBJECTS) 
# build objects 
  area_main.obj: area_main.cpp area_headers.h 
  area_functions.obj: area_functions.cpp area_headers.h 
# clean 
  clean:  del  $(CPPOBJECTS) $(PROGRAM)
```

适用于 Intel® oneAPI DPC++/C++ 编译器的修改后 makefile

在使用 Intel® oneAPI DPC++/C++ 编译器运行 nmake 之前，你需要设置正确的环境。在本示例中，只有编译器的名称改为使用 icx：

```
# name of the program 
  PROGRAM = area.exe 
# names of source files 
  CPPSOURCES = area_main.cpp area_functions.cpp 
# names of object files 
  CPPOBJECTS = area_main.obj area_functions.obj 
# Intel oneAPI DPC++/C++ Compiler options
  CPPFLAGS = /RTC1 /EHsc 
# Use the Intel oneAPI DPC++/C++ Compiler
  CPP = icx
# link objects 
  $(PROGRAM): $(CPPOBJECTS)
     link.exe /out:$@ $(CPPOBJECTS) 
# build objects 
  area_main.obj: area_main.cpp area_headers.h 
  area_functions.obj: area_functions.cpp area_headers.h 
# clean 
  clean:  del  $(CPPOBJECTS) $(PROGRAM)
```

<!-- ==== PAGE 954 ==== -->

使用修改后的 makefile，nmake 的输出类似于以下内容：

```
Microsoft (R) Program Maintenance Utility Version 8.00.50727.42 
Copyright (C) Microsoft Corporation. All rights reserved.
        icx /RTC1 /EHsc  /c area_main.cpp area_functions.cpp 
Intel(R) Compiler for applications running on IA-64
Copyright (C) 1985-2006 Intel Corporation. All rights reserved. 
area_main.cpp 
area_functions.cpp
        link.exe /out:area.exe area_main.obj area_functions.obj 
Microsoft (R) Incremental Linker Version 8.00.50727.42 
Copyright (C) Microsoft Corporation. All rights reserved.
```

#### 在 makefile 中使用 IPO（Use IPO in makefiles）

默认情况下，IPO 会生成包含编译器使用的过程间信息的虚拟目标文件（dummy object files）。要链接或使用这些目标文件创建静态库，需要 LLVM 提供的特定工具。要在 makefile 中使用它们，请将对 link 的引用替换为 lld-link，并将对 lib 的引用替换为 llvm-lib。例如：

```
 # name of the program 
  PROGRAM = area.exe 
# names of source files 
  CPPSOURCES = area_main.cpp area_functions.cpp 
# names of object files 
  CPPOBJECTS = area_main.obj area_functions.obj 
# Intel oneAPI DPC++/C++ Compiler options
  CPPFLAGS = /RTC1 /EHsc /Qipo
# Use the Intel oneAPI DPC++/C++ Compiler
  CPP = icx
# link objects 
  $(PROGRAM): $(CPPOBJECTS)
     lld-link.exe /out:$@ $(CPPOBJECTS) 
# build objects 
  area_main.obj: area_main.cpp area_headers.h 
  area_functions.obj: area_functions.cpp area_headers.h 
# clean 
  clean:  del  $(CPPOBJECTS) $(PROGRAM)
```

<!-- ==== PAGE 955 ==== -->

#### 其他注意事项（Other Considerations）

Intel® oneAPI DPC++/C++ 编译器与 Microsoft* 编译器之间存在一些显著差异。在你开始使用 Intel® oneAPI DPC++/C++ 编译器编译代码时，请考虑以下事项。

##### 设置环境（Set the Environment）

编译器安装提供了一个批处理文件 setvars.bat，用于为 Intel® oneAPI DPC++/C++ 编译器设置正确的环境。有关运行 setvars.bat 的信息，请参阅 Specifying the Location of Compiler Components（指定编译器组件的位置）。

##### 使用优化（Use Optimization）

Intel® oneAPI DPC++/C++ 编译器是一款优化编译器，它一开始就假定你希望应用程序在 Intel® 架构上执行时获得更好的性能。因此，某些优化（例如 O2 选项）是编译器默认调用的一部分。默认情况下，Microsoft 会关闭优化，这相当于使用 Od 或 O0 选项编译。O[n] 选项的其他形式对比如下：

| 选项 | Intel® oneAPI DPC++/C++ 编译器 | Microsoft 编译器 |
| ---- | ---- | ---- |
| /Od | 关闭所有优化。与 O0 相同。 | 默认。关闭所有优化。 |
| /O1 | 在适度提升速度的同时减小代码大小。 | 针对最小代码大小优化代码。 |
| /O2 | 默认。偏向于速度优化，同时适度增加代码大小。执行内建函数（intrinsics）展开、循环展开和内联。 | 针对最大速度优化代码。 |
| /O3 | 启用 O2 优化，并启用更激进的优化，例如预取、标量替换以及循环和内存访问转换。 | 不支持。 |

##### 修改配置（Modify Your Configuration）

Intel® oneAPI DPC++/C++ 编译器允许你维护属于编译一部分的配置文件和响应文件。存储在配置文件中的选项适用于每次编译，而存储在响应文件中的选项仅适用于它们在命令行上添加的位置。如果你的 makefile 中有多个适用于每次构建的选项，你可能会发现将这些选项移到配置文件（..\bin\icx.cfg）中会更方便。

<!-- ==== PAGE 956 ==== -->

在多用户网络环境中，icx.cfg 文件中列出的选项通常面向所有使用该编译器的用户。如果你需要单独的配置，可以使用 ICXCFG 环境变量来指定你自己的 .cfg 文件的名称和位置，例如 \my_code\my_config.cfg。

每当你指示编译器使用不同的配置文件时，系统配置文件 icx.cfg 将被忽略。

##### 使用 Intel 库（Use the Intel Libraries）

Intel® oneAPI DPC++/C++ 编译器提供了额外的库，其中包含许多常用函数的优化实现。其中一些函数使用 CPU 分派（CPU dispatch）实现。这意味着在不同的处理器上运行时可能会执行不同的代码。

所提供的库包括 Intel® oneAPI DPC++/C++ 编译器数学库（libm）、短向量数学库（Short Vector Math Library，svml_disp）、libirc 以及其他库。当编译器发现已生成对这些库的引用时，默认会将这些库链接进来。某些库函数（例如 sin 或 memset）可能不需要调用库，因为编译器可能会内联该函数的代码。

###### Intel® oneAPI DPC++/C++ 编译器数学库（libm）

使用 Intel® oneAPI DPC++/C++ 编译器时，在调用需要该库的数学函数时，数学库 libm 默认会被链接进来。某些函数（例如 sin）可能不需要调用该库，因为编译器已经知道如何计算 sin 函数。数学库还包含一些标准数学库中没有的函数。

注意：你不能使用 Microsoft 编译器调用数学库。

libimf 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

###### 短向量数学库（svml_disp）

在进行向量化时，编译器可能会将对 libm 数学库函数的一些调用转换为对 svml_disp 函数的调用。这些函数实现与数学库相同的基本运算，但对操作数的短向量进行操作。这样可以提高效率。在某些情况下，svml_disp 函数的精度略低于等效的 libm 函数。

短向量数学库（SVML）中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

###### libirc

libirc 包含一些常用字符串和内存函数的优化实现。例如，它包含 memcpy 和 memset 的优化版本函数。当编译器看到对 memcpy 和 memset 的调用时，会自动生成对这些函数的调用。编译器还可以将与 memcpy 或 memset 等效的循环转换为对这些函数的调用。

libirc 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

#### 产品与性能信息

性能因使用情况、配置和其他因素而异。更多信息请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

#### 另请参阅

- O 编译器选项
- 使用配置文件（Using Configuration Files）
- 使用响应文件（Using Response Files）
- 指定编译器组件的位置（Specifying the Location of Compiler Components）

<!-- ==== PAGE 957 ==== -->

### 从 GCC* 移植到 Intel® oneAPI DPC++/C++ 编译器（Port from GCC* to the Intel® oneAPI DPC++/C++ Compiler）

本节介绍将应用程序从（GNU 编译器集合*，GNU Compiler Collection*）GCC C/C++ 编译器移植到 Intel® oneAPI DPC++/C++ 编译器的基本方法。这些编译器之间的对应关系如下：

| 语言 | Intel 编译器 | GCC 编译器 |
| ---- | ---- | ---- |
| C | icx | gcc |
| C++ | icpx | g++ |

注意：除非另有说明，术语 "gcc" 同时指 GCC 中的 GCC 和 G++* 编译器。

#### 使用 Intel® oneAPI DPC++/C++ 编译器的优势（Advantages to Using the Intel® oneAPI DPC++/C++ Compiler）

在许多情况下，将应用程序从 gcc 移植到 Intel® oneAPI DPC++/C++ 编译器可以像修改 makefile 以调用 Intel® oneAPI DPC++/C++ 编译器（而不是 gcc）一样简单。

使用 Intel® oneAPI DPC++/C++ 编译器通常会提高应用程序的性能，尤其是那些在 Intel 处理器上运行的应用程序。在许多情况下，你的应用程序在非 Intel 处理器上运行时性能也可能有所改善。使用 Intel® oneAPI DPC++/C++ 编译器编译应用程序时，你可以使用：

- 针对最新 Intel® 架构处理器优化代码的编译器选项。
- 与 GNU 分析器 gprof 类似的先进分析工具（PGO）。
- 高级优化（HLO）。
- 过程间优化（IPO）。
- Intel 内建函数（intrinsics），编译器使用这些函数内联指令，包括各种版本的 Intel® Streaming SIMD Extensions（Intel® 流式 SIMD 扩展）和 Intel® Advanced Vector Extensions（Intel® 高级矢量扩展）。
- 高度优化的 Intel® oneAPI DPC++/C++ 编译器数学库，可获得更高的精度。

由于 Intel® oneAPI DPC++/C++ 编译器与 gcc 兼容且可互操作，因此将 gcc 应用程序移植到 Intel® oneAPI DPC++/C++ 编译器还可获得二进制兼容性的好处。因此，你不必从 gcc 应用程序重新构建库。

Intel® oneAPI DPC++/C++ 编译器还支持许多你在 gcc 工作中已经在使用的编译器选项、宏和环境变量。

#### 等效宏（Equivalent Macros）

Intel® oneAPI DPC++/C++ 编译器与预定义的 GNU* 宏兼容。

有关兼容预定义宏的列表，请参阅 GNU Predefined Macros（GNU 预定义宏）。

#### 产品与性能信息

性能因使用情况、配置和其他因素而异。更多信息请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

#### 另请参阅

- 受支持的环境变量（Supported Environment Variables）

<!-- ==== PAGE 958 ==== -->

#### 修改 GCC 应用程序的 makefile（Modify makefiles for GCC Applications）

如果你使用 makefile 构建 GCC* 应用程序，则需要更改 GCC 编译器变量的值，改用 Intel® oneAPI DPC++/C++ 编译器。你可能还需要检查 CFLAGS 指定的选项。

例如，一个示例 GCC makefile：

```
# Use GCC Compiler 
  CC = gcc 
# Compile-time flags 
  CFLAGS = -O2 -std=c99 
all: area_app 
area_app: area_main.o area_functions.o
    $(CC) area_main.o area_functions.o -o area 
area_main.o: area_main.c
    $(CC) -c $(CFLAGS) area_main.c 
area_functions.o: area_functions.c
    $(CC) -c -fno-asm $(CFLAGS) area_functions.c 
clean: rm -rf *o area
```

适用于 Intel® oneAPI DPC++/C++ 编译器的修改后 makefile

在以下示例中，编译器的名称改为使用 icpx：

```
# Use Intel oneAPI DPC++/C++ Compiler
  CC = icpx
# Compile-time flags 
  CFLAGS = -std=c99 
all: area_app 
area_app: area_main.o area_functions.o
    $(CC) area_main.o area_functions.o -o area 
area_main.o: area_main.c
    $(CC) -c $(CFLAGS) area_main.c 
area_functions.o: area_functions.c
    $(CC) -c -fno-asm $(CFLAGS) area_functions.c 
clean: rm -rf *o area
```

如果你的 GCC 代码包含 Intel® oneAPI DPC++/C++ 编译器不支持的功能（编译器选项、语言扩展、宏、编译指令（pragma）等），必要时你可以使用 GCC 单独编译这些源文件。

<!-- ==== PAGE 959 ==== -->

在上面的 makefile 中，area_functions.c 是一个包含 GCC 独有功能的源文件示例。由于 Intel® oneAPI DPC++/C++ 编译器默认使用 O2 选项，而 GCC 默认使用选项 O0，因此我们指示 GCC 以选项 O2 编译。我们还保留了原始 makefile 中的 -fno-asm 开关，因为该开关不受 Intel® oneAPI DPC++/C++ 编译器支持。以下示例已修改为同时使用 Intel® oneAPI DPC++/C++ 编译器和 GCC：

```
# Use Intel oneAPI DPC++/C++ Compiler
  CC = icpx
# Use gcc for files that cannot be compiled by icpx
  GCC = gcc
# Compile-time flags 
  CFLAGS = -std=c99 
all: area_app 
area_app: area_main.o area_functions.o
    $(CC) area_main.o area_functions.o -o area 
area_main.o: area_main.c
    $(CC) -c $(CFLAGS) area_main.c 
area_functions.o: area_functions.c
    $(GCC) -c -O2 -fno-asm $(CFLAGS) area_functions.c 
clean: rm -rf *o area
```

使用修改后的 makefile 运行 make 的示例输出：

```
icpx -c -std=c99 area_main.c
gcc -c -O2 -fno-asm -std=c99 area_functions.c
icpx area_main.o area_functions.o -o area
```

#### 在 makefile 中使用 IPO（Use IPO in makefiles）

默认情况下，IPO 会生成包含编译器使用的过程间信息的虚拟目标文件。要链接或使用这些目标文件创建静态库，需要 LLVM 提供的特殊工具。要在 makefile 中使用它们，只需将对 ld 的引用替换为 lld-link，将对 ar 的引用替换为 llvm-ar，或者使用 Intel® oneAPI DPC++/C++ 编译器进行链接，如下例所示：

```
# Use Intel oneAPI DPC++/C++ Compiler 
  CC =icpx
# Compile-time flags 
  CFLAGS = -std=c99 -ipo
all: area_app 
area_app: area_main.o area_functions.o
    $(CC) area_main.o area_functions.o -o area 
area_main.o: area_main.c
    $(CC) -c $(CFLAGS) area_main.c 
area_functions.o: area_functions.c
    $(CC) -c $(CFLAGS) area_functions.c 
clean: rm -rf *o area
```

#### 其他注意事项（Other Considerations）

Intel® oneAPI DPC++/C++ 编译器与 GCC* 之间存在一些显著差异。在你开始使用 Intel® oneAPI DPC++/C++ 编译器编译源代码时，请考虑以下事项。

<!-- ==== PAGE 960 ==== -->

##### 设置环境（Set the Environment）

Intel® oneAPI DPC++/C++ 编译器依赖环境变量来确定编译器二进制文件、库、手册页和许可证文件的位置。在某些情况下，这些环境变量与 GCC 使用的环境变量不同。另一个区别是，安装 Intel® oneAPI DPC++/C++ 编译器后，这些变量默认不会被设置。在运行 Intel® oneAPI DPC++/C++ 编译器之前，必须设置以下环境变量：

- PATH：将编译器二进制文件的位置添加到 PATH。
- LD_LIBRARY_PATH：设置生成的可执行文件获取运行时库（*.so 文件）的位置。
- MANPATH：将编译器手册页的位置添加到 MANPATH。

要设置这些环境变量，你可以 source setvars.sh 脚本（例如 source setvars.sh）。

注意：使用 setvars.sh 设置这些环境变量不会与 GCC 产生冲突。你应该能够在同一个 shell 中使用两个编译器。

##### 使用优化（Use Optimization）

Intel® oneAPI DPC++/C++ 编译器是一款优化编译器，它一开始就假定你希望应用程序在 Intel® 架构上执行时获得更好的性能。因此，某些优化（例如 O2 选项）是 Intel® oneAPI DPC++/C++ 编译器默认调用的一部分。GCC 默认关闭优化，这相当于使用选项 O0 编译。O<n> 选项的其他形式对比如下：

| 选项 | Intel® oneAPI DPC++/C++ 编译器 | GCC |
| ---- | ---- | ---- |
| -O0 | 关闭优化。 | 默认。关闭优化。 |
| -O1 | 在适度提升速度的同时减小代码大小。 | 在适度提升速度的同时减小代码大小。 |
| -O2 | 默认。偏向于速度优化，同时适度增加代码大小。与选项 O 相同。执行内建函数（intrinsics）展开、循环展开和内联。 | 只要不增加代码大小就优化速度。例如，不执行循环展开和函数内联。 |
| -O3 | 启用选项 O2 的优化，并启用更激进的优化，例如预取、标量替换以及循环和内存访问转换。 | 在生成更大代码大小的同时优化速度。包括选项 O2 的优化，外加循环展开和内联。 |

##### 面向 Intel® 处理器（Target Intel® Processors）

虽然两个编译器都支持许多针对特定处理器的相同选项，但 Intel 还提供了一些利用特定处理器指令调度来面向最新 Intel® 处理器的选项。

##### 修改配置（Modify Your Configuration）

Intel® oneAPI DPC++/C++ 编译器允许你维护属于编译一部分的配置文件和响应文件。存储在配置文件中的选项适用于每次编译，而存储在响应文件中的选项仅适用于它们在命令行上添加的位置。如果你的 makefile 中有多个适用于每次构建的选项，你可能会发现将这些选项移到配置文件（icx.cfg 或 icpx.cfg）中会更方便。

<!-- ==== PAGE 961 ==== -->

在多用户网络环境中，icx.cfg 或 icpx.cfg 文件中列出的选项通常面向所有使用该编译器的用户。如果你需要单独的配置，可以使用 ICXCFG 或 ICPXCFG 环境变量来指定你自己的 .cfg 文件的名称和位置，例如 /my_code/my_config.cfg。每当你指示编译器使用不同的配置文件时，系统配置文件（icx.cfg 或 icpx.cfg）将被忽略。

##### 使用 Intel 库（Use the Intel Libraries）

Intel® oneAPI DPC++/C++ 编译器提供了额外的库，其中包含许多常用函数的优化实现。其中一些函数使用 CPU 分派（CPU dispatch）实现。这意味着在不同的处理器上运行时可能会执行不同的代码。

所提供的库包括 Intel® oneAPI DPC++/C++ 编译器数学库（libimf）、短向量数学库（libsvml）、libirc 以及其他库。这些库默认会被链接进来。某些库函数（例如 sin 或 memset）可能不需要调用库，因为编译器可能会内联该函数的代码。

注意：Intel 编译器数学库包含针对各种 Intel 平台的性能优化实现。默认情况下，会在运行时为底层硬件选择最佳实现。多线程代码的库分派可能导致看似的数据竞争（data race），某些软件分析工具可能会检测到这些竞争。但是，只要线程运行在 CPUID 相同的核心上，这些数据竞争就是无害的，无需担心。

###### Intel® oneAPI DPC++/C++ 编译器数学库（libimf）

使用 Intel 编译器时，数学库 libimf 默认会被链接进来。某些函数（例如 sin）可能不需要调用该库，因为编译器已经知道如何计算 sin 函数。数学库还包含一些标准数学库中没有的函数。

注意：你不能使用 GCC 调用数学库。

libimf 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

###### 短向量数学库（libsvml）

在进行向量化时，编译器可能会将对 libimf 数学库函数的一些调用转换为对 libsvml 函数的调用。这些函数实现与数学库相同的基本运算，但对操作数的短向量进行操作。这样可以提高效率。在某些情况下，libsvml 函数的精度略低于等效的 libimf 函数。

libimf 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

###### libirc

libirc 包含一些常用字符串和内存函数的优化实现。例如，它包含 memcpy 和 memset 的优化版本函数。当编译器看到对 memcpy 和 memset 的调用时，会自动生成对这些函数的调用。编译器还可以将与 memcpy 或 memset 等效的循环转换为对这些函数的调用。

libirc 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。
