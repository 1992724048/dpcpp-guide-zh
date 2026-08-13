<!-- ==== PAGE 10 ==== -->
- Reinders, James. Pro TBB: C++ Parallel Programming with Threading Building Blocks . Apress, July 2019
- 关于 OpenMP 技术的信息：
- Chapman, Barbara, Gabriele Jost, Ruud van der Pas, and David J. Kuck (foreword). Using OpenMP: Portable Shared Memory Parallel Programming. MIT Press, October 2007
- Thomas la Cour Jansen. Basic Parallel Programming with OpenMP: A guide to cutting your scientific calculations in smaller pieces.. TLC Publishing, August 2017
- Timothy G. Mattson, Yun (Helen) He, Alice E. Koniges. The OpenMP Common Core: Making OpenMP Simple Again. MIT Press, October 2019
- 关于 Microsoft Win32 线程的信息（面向 Windows 用户）：
- Woodring, Mike, and Cohen, Aaron. WIN32 Multithreaded Programming, O'Reilly Media, December 1997
- Akhter, Shameem, and Jason Roberts. Multi-Core Programming: Increasing Performance through Software Multithreading. Intel Press, April 2006

Intel 不认可这些书籍，也不推荐它们优于同类主题的其他书籍。

# 编译器设置（Compiler Setup）

你可以通过命令行、Eclipse 或 Microsoft Visual Studio 使用 Intel® oneAPI DPC++/C++ 编译器。这些 IDE 在各自的章节中有更详细的说明。

## 使用命令行（Use the Command Line）

本节介绍命令行界面（Command Line Interface，CLI）的相关信息。

### 指定组件位置（Specify Component Locations）

在调用编译器之前，你必须设置某些环境变量（environment variable），以定义与编译器相关组件的位置。在每个终端会话中、调用编译器之前都应设置环境变量。如果不设置这些变量，编译器的行为可能会无法预测。编译器附带环境配置脚本，用于配置你的构建和开发环境变量：

- 在 Linux 上，该文件是一个名为 setvars.sh 的 shell 脚本。
- 在 Windows 上，该文件是一个名为 setvars.bat 的批处理文件。

**注意：** Intel oneAPI DPC++/C++ 编译器仅在 64 位 Linux 和 Windows 操作系统上设计和测试，不支持 32 位操作系统。此外，编译器不支持 macOS 操作系统。

### 设置 CLI 开发环境变量（Set Environment Variables for CLI Development）

**注意：** 统一目录布局（Unified Directory Layout）自 2024.0 版本开始实施。如果你安装了多个工具包版本，统一目录布局可确保你的开发环境为每个已安装的工具包版本包含正确的组件版本。

2024.0 之前使用的目录布局——组件目录布局（Component Directory Layout）——在新装和现有安装中仍然受支持。

<!-- ==== PAGE 11 ==== -->

有关统一目录布局的详细信息，包括如何初始化环境及其优势，请参阅《将 setvars 和 oneapi-vars 脚本用于 Linux》。

在通过命令行界面（CLI）使用编译器之前，必须先配置编译器的环境变量。你可以通过运行脚本 setvars（组件目录布局）或 oneapi-vars（统一目录布局）来设置环境变量。默认情况下，setvars.sh 或 oneapi-vars.sh 脚本对环境所做的更改仅应用于你执行该环境脚本的终端会话。对于每个新的终端会话，都必须重新执行该脚本。

关于使用 setvars.sh 或 oneapi-vars.sh 脚本的详细说明，请参阅《将 setvars 和 oneapi-vars 脚本用于 Linux》。

你也可以按照《在 Linux 上使用环境模块文件》中的说明，为 setvars.sh 进行一次性设置。

**Linux**

在编译前，通过执行 shell 脚本 setvars.sh（sourcing）来设置环境变量。根据所使用的 shell，你可以使用 source 命令或 .（点）来执行 shell 脚本，对 .sh 脚本的规则如下：

使用 source：

```
source /<install-dir>/setvars.sh <arg1> <arg2> … <argn> 
```

示例：

```
source /opt/intel/oneapi/setvars.sh intel64
```

使用 .（点）：

```
. /<install-dir>/setvars.sh <arg1> <arg2> … <argn>
```

示例：

```
. /opt/intel/oneapi/setvars.sh intel64
```

使用 `source /<install-dir>/setvars.sh --help` 可查看更多 setvars 用法信息。

编译器环境脚本文件接受一个可选的目标架构参数 <arg>：

- intel64：为基于 Intel® 64 架构的目标生成代码并使用相应的库。
- --include-intel-llvm：将 Intel 编译器的 clang 二进制文件夹（bin-llvm）添加到 PATH。

如果你希望 setvars.sh 脚本在所有终端会话中自动运行，请将 source setvars.sh 命令添加到你的启动文件中。例如，在 .bash_profile 中针对 Intel® 64 架构目标的条目内添加。

如果未设置正确的环境变量，尝试执行已编译的程序时可能会出现类似下面的错误：

```
./a.out: error while loading shared libraries:
libimf.so: cannot open shared object file: No such file or directory
```

<!-- ==== PAGE 12 ==== -->

**Windows**

在正常情况下，你不需要运行 setvars.bat 批处理文件。Windows 开始菜单中的终端快捷方式——Intel oneAPI command prompt for <target architecture> for Visual Studio <year>——会自动设置这些变量。

更多信息，请参阅《在 Windows 上使用命令行》。

如果命令行不是通过开始菜单中提供的某个命令提示符菜单项打开的，或者你想在自有的脚本中使用编译器，则需要运行 setvars 批处理文件。

setvars 批处理文件会将编译器和库使用的 DLL 目录插入到现有 Path 的开头。由于这些目录排在前面，因此会先于 Windows（及其他应用程序）提供的原始 Path 中的目录被搜索。如果原始 Path 包含与编译器和库添加的文件同名的目录，这一点尤为重要。

setvars 批处理文件接受多个可选参数；以下两个参数用于编译器和库的初始化：

```
<install-dir>\setvars.bat [<arg1>] [<arg2>]
```

其中 <arg1> 为可选，可以是：

- intel64：为 Intel® 64 架构（主机和目标）生成代码并使用相应的库。
- --include-intel-llvm：将 Intel 编译器的 clang 二进制文件夹（bin-llvm）添加到 PATH。

<arg2> 为可选。如果指定，则取以下值之一：

- vs2022：Microsoft Visual Studio 2022
- vs2019：Microsoft Visual Studio 2019

如果你的系统安装了多个版本的 Visual Studio（例如 2022 Professional 和 2022 Enterprise），自动搜索安装位置时使用以下优先级（在特定年份内）：

- Professional
- Enterprise
- Community

可以使用 VS20??INSTALLDIR 环境变量（VS2022INSTALLDIR、VS2019INSTALLDIR 等）指定首选版本。

如果未指定 <arg1>，脚本默认使用 intel64 参数。如果未指定 <arg2>，脚本使用安装过程中检测到的最高版本的 Microsoft Visual Studio。

**另请参阅**

- 调用编译器（Invoke the Compiler）

### 使用命令行前的要求（Requirements Before Using the Command Line）

在使用命令行之前，你可能需要设置某些环境变量。更多信息，请参阅《指定编译器组件的位置》。

### 编译器驱动程序（Compiler Drivers）

Intel® oneAPI DPC++/C++ 编译器提供多个驱动程序（driver），可用于从命令行调用编译器。请为你的具体项目使用合适的驱动程序。

| 语言 | Linux 编译器驱动程序 | Windows 编译器驱动程序 | 选项风格 | 备注 |
| ---- | ---- | ---- | ---- | ---- |
| C | icx | icx-cc | Clang-style（Clang 风格） | icx 是 Linux 上推荐的默认 C 驱动程序。如果你对 C++ 源文件使用 icx，它将作为 C++ 文件编译。使用 icx 链接 C 目标文件。icx-cc 是 icx 的 Microsoft 兼容变体。 |
| C++ | icpx | icpx | Clang-style（Clang 风格） | icpx 是 Linux 上推荐的默认 C++ 驱动程序。如果你对 C 源文件使用 icpx，它将作为 C++ 文件编译。使用 icpx 链接 C++ 目标文件。 |
| C/C++ | icx-cl（见备注） | icx | MSVC-style（MSVC 风格） | icx 是 Windows 上推荐的默认驱动程序。icx-cl 是 icx 的 Microsoft 兼容变体。注意：在 Linux 上，icx-cl 是实验性的，需要 Microsoft Visual Studio 包。 |

<!-- ==== PAGE 13 ==== -->

### 使用命令行调用编译器（Use the Compiler from the Command Line）

使用以下语法在命令行调用编译器：

```
{compiler driver} [option] file1 [file2...]
```

| 参数 | 说明 |
| ---- | ---- |
| option | 表示一个或多个命令行选项。 |

<!-- ==== PAGE 14 ==== -->

| 参数 | 说明 |
| ---- | ---- |
| option | 在 Linux 系统上，编译器识别以连字符（-）开头的一个或多个字母。在 Windows 上，选项以连字符（-）或斜杠（/）开头。这也包括链接器选项。调用编译器时不要求必须指定选项。编译器的默认行为意味着调用编译器时某些选项默认为开启。 |
| file1, file2... | 表示要由编译器处理的一个或多个文件。 |

例如：

```
icpx hello-world.cpp
```

对于 SYCL 编译，请将 -fsycl 选项与 C++ 驱动程序一起使用：

```
icpx -fsycl hello-world.cpp
```

**Linux**

在 Linux 上调用编译器时：

- 编译并链接输入源文件。
- 生成一个可执行文件：a.out
- 将 a.out 放在当前目录中。

**Windows**

在 Windows 上调用编译器时：

- 编译并链接输入源文件，生成目标文件，目标文件使用相应源文件的名称，但扩展名为 .obj。
- 生成一个可执行文件，使用命令行上第一个输入文件的名称，但扩展名为 .exe。
- 将所有文件放在当前目录中。

#### 使用命令行调用编译器的其他方法（Other Methods for Using the Command Line to Invoke the Compiler）

- 通过命令行使用 makefile：使用 makefile 指定多个不同路径的文件，并保存这些信息供多次编译使用。有关使用 makefile 的更多信息，请参阅《使用 Makefile 编译应用程序》。
- 通过命令行使用批处理文件：创建并使用 .bat 文件，以所需的一组选项执行编译器，而无需在每次需要重新编译时重新输入命令。

**另请参阅**

- 指定编译器组件的位置（Specify the Location of Compiler Components）
- 了解文件扩展名（Understand File Extensions）
- 使用 Eclipse（Use Eclipse）
- 使用 Microsoft Visual Studio（Use Microsoft Visual Studio）
- 使用 Makefile 编译应用程序（Use Makefiles to Compile Your Application）

### 在 Windows 上使用命令行（Use the Command Line on Windows）

编译器提供了一个快捷方式，可在已设置适当环境变量的情况下访问命令行。

<!-- ==== PAGE 15 ==== -->

要从命令行调用编译器：

1. 打开 Windows 开始菜单。
2. 在开始菜单的应用程序（程序）列表中找到 Intel oneAPI 2025 文件夹。
3. 左键单击文件夹名称并选择你的组件。显示的命令提示符取决于你机器上安装的 Microsoft Visual Studio 版本。
4. 右键单击命令提示符图标，将其固定到任务栏。此步骤为可选操作。
5. 命令行随即打开。

你可以使用 Windows 命令提示符识别的任何命令，以及一些附加命令。由于命令行在 Windows 的上下文中运行，你可以轻松地在命令行与 Windows 的其他应用程序之间切换，也可以同时打开多个命令行实例。

完成命令行工作后，使用 exit 命令关闭并结束会话。

### 文件扩展名（File Extensions）

#### 输入文件扩展名（Input File Extensions）

Intel® oneAPI DPC++/C++ 编译器可识别下表中列出的扩展名的输入文件：

| 文件名（与操作系统无关） | 文件名（Linux） | 文件名（Windows） | 解释 | 操作 |
| ---- | ---- | ---- | ---- | ---- |
| file.c | | | C 源文件 | 传递给编译器。 |
| file.C<br>file.CC<br>file.cc<br>file.cpp<br>file.cxx | | | C++ 源文件 | 传递给编译器。 |
| file.a | file.so | file.lib | 库文件 | 传递给链接器。 |
| file.i | | | 预处理后的文件 | 传递给编译器。 |
| file.o | | file.obj | 目标文件 | 传递给链接器。 |
| file.s | file.S | file.asm | 汇编文件 | 传递给汇编器。 |

#### 输出文件扩展名（Output File Extensions）

Intel® oneAPI DPC++/C++ 编译器生成下表中列出的扩展名的输出文件：

<!-- ==== PAGE 16 ==== -->

| 文件名（与操作系统无关） | 文件名（Linux） | 文件名（Windows） | 说明 |
| ---- | ---- | ---- | ---- |
| file.i | | | 预处理后的文件：使用 -E 选项生成。 |
| file.o | | file.obj | 目标文件：Linux：使用 -c 选项生成。-o 选项允许你重命名输出的目标文件。Windows：使用 -c 选项生成。/Fo 选项允许你重命名输出的目标文件。 |
| file.s | | file.asm | 汇编语言文件：Linux：使用 -S 选项生成。-s 选项允许你重命名输出的汇编文件。Windows：使用 -S 选项生成。/Fa 选项允许你重命名输出的汇编文件。 |
| a.out | | file.exe | 可执行文件：由默认编译生成。Linux：-o 选项允许你重命名输出的可执行文件。Windows：/Fe 选项允许你重命名输出的可执行文件。 |

**另请参阅**

- 调用编译器（Invoke the Compiler）
- 指定编译器文件（Specify Compiler Files）

### 使用 Makefile 进行编译（Use Makefiles for Compilation）

本主题介绍如何使用 makefile 编译应用程序。你可以使用 makefile 指定多个不同路径的文件，并保存这些信息供多次编译使用。

<!-- ==== PAGE 17 ==== -->

**Linux**

要从命令行使用编译器运行 make，请确保 PATH 环境变量中包含 /usr/bin 和 /usr/local/bin。

如果你使用 C shell，可以编辑 .cshrc 文件并添加以下内容：

```
setenv PATH /usr/bin:/usr/local/bin:$PATH
```

要使用编译器，你的 makefile 必须包含 CC=icx、CC=icpx 或 CC=icpx -fsycl 的设置。在命令行上使用相同的设置，以指示 makefile 使用该编译器。如果你的 makefile 是为 GCC 编写的，则需要更改编译器不认识的命令行选项。使用以下语法运行 make：

```
make -f yourmakefile
```

其中 -f 是 make 命令中用于指定特定 makefile 名称的选项。

**Windows**

要使用 makefile 编译源文件，请使用以下语法运行 nmake 命令：

```
nmake /f [makefile_name.mak] CPP=[compiler_name] [LINK32=[linker_name]
```

示例：

```
nmake /f your_project.mak CPP=icx LINK32=link
```

**注意：** 如果你有 icx-cl -fsycl 不接受的 link/xilink 特有选项，请确保所有链接器特有选项放在 /link 选项之后。

| 参数 | 说明 |
| ---- | ---- |
| /f | 用于指定 makefile 的 nmake 选项。 |
| your_project.mak | 用于生成目标文件和可执行文件的 makefile。 |
| CPP | 生成目标文件和可执行文件的预处理器/编译器。（此宏的名称可能因你的 makefile 而异。） |
| LINK32 | 所使用的链接器。 |

nmake 命令根据 your_project.mak makefile 中指定的信息创建目标文件（.obj）和可执行文件（.exe）。

**另请参阅**

- 修改你的 makefile（Linux）（Modify Your makefile (Linux)）
- 修改你的 makefile（Windows）（Modify Your makefile (Windows)）

### 在编译器中使用 CMake（Use CMake with the Compiler）

**Linux**

在 Linux 上支持将 CMake 与编译器一起使用。使用 CMake 时，通过 icx（变体）二进制文件启用编译器。你可能需要将 CC/CXX 或 CMAKE_C_COMPILER /CMAKE_CXX_COMPILER 设置为 icx/icpx。例如：

```
cmake -DCMAKE_C_COMPILER=icx -DCMAKE_CXX_COMPILER=icpx …
```

<!-- ==== PAGE 18 ==== -->

**Windows**

在 Windows 上支持将 CMake 与编译器一起使用。使用 CMake 时，通过 icx（变体）二进制文件启用编译器。你可能需要将 CC/CXX 或 CMAKE_C_COMPILER /CMAKE_CXX_COMPILER 设置为 icx。Windows 环境中支持的生成器（generator）是 Ninja。例如：

```
cmake -DCMAKE_C_COMPILER=icx -DCMAKE_CXX_COMPILER=icx -GNinja … 
```

**注意：** 如果你的 Microsoft Visual Studio 2022 默认 CMake 版本早于 3.23.0，你需要安装 CMake 3.25（或更高版本），并用新的 CMake 可执行文件更新 Microsoft Visual Studio。为此更新请编辑 CMakeSettings.json 文件。Linux 使用 CMake 3.23.5 及更高版本。

在 Windows 上对类 GNU 编译器驱动程序（icx-cc、icpx）的 CMake 支持正在添加中，需要更新的版本。更多信息将在编译器的未来版本中提供。

#### 启用编译器（Enable the Compiler）

有两种方式可以为你的项目启用编译器：IntelSYCLConfig 和 IntelDPCPPConfig。我们推荐使用 IntelSYCLConfig 方式，因为它与事实上的行业标准兼容，而且 IntelDPCPPConfig 未来有可能被弃用。

**IntelSYCLConfig**

按以下步骤为你的项目启用 SYCL 编译器。

1. 将以下代码片段添加到项目的 CMakeLists.txt 中：
   a. 最低 CMake 版本检查：
   ```
   if (CMAKE_HOST_WIN32)
   # need CMake 3.25.0+ for IntelLLVM support of target link properties on Windows
   cmake_minimum_required(VERSION 3.25)
   else()
   # CMake 3.23.5 is the minimum recommended for IntelLLVM on Linux
   cmake_minimum_required(VERSION 3.23.5)
   endif()
   ```
   b. 在定义 project() 之后，将 IntelSYCLConfig 包添加到项目中：
   ```
   find_package(IntelSYCL REQUIRED)
   ```
   这会导入随编译器附带的异构编译配置包（IntelSYCLConfig.cmake）。包目录位于 icx bin 目录的父目录中。
   c. 将需要 SYCL 支持的源文件添加到 add_sycl_to_target()。如果未向 add_sycl_to_target() 指定任何源文件，则会对所有源文件启用 SYCL 编译，这可能会显著影响编译时间：
   ```
   add_executable(target_proj A.cpp B.cpp offload1.cpp offload2.cpp)
   add_sycl_to_target(TARGET target_proj SOURCES offload1.cpp offload2.cpp)
   ```
2. 为 C 或 C++ 选择适当的编译器。具体设置请参阅上面的 Linux 和 Windows 部分。
3. 照常运行 CMake 并构建应用程序。

**IntelDPCPPConfig**

按以下步骤为你的项目启用 DPC++ 编译器：

1. 将以下代码片段添加到项目的 CMakeLists.txt 中：
   ```
   cmake_minimum_required(VERSION 3.23.0)
   ```
   以及：
   ```
   find_package(IntelDPCPP REQUIRED)
   ```
   第二个代码片段用于启用编译器。异构编译配置包（IntelDPCPPConfig.cmake）随编译器附送。包目录位于 icx bin 目录的父目录中。
2. 为 C 或 C++ 选择适当的编译器。具体设置请参阅上面的 Linux 和 Windows 部分。
3. 照常运行 CMake 并构建应用程序。
4. 异构编译配置包还公开了其他可能需要的变量。更多信息请参阅该包。

#### 构建并运行（Build and Run）

CMake 支持在 Windows 和 Linux 命令行上使用。CMakeLists.txt 使用各平台支持的最低 CMake 版本，为 Windows 或 Linux 构建 simple.cpp 中的 SYCL 应用程序。以下示例使用 SYCL：

```
if (CMAKE_HOST_WIN32)
    # need at least CMake 3.25 for IntelLLVM support of IntelSYCL package on Windows
    cmake_minimum_required(VERSION 3.25)
else()
    # CMake 3.23.5 is the minimum recommended for IntelLLVM on Linux
    cmake_minimum_required(VERSION 3.23.5)
endif()
project(simple-sycl LANGUAGES CXX)
find_package(IntelSYCL REQUIRED)
add_executable(simple simple.cpp)
add_sycl_to_target(TARGET simple  SOURCES simple.cpp )
```

<!-- ==== PAGE 19 ==== -->

project CMake 指令告知 CMake 此项目的名称以及它使用 C++。使用 C、Fortran 或其他语言的项目可以在 LANGUAGES 参数中列出所用的语言。

find_package 指令告知 CMake 在 oneAPI 发行版中使用 IntelSYCL 模块。在 Linux 上运行 setvars.sh 或在 Windows 上运行 setvars.bat 之后，IntelSYCL 位于 CMake 的搜索路径中。IntelSYCL 模块设置使用 SYCL 构建项目所需的编译器和链接器标志。

add_executable 指令告知 CMake 使用哪些源文件来构建 simple 应用程序。

一个可与上述 CMakeLists.txt 配合使用的 simple.cpp 示例如下：

```
#include <iostream>
#include <sycl/sycl.hpp>
#include <cmath>
int main(int argc, char* argv[])
{
    sycl::queue queue;
    std::cout << "Using "
        << queue.get_device().get_info<sycl::info::device::name>()
        << std::endl;
    // Compute the first n_items values in a well known sequence
    constexpr int n_items = 16;
    int *items = sycl::malloc_shared<int>(n_items, queue);
```

<!-- ==== PAGE 20 ==== -->

```
    queue.parallel_for(sycl::range<1>(n_items), [items] (sycl::id<1> i) {
        double x1 = pow((1.0 + sqrt(5.0))/2, i);
        double x2 = pow((1.0 - sqrt(5.0))/2, i);
        items[i] = round((x1 - x2)/sqrt(5));
    }).wait();
    for(int i = 0 ; i < n_items ; ++i) {
        std::cout << items[i] << std::endl;
    }
    free(items, queue);
    return 0;
}
```

要构建并运行该 simple 应用程序，请将 CMakeLists.txt 和 simple.cpp 放在同一目录中。在项目子目录中使用适合你平台的编译器构建应用程序。

**Linux**

```
mkdir build
cd build
cmake -G Ninja -DCMAKE_CXX_COMPILER=icpx ..
cmake --build .
./simple
```

**Windows**

```
mkdir build
cd build
cmake -G Ninja -DCMAKE_CXX_COMPILER=icx ..
cmake –build .
.\simple.exe
```

已知 Linux 的 Makefile 生成器可与 Intel oneAPI 编译器和 CMake 配合使用。其他构建生成器可能也可以工作，但尚未经过全面测试。

### 将 CMake 与 Intel® oneAPI 工具包一起使用（Use CMake with Intel® oneAPI Toolkits）

有关在 oneAPI 生态系统中使用 CMake 的一般信息，请访问《如何将 CMake 与 Intel® oneAPI 工具包一起使用》。

### 使用编译器选项（Use Compiler Options）

编译器选项（compiler option）是区分大小写的命令行表达式，用于改变编译器的默认行为。编译程序时不要求必须使用编译器选项，但它们可以控制应用程序的不同方面，例如：

- 代码生成
- 优化
- 输出文件（类型、名称、位置）
- 链接属性
- 可执行文件的大小
- 可执行文件的速度

**Linux**

在命令行指定编译器选项时，适用以下语法：

```
[invocation] [option] [@response_file] file1 [file2...]            
```

invocation（调用命令）为 icx、icpx 或 icpx -fsycl。option 表示零个或多个编译器选项，file 可以是以下任意一种：

<!-- ==== PAGE 21 ==== -->

- C 或 C++ 源文件（.C、.c、.cc、.cpp、.cxx、.c++、.i、.ii）
- 汇编文件（.s、.S）
- 目标文件（.o）
- 静态库（.a）

编译 C 语言源文件时，使用 icx 调用编译器。编译 C++ 语言源文件或 C 与 C++ 混合时，使用 icpx 调用编译器。编译基于 SYCL 的源文件时，使用 icpx -fsycl 调用编译器。

**Windows**

在命令行指定编译器选项时，适用以下语法：

```
[invocation] [option] [@response_file] file1 [file2 ...] [/link linker_option]
```

invocation（调用命令）为 icx。option 表示零个或多个编译器选项，linker_option 表示零个或多个链接器选项，file 可以是以下任意一种：

- C 或 C++ 源文件（.c、.cc、.cpp、.cxx、.i）
- 汇编文件（.asm）
- 目标文件（.obj）
- 静态库（.lib）

可选的 response_file（响应文件）是一个文本文件，列出编译期间要包含的编译器选项。更多信息请参阅《使用响应文件》。

#### 默认行为（Default Operation）

编译器默认启用许多选项。在此示例中，编译器在编译中包含 O2 选项（以及其他默认选项）。以 C++ 为例：

**Linux**

```
icpx main.c
```

**Windows**

```
icx main.c
```

每次调用编译器时，相应配置文件（configuration file）中列出的选项都会覆盖与之竞争的任何默认选项。例如，如果你的配置文件包含 O3 选项，编译器将使用 O3 而不是默认的 O2 选项。使用配置文件列出编译器在每次编译时都要使用的选项。请参阅《使用配置文件》。

**注意：** 默认的 .cfg 文件对编译器无效。你可以使用 -config<name> 选项来代替默认的 .cfg 文件。<name> 可以是 bin 目录中的配置文件，也可以使用你选择的 .cfg 文件的完整路径。

在命令行环境变量中指定的选项会覆盖任何与之竞争的默认选项以及配置文件中列出的选项。

最后，命令行上使用的选项会覆盖可能在其他地方指定的任何竞争选项（默认选项、配置文件中的选项以及命令行环境变量中指定的选项）。如果你指定了 O1 选项，该选项设置将优先于竞争的默认选项、配置文件中的竞争选项，以及命令行环境变量中的竞争选项。

<!-- ==== PAGE 22 ==== -->

源代码中的某些 #pragma 语句可以覆盖命令行上指定的竞争选项。如果代码中的某个函数前有 #pragma optimize("", off)，则该函数的优化会被关闭。即使 O2 优化默认开启、配置文件中列出了 O3、命令行上为程序其余部分指定了 O1，此覆盖仍然有效。

#### 使用竞争选项（Use Competing Options）

编译器从左到右读取命令行选项。如果编译包含竞争选项，编译器使用最靠右的那个。以 C++ 为例：

**Linux**

```
icpx –xSSSE3 main.c file1.c –xSSE4.2 file2.c
```

**Windows**

```
icx /QxSSSE3 main.c file1.c /QxSSE4.2 file2.c
```

编译器将 [Q]xSSSE3（或 O1）和 [Q]xSSE4.2（或 O2）视为同一选项的两种形式，只能使用其中一种。由于 [Q]xSSE4.2（或 O2）位于最后（最靠右），因此使用它们。

命令行上指定的所有选项都用于编译每个文件。编译器不会使用特定选项单独编译某个文件。

此规则的一个罕见例外是 Linux 上的 -x 类型选项。以 C++ 为例：

**Linux**

```
icpx -x c file1 -x c++ file2 -x assembler file3
```

type 参数用于向编译器标识每个文件的类型。

#### 使用带参数的选项（Use Options with Arguments）

编译器选项可以简单到只有一个字母，例如选项 E。许多选项接受或要求参数。例如，O 选项接受一个单值参数，编译器用它来确定优化程度。其他选项要求至少一个参数，也可以接受多个参数。

对于大多数接受参数的选项，如果选项和参数无法识别，编译器会发出警告。如果你指定 O9，编译器会发出警告，然后忽略无法识别的 O9 选项并继续编译。

O 选项不要求参数，但还有其他必须带参数的选项。I 选项要求一个标识要添加到包含文件搜索路径的目录的参数。如果使用该选项而不带参数，编译器将无法完成编译。

#### 选项的其他形式（Other Forms of Options）

你可以使用否定约定来打开或关闭某些选项。例如，[Q]ipo 选项（以及其他许多选项）包含否定形式 -no-ipo（Linux）和 /Qipo-（Windows），用于改变选项的状态。

#### 选项类别（Option Categories）

调用 Intel oneAPI DPC++/C++ 编译器并指定编译器选项时，你有广泛的选择来影响编译器的默认行为。Intel oneAPI DPC++/C++ 编译器的选项通常对应以下一个或多个类别：

- 高级优化
- 代码生成
- 兼容性
- 编译器诊断信息
<!-- ==== PAGE 23 ==== -->
- 组件控制（不适用于设备编译。）
- 数据
- 浮点
- 内联
- 过程间优化（IPO）
- 语言
- 链接/链接器
- 其他
- 卸载（offload）编译、OpenMP 与并行处理
- OpenMP 与并行处理
- 优化
- 优化报告
- 输出
- 预处理器

**另请参阅**

- qopt-report, Qopt-report
- 使用配置文件（Use Configuration Files）

### 指定编译器文件（Specify Compiler Files）

#### 指定包含文件（Specify Include Files）

编译器在默认系统区域以及 I 编译器选项指定的位置搜索包含文件（include file）。编译器按以下顺序在目录中搜索包含文件：

1. I 选项指定的目录。
2. 环境变量中指定的目录。
3. 默认包含目录。

使用 -nostdinc（Linux）或 X（Windows）选项可从包含文件搜索路径中移除默认目录。

例如，要指示编译器搜索 /alt/include 路径而不是默认路径，请使用以下命令：

**Linux**

```
icpx -nostdinc -I/alt/include prog1.cpp
```

**Windows**

```
icx /X /I\alt\include prog1.cpp 
```

#### 指定汇编文件（Specify Assembly Files）

你可以使用 -S 和 -o 选项（Linux）或 /Fa 选项（Windows）为汇编文件指定其他名称。编译器生成名为 myasm.s（Linux）或 myasm.asm（Windows）的汇编文件：

**Linux**

```
icpx -S -o myasm.s x.cpp 
```

**Windows**

```
icx /Famyasm x.cpp  
```

<!-- ==== PAGE 24 ==== -->

#### 指定目标文件（Specify Object Files）

你可以使用 -c 和 -o 选项（Linux）或 /Fo 选项（Windows）为目标文件指定其他名称。在此示例中，编译器生成名为 myobj.o（Linux）或 myobj.obj（Windows）的目标文件：

**Linux**

```
icpx -c -o myobj.o x.cpp
```

**Windows**

```
icx /Fomyobj x.cpp 
```

**另请参阅**

- -c 编译器选项
- /Fa 编译器选项
- /Fo 编译器选项
- I 编译器选项
- -o 编译器选项
- -S 编译器选项
- X 编译器选项
- 支持的环境变量（Supported Environment Variables）

### 转换项目以使用所选编译器（Convert Projects to Use a Selected Compiler）

你可以使用命令行界面 ICProjConvert<version>.exe 将你的 Intel® C++ 项目转换为 Microsoft Visual C++ 项目，反之亦然。语法如下：

```
ICProjConvert<version>.exe <sln_file | prj_files> </VC[:"VCtoolset name"] | /IC[:"ICtoolset 
name"]> [/q] [/nologo] [/msvc] [/s] [/f]
```

其中：

| 参数 | 说明 |
| ---- | ---- |
| version | ICProjConvert 的版本号。取值为 191 或 192。 |
| sln_file | 解决方案文件的路径，该文件将被修改为使用指定的项目系统。 |
| prj_files | 项目文件列表（以空格分隔，或使用通配符），这些文件将被修改为使用指定的项目系统。 |
| /VC | 转换为使用 Microsoft Visual C++ 项目系统。 |
| VCtoolset name | 可能的值为 v142（Microsoft Visual Studio 2019）或 v143（Microsoft Visual Studio 2022）。 |
| /IC | 转换为使用 Intel® C++ 项目系统。 |
| ICtoolset name | 例如 Intel C++ Compiler 2021.1。根据集成版本的不同，支持的名称值可能有所不同。 |
| /q | 启动静默模式，隐藏所有信息消息（错误除外）。 |
| /nologo | 禁止显示启动横幅。 |
| /msvc | 将编译器设置为 Microsoft Visual C++。 |

<!-- ==== PAGE 25 ==== -->

| 参数 | 说明 |
| ---- | ---- |
| /s | 在所有子目录中搜索项目文件。 |
| /f | 即使项目具有不支持的类型或不支持的属性，也强制更新项目。 |
| /? 或 /h | 显示帮助。 |

示例

要将当前目录及其子目录中的所有 Intel® C++ 项目文件转换为使用 Microsoft Visual C++，请使用命令：

```
ICProjConvert<version>.exe *.icproj /s /VC
```

**注意：** 如果你卸载 Intel® oneAPI DPC++/C++ 编译器，ICProjConvert<version>.exe 仍保留在 Program Files (x86)\Common Files\Intel\shared files\ia32\Bin 文件夹中。你可以使用它将 Intel® C++ 项目转换回 Microsoft Visual C++。

### 使用 Eclipse（Use Eclipse）

面向 Linux 的 Intel® oneAPI DPC++/C++ 编译器提供了与 Eclipse 和 C/C++ 开发工具（C/C++ Development Tooling，CDT）的集成，让你可以在集成开发环境（IDE）中开发、构建和调试 Intel oneAPI DPC++/C++ 编译器项目。

Eclipse 是一个开源软件开发项目，致力于为高度集成工具的开发提供稳健、功能齐全、达到商业质量的行业平台。它是一个可扩展的开源集成开发环境（IDE）。CDT 是面向 Eclipse 平台的完整 C/C++ IDE，允许你在可视化、交互式的环境中开发、构建和运行项目。CDT 构建于 Eclipse 之上，并提供 C/C++ 开发环境透视图。

**注意：** Eclipse 和 CDT 不随 Intel® oneAPI DPC++/C++ 编译器附带。必须单独获取。

如果你使用 sudo sh ./<installer>.sh 安装 Intel® oneAPI 工具包，请使用 sudo ./eclipse 以 root 用户身份打开 Eclipse。

如果你使用 sh ./<installer>.sh 安装 Intel® oneAPI 工具包，请使用 ./eclipse 以当前用户身份打开 Eclipse。

如果以 root 用户安装后尝试以当前用户身份打开 Eclipse，集成将不可用。

#### 将编译器添加到 Eclipse（Add the Compiler to Eclipse）

仅当你手动安装用于 Eclipse 的 Intel® oneAPI DPC++/C++ 编译器插件时才需要此步骤。

要将 Intel oneAPI DPC++/C++ 编译器产品扩展添加到你的 Eclipse 配置：

1. 启动 Eclipse。
2. 选择 Help > Install New Software。
3. 在 Work with 字段旁边，单击 Add 按钮。将打开 Add Repository 对话框。
4. 单击 Archive 按钮，浏览到 <install_dir>/compiler/<version>/share/ide_support/eclipse/compiler 目录。选择以 com.intel.compiler 开头的 .zip 文件（用于 C/C++）或以 com.intel.dpcpp.compiler 开头的 .zip 文件（用于 SYCL），然后单击 OK。
<!-- ==== PAGE 26 ==== -->
5. 选择 Intel® Software Development Tools > Intel® C++ Compiler Integration for C/C++，或 Intel® oneAPI DPC++ Compiler Integration > Intel® oneAPI DPC++ Compiler Integration for SYCL，然后单击 OK。
6. 按照安装说明操作。
7. 当询问是否要重新启动 Eclipse 时，选择 Yes。

Eclipse 重新启动后，你可以创建和使用基于 Intel oneAPI DPC++/C++ 编译器的 CDT 项目。

#### 多版本编译器支持（Multiversion Compiler Support）

你可以选择不同版本的 Intel® oneAPI DPC++/C++ 编译器，用于在 Eclipse 集成开发环境（IDE）中编译项目。有关各平台当前支持的编译器版本列表，请参阅发行说明（Release Notes）。

如果系统上安装了多个版本的编译器，Eclipse 默认使用最新版本。要选择用于构建项目的编译器版本：

1. 右键单击项目并打开 Properties。
2. 在属性对话框中，选择 C/C++ Build > Settings。
3. 对于 DPC++ 项目，选择 Intel(R) oneAPI DPC++ Compiler 选项卡；对于 C++ 项目，选择 Intel® C++ Compiler 选项卡。
4. 选择所需编译器版本所在的行。
5. 单击 Use Selected。或者，单击 Use Latest 选择编译器的最新版本。
6. 单击 Apply。

相应的编译器环境会自动为你的项目配置。

使用 Settings 和 Tool Chain Editor 选择工具链内要使用的工具，或设置不同的项目属性（如编译器选项），以配合不同版本的编译器使用。

对于任何项目，你都可以在 Eclipse 内指定编译器环境；这将覆盖其他任何针对编译器的环境规范。

#### 使用速查表（Use Cheat Sheets）

Intel® oneAPI DPC++/C++ 编译器集成包含多个 Eclipse* 速查表（cheat sheet），可以指导你完成各种编译和调试任务。

要查看可用速查表列表并选择一个：

1. 选择 Help > Cheat Sheets。将打开 Cheat Sheet Selection 对话框，显示可用速查表列表。
2. 选择一个速查表。位于 Eclipse* 集成之外的速查表可以通过 Select a cheat sheet from a file（从文件选择速查表）或 Enter the URL of a cheat sheet（输入速查表 URL）输入。Intel 速查表位于 Intel(R) C++ Compiler 下。速查表的说明显示在下方面板中。
3. 要打开速查表，单击 OK。速查表视图将在 Eclipse 窗口中打开。

#### 创建简单的 Eclipse 项目（Create a Simple Eclipse Project）

以下各节介绍如何使用 Eclipse 创建简单项目。

##### 创建新的 Eclipse 项目（Create a New Eclipse Project）

要创建 Eclipse 项目：

1. 选择 File > New > Project...。将打开 New Project 向导。
2. 展开 C/C++ Project 选项卡，选择适当的项目类型。单击 Next 继续。
3. 在 Project name 中输入 hello_world。取消勾选 Use default location，为新项目指定目录。
<!-- ==== PAGE 27 ==== -->
4. 在 Project Type 列表中，展开 Executable 项目类型，为 C++ 选择 Hello World C++ Project，为 DPC++ 选择 Hello World DPC++ Project。
5. 在 Toolchains 列表中，为 C++ 项目选择 Intel C++ Compiler，为 DPC++ 项目选择 Intel(R) oneAPI DPC++ Compiler。单击 Next。

**注意：**
- 如果需要查看未在本地安装的编译器的工具链，请取消勾选 Show project types and toolchains only if they are supported on the platform（仅显示平台支持的项目类型和工具链）。只有安装了相应的编译器，你才能查看和配置这些工具链。
- 如果你安装了多个版本的编译器，它们会显示在项目属性的 C/C++ Build > Settings 下——DPC++ 项目在 Intel(R) oneAPI DPC++ Compiler 选项卡中，C++ 项目在 Intel C++ Compiler 选项卡中。

6. Basic Settings 页面允许指定模板信息，包括 Author（作者）和 Copyright（版权）声明，这些信息会以注释形式出现在生成的源文件顶部。输入所需字段后，单击 Next。
7. Select Configurations 页面允许指定部署平台和配置。默认情况下，会为所选工具链创建 Debug 和 Release 配置。可以选择无（Deselect all）、多个或全部（Select all）配置。要编辑项目属性，请单击 Advanced settings 按钮。单击 Finish 创建 hello_world 项目。项目创建后，也可以通过选择 Project > Properties 创建配置。
8. 如果当前视图不是 C/C++ 开发透视图（默认），将打开 Open Associated Perspective 对话框。在 C/C++ 透视图中，单击 Yes 继续。

hello_world 项目的条目将出现在 Project Explorer 视图中。

##### 添加 C 源文件（Add a C Source File）

要向 hello_world 项目添加源文件：

1. 在 Project Explorer 视图中选择 hello_world 项目。
2. 选择 File > New > Source File。将打开 New Source File 对话框。对话框会自动为要创建的源文件填充源文件夹。你可以通过输入新位置或选择 Browse 来更改。
3. 在 Source File 字段中输入 new_source_file.c。
4. 从下拉列表中选择一个 Template（模板），或 Configure a new template（配置新模板）。
5. 单击 Finish 将文件添加到 hello_world 项目。
6. 在 Editor 视图中，为 new_source_file.c 添加代码。
7. 代码完成后，保存文件。

##### 为项目或文件设置选项（Set Options for a Project or File）

你可以在项目和源文件级别指定编译器、链接器和归档器（archiver）选项。按以下步骤为项目或文件设置选项：

1. 在 Project Explorer 中右键单击项目或源文件。
2. 选择 Properties。将打开属性页对话框。
3. 选择 C/C++ Build > Settings。
4. 选择 Tool Settings 选项卡，对于 C++ 项目，单击 Intel C Compiler、Intel C++ Compiler 或 Intel C++ Linker 的选项类别；对于 DPC+++ 项目，选择 Intel® oneAPI DPC++ Compiler 或 Intel® oneAPI DPC++ Linker。
5. 设置要应用于项目或文件的选项。

**注意：**
- 某些属性使用复选框、下拉框或对话框来指定编译器选项。要查看选项属性的说明，请将鼠标悬停在选项上以显示工具提示。以命令行语法设置所需选项后，选择 Apply。
- 要指定 Properties 对话框中不可用的选项，请使用 C/C++ Build Settings > Settings > <Compiler> > Command Line。在 Additional Options 字段中使用命令行语法输入命令行选项，然后选择 Apply。
- 你可以使用 Configuration 下拉菜单为一个或多个配置指定选项设置。

6. 单击 Apply and Close。

构建时，编译器使用所选配置应用所选的选项。要为所选配置将所有属性恢复为默认设置，请单击任意属性页上的 Restore Defaults 按钮。

<!-- ==== PAGE 28 ==== -->

##### 从构建中排除源文件（Exclude Source Files from a Build）

要从构建中排除源文件：

1. 在 Project Explorer 中右键单击文件或文件夹。
2. 选择 Resource Configurations > Exclude from build。将打开 Exclude from build 对话框。
3. 选择一个或多个要从中排除该文件或文件夹的构建配置。
4. 单击 OK。

使用所选项目配置构建时，编译器将排除该文件或文件夹。

##### 构建项目（Build a Project）

要构建项目：

1. 在 Project Explorer 视图中选择 hello_world 项目。
2. 选择 Project > Build Project。

在 Console 视图中查看构建结果。

对于 C/C++ 项目：

```
**** Build of configuration Debug for project hello_world ****
make all 
Building file: ../src/hello_world.cpp
Invoking: Intel C++ Compiler
icpx -g -O0 -MMD -MP -MF"src/hello_world.d" -MT"src/hello_world.d" -c -o "src/hello_world.o" 
"../src/hello_world.cpp"
Finished building: ../src/hello_world.cpp
 
Building target: hello_world
Invoking: Intel C++ Linker
icpx -O0 -o "hello_world"  ./src/hello_world.o   
Finished building target: hello_world
 
Build Finished. 0 errors, 0 warnings.
```

对于 DPC++ 项目，使用：

```
**** Build of configuration Debug for project DPCPPhelloworld ****
make all 
Building file: ../main.cpp
Invoking: Intel(R) oneAPI DPC++ Compiler
icpx -fsycl -g -Wall -O0 -I/home/sys_idebuilder/eclipse-workspace/DPCPPhelloworld -MMD -MP -c -o 
```

<!-- ==== PAGE 29 ==== -->

```
"main.o" "../main.cpp"
Finished building: ../main.cpp
 
Building target: DPCPPhelloworld
Invoking: Linker
icpx -fsycl  -o "DPCPPhelloworld"  ./main.o   -lsycl -lOpenCL
Finished building target: DPCPPhelloworld
Build Finished. 0 errors, 0 warnings.
```

通过选择 Problems 选项卡，可以查看错误、警告和其他输出的详细说明。

##### 运行项目（Run a Project）

构建项目后，可以按以下步骤运行项目：

1. 在 Project Explorer 视图中选择 hello_world 项目。
2. 选择 Run As > Local C/C++ Application。

可执行文件运行时，输出显示在 Console 视图中。

##### 错误解析器（Error Parser）

错误解析器（Error Parser，默认选中）让你可以在 Eclipse 中跟踪编译时错误。要确认错误解析器处于启用状态：

1. 在 Project Explorer 视图中选择 hello_world 项目。
2. 选择 Project > Properties。
3. 在 Properties 对话框中，选择 C/C++ Build > Settings。
4. 单击 Error Parsers 选项卡。确保勾选 Intel C++ Error Parser，且未勾选 CDT Visual C Error Parser 或 Microsoft Visual C Error Parser。
5. 如果更改了任何设置，单击 OK 更新你的选择。

##### 使用错误解析器（Use the Error Parser）

错误解析器自动检测和管理编译器生成的诊断信息。

例如，如果编译 hello_world.c 程序时发生错误（如 #include <xstdio.h>），该错误会显示在 Problems 视图中错误标记的旁边。

你可以在 Problems 视图中双击每个错误，以高亮源行并在 Editor 视图中显示该错误。

更正错误，然后重新构建项目。

### Makefile

本节介绍 makefile 项目类型以及导出 makefile 的相关信息。

#### 项目类型与 Makefile（Project Types and Makefiles）

在 Eclipse* 中创建新项目时，可以选择 Executable、Shared Library、Static Library 或 Makefile 项目类型。

- 如果项目已包含 makefile，请选择 Makefile Project。
- 使用 Executable、Shared Library 或 Static Library Project，通过 Intel® oneAPI DPC++/C++ 编译器特有的属性页中分配的选项来创建 makefile。
