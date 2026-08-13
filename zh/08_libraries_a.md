<!-- ==== PAGE 406 ==== -->

| 值 | 说明 |
| ---- | ---- |
| avx2<br>avx512f | 此关键字指定被调用的函数或变量在目标（target）上也可用。只有标记了此属性的函数或变量才可在目标上使用，并且只有这些函数可以在目标上被调用。 |

Intrinsics（内建函数）
关于 Intel intrinsics 的详细介绍和信息，请参阅 Intel® C++ Compiler Classic 开发指南与参考（Developer Guide and Reference）。Intel® Intrinsics Guide 提供了详细的信息以及用于查看可用 Intel intrinsics 的查找工具。

以下是部分通用信息：

- Intrinsics 是以汇编代码编写的函数，允许您使用 C++ 函数调用和变量来代替汇编指令。
- Intrinsics 只能在主机（host）上使用。
- Intrinsics 以内联（inline）方式展开，消除了函数调用开销。与使用内联汇编提供相同的好处，intrinsics 提高了代码可读性、有助于指令调度，并有助于减少调试。
- Intrinsics 提供了对无法使用 C 和 C++ 语言的标准结构生成的指令的访问。

注意：
要将基于 intrinsic 的代码与 Intel® oneAPI DPC++/C++ Compiler 一起使用，请执行以下操作：

- 包含带有 intrinsic 声明的 immintrin.h 头文件。
- 使用 `__attribute__((target(<required target>)))` 来标记打算在特定目标架构上执行的函数。

这带来了这样的优势：编译单元中不使用 intrinsics 的部分可以使用默认架构进行编译，同时允许确实使用 intrinsics 的函数针对特定架构进行编译。

有关 target 属性的更多信息，请参阅 target。

Intel 处理器上 Intrinsics 的可用性
并非所有 Intel® 处理器都支持所有 intrinsics。有关哪些 intrinsics 在 Intel® 处理器上受支持的信息，请访问 Product Specification（产品规格）的 Processors（处理器）页面。Processor Spec Finder（处理器规格查找器）工具直接链接到所有处理器文档，数据表列出了每个处理器支持的功能（包括 intrinsics）。

## 库（Libraries）

Intel® oneAPI DPC++/C++ Compiler 允许您使用 Microsoft Visual C++ 随附的所有标准运行时库。本节中介绍的选项可帮助您确定应用程序使用了哪些库。

<!-- ==== PAGE 407 ==== -->

### 创建库（Create Libraries）

库（library）是目标文件（object file）的索引集合，在链接程序时按需包含。将目标文件组合成库可以轻松分发代码而无需公开源代码，并减少了编译项目所需的命令行条目数量。

要创建库，请使用 lib.exe 工具或 xilib.exe 工具。

### 静态库（Static Libraries）

使用静态库生成的可执行文件与使用单个源文件或目标文件生成的可执行文件没有区别。运行时不需要静态库，因此在分发可执行文件时无需包含它们。在编译时，链接静态库可能比链接单个源文件更高效。

以下步骤说明如何构建静态库。

Linux

1. 使用 c 选项从源文件生成目标文件：

```bash
icpx -c my_source1.cpp my_source2.cpp my_source3.cpp
```

2. 从目标文件创建库文件。使用 GNU* 工具 ar：

```bash
ar rc my_lib.a my_source1.o my_source2.o my_source3.o
```

如果在编译步骤中使用了 flto 选项，则必须使用 LLVM 工具 llvm-ar 从目标文件创建库文件：

```bash
llvm-ar rc my_lib.a my_source1.o my_source2.o my_source3.o
```

3. 使用新库编译并链接您的项目：

```bash
icpx main.cpp my_lib.a
```

如果您的库文件和源文件位于不同的目录中，请使用 Ldir 选项指明库的位置：

```bash
icpx -L/cpp/libs main.cpp my_lib.a
```

Windows

1. 使用 c 选项从源文件生成目标文件：

```bash
icx -c my_source1.cpp my_source2.cpp my_source3.cpp
```

2. 使用 lib 命令从目标文件创建库文件：

```bash
lib -out:my_lib.lib my_source1.obj my_source2.obj my_source3.obj
```

如果在编译步骤中使用了 flto 选项，则必须使用 LLVM 工具 llvm-lib 从目标文件创建库文件：

```bash
llvm-lib -out:my_lib.lib my_source1.obj my_source2.obj my_source3.obj
```

3. 使用新库编译并链接您的项目：

```bash
icx main.cpp my_lib.lib
```

如果您的库文件和源文件位于不同的目录中，请使用 Ldir 选项指明库的位置：

```bash
icx -L/cpp/libs main.cpp my_lib.lib
```

<!-- ==== PAGE 408 ==== -->

### 共享库（Shared Libraries）

共享库，也称为动态库或动态共享对象（Dynamic Shared Objects，DSO），其链接方式与静态库不同。在编译时，链接器（linker）确保所有必要的符号要么链接到可执行文件中，要么可以在运行时从共享库中链接。由共享库编译出的可执行文件很小，但必须随可执行文件一起包含共享库才能正常工作。当多个程序使用同一个共享库时，内存中只需要一份库的副本。

Linux

以下步骤说明如何在 Linux 上构建共享库。

1. 使用 fPIC 和 c 选项从源文件生成目标文件：

```bash
icpx -fPIC -c my_source1.cpp my_source2.cpp my_source3.cpp
```

2. 使用 shared 选项从目标文件创建库文件：

```bash
icpx -shared -o my_lib.so my_source1.o my_source2.o my_source3.o
```

3. 使用新库编译并链接您的项目：

```bash
icpx main.cpp my_lib.so
```

Windows

使用以下选项在 Windows 上创建库：

| 选项 | 说明 |
| ---- | ---- |
| /LD, /LDd | 生成一个 DLL。d 表示调试版本。 |
| /MD, /MDd | 使用动态、多线程 C 运行时库进行编译和链接。d 表示调试版本。 |
| /MT, /MTd | 使用静态、多线程 C 运行时库进行编译和链接。d 表示调试版本。 |
| /Zl | 禁用将默认库嵌入目标文件。 |

另请参阅
使用 Intel 共享库（Use Intel Shared Libraries）

另请参阅
/LD 编译器选项
/MD 编译器选项
/MT 编译器选项
/ZI 编译器选项

### 使用 Intel 共享库（Use Intel Shared Libraries）

此内容不适用于 SYCL。

默认情况下，Intel C++ 库（libirc、libsvml、libimf、libirng）以静态方式链接。使用 -shared 构建动态共享对象（DSO）时，Intel 库将以动态方式链接。

#### 共享库选项（Options for Shared Libraries）

| 选项 | 说明 |
| ---- | ---- |
| -fpic | 构建共享库时使用 fpic 选项。共享库中每个目标文件的编译都需要它。 |

<!-- ==== PAGE 409 ==== -->

| 选项 | 说明 |
| ---- | ---- |
| -shared-intel | 使用 shared-intel 选项动态链接 Intel 库。这样做的优点是减小应用程序二进制的体积，但同时也要求库存在于应用程序的目标系统上。 |
| -shared | 使用 shared 选项动态链接 Intel 提供的库。shared 选项指示编译器构建 DSO 而不是可执行文件。更多详细信息，请参阅 ld 手册页文档。 |
| -static-intel | 使用 -static-intel 静态链接 Intel 库。 |

#### Windows 动态链接库（DLL）选项（Options for Dynamic Link Library (DLL) for Windows）

| 选项 | 说明 |
| ---- | ---- |
| /LD, /LDd | 创建动态链接库。生成一个 DLL。d 表示调试版本。 |

另请参阅
fpic 编译器选项
/LD 编译器选项
shared 编译器选项
shared-intel 编译器选项
static 编译器选项

### 管理库（Manage Libraries）

#### 在 Linux 上管理库（Manage Libraries on Linux）

编译期间，编译器会读取 LIBRARY_PATH 环境变量以获取构建可执行文件时所需链接的静态库。运行时，可执行文件将链接 LD_LIBRARY_PATH 环境变量中引用的动态库。将您的静态库位置添加到 LIBRARY_PATH 环境变量中，以便在编译期间可供链接。

例如，要使用 icpx 驱动程序编译 file.cpp 并将其与位于 /libs 目录中的库 lib.a 链接：

1. 使用 export 命令从命令行将目录 /libs 添加到 LIBRARY_PATH：

```bash
export LIBRARY_PATH=/libs:$LIBRARY_PATH
```

或者，通过将 export 命令添加到您的启动文件中来将目录添加到 LIBRARY_PATH。

2. 编译 file.cpp 并将其与 lib.a 链接：

```bash
icpx file.cpp lib.a
```

要在不修改 LIBRARY_PATH 环境变量的情况下在编译期间链接库，请使用 -L 选项。例如：

```bash
icpx file.cpp -L /libs lib.a
```

编译期间，编译器按以下顺序将目标文件传递给链接器：

1. 命令行中指定的文件中的目标文件，按指定顺序（从左到右）
2. 默认配置文件中指定的对象或库
3. 默认的 Intel 和系统库

<!-- ==== PAGE 410 ==== -->

例如，命令

```bash
icpx lib1.a file.cpp lib2.a
```

的链接顺序如下：

1. lib1.a
2. file.o
3. lib2.a
4. 默认配置文件中指定的对象或库
5. 默认的 Intel 和系统库

#### 使用 SYCL 编译并与其他编译器链接（Compile with SYCL and Link Other Compilers）

当您使用编译器并获取其完整环境时，如果正确设置了编译器库的路径，则可以与其他编译器正确链接。这允许程序使用 SYCL 编译，然后与其他编译器（例如 gcc）链接。如果您在未获取编译器环境的情况下尝试这样做，链接将因 libsycl.so 和其他内部库中的未定义引用而失败。

要解决此问题，请将以下路径添加到 LD_LIBRARY_PATH：

```text
<install_dir>/compiler/latest/linux/compiler/lib/intel64
<install_dir>/compiler/latest/linux/lib
<install_dir>/compiler/latest/linux/lib/x64
<install_dir>/tbb/latest/lib/intel64/gcc4.8
```

#### 在 Windows 上管理库（Manage Libraries on Windows）

LIB 环境变量包含以分号分隔的目录列表，Microsoft 链接器将在这些目录中搜索库（.lib）文件。编译器不会向链接器指定库名称，而是在目标文件中包含指令，以指定要与每个对象链接的库。

有关将库名称添加到响应文件和配置文件的更多信息，请参阅使用响应文件（Use Response Files）和使用配置文件（Use Configuration Files）。

要在命令行上指定库名称，必须先将库的路径添加到 LIB 环境变量。然后可以在命令行上指定库名称。例如，要使用 Intel® C++ Compiler 编译 file.cpp 并将其与库 mylib.lib 链接，请输入命令：

```bash
icx file.cpp mylib.lib
```

#### 其他注意事项（Other Considerations）

Intel 编译器数学库（Intel Compiler Math Libraries）包含针对各种 Intel 平台优化性能的实现。默认情况下，会在运行时为底层硬件选择最佳实现。多线程代码的库分派（library dispatch）可能导致看似数据竞争（data race）的情况，某些软件分析工具可能会检测到。然而，只要线程运行在具有相同 CPUID 的内核上，这些数据竞争就是无害的，不必担心。

### 部署应用程序时再分发库（Redistribute Libraries When Deploying Applications）

当您将应用程序部署到未安装编译器的系统时，需要再分发应用程序依赖的某些 Intel® 库。您可以通过以下方式之一解决此问题：

- 静态链接您的应用程序：

<!-- ==== PAGE 411 ==== -->

使用静态链接库构建的应用程序无需随应用程序可执行文件一起分发运行时库。通过将应用程序与静态库链接，您不再依赖动态共享库。

- 动态链接您的应用程序：

如果使用动态链接（或共享）编译器库构建应用程序，则应解决以下要求：

- 确定应用程序需要哪些共享库或动态库。
- 使用可再分发的共享库或动态库构建应用程序。
- 注意可再分发文件的安装目录以及操作系统如何找到它们。

可再分发的库安装包可在以下位置获取：

- 最新的 Intel® oneAPI 版本
- 以前的 Intel® oneAPI 和 Intel® Parallel Studio XE 版本

### 共享库部署（Shared Library Deployment）

如果您的应用程序依赖随 Intel® oneAPI 工具分发的共享库，则必须确保用户系统上存在这些共享库。您有两种选项来部署应用程序所依赖的 Intel® oneAPI Toolkit 中的共享库：

| 模型 | 说明 |
| ---- | ---- |
| 私有模型（Private Model） | 将 Intel® oneAPI Toolkit 中的共享库复制到您的应用程序环境中，然后随应用程序一起打包和部署。查看与您安装的 Intel® oneAPI Toolkits 和/或组件关联的许可证和第三方文件，以确定哪些文件可以再分发。<br>- 此模型的优点是您可以控制库和版本的选择，因此只打包和部署经过测试的库。<br>- 缺点是如果多个已安装的应用程序都使用私有模型，最终用户可能会在其系统上看到安装了多个库。当需要更新时，您还负责更新这些库。<br>有关详细信息，请参阅解决私有模型的共享库依赖（Resolve Shared Library Dependencies for Private Model）。 |
| 公共模型（Public Model） | 您指导用户下载并安装 Intel 提供的运行时库包。用户在安装应用程序时将这些包安装到其系统上。运行时包安装到固定的、可访问的位置，因此所有使用 Intel oneAPI 工具构建的应用程序都可以找到它们所依赖的库。<br>- 优点是每个库的一份副本被所有应用程序共享。您可以依靠运行时包的更新来解决库的问题，而无需与应用程序的更新时间绑定。<br>- 缺点是运行时包的占用空间大于私有模型中使用的选定库子集。另一个缺点是您测试的运行时库版本可能与最终用户的版本不同。<br>有关详细信息，请参阅解决公共模型的共享库依赖（Resolve Shared Library Dependencies for Public Model）。 |

选择最适合您的环境、需求和用户需求的模型。

<!-- ==== PAGE 412 ==== -->

注意： Intel 确保较新的编译器支持库可适用于较旧版本的生成编译器对象（object），但较新版本的对象需要较新版本的编译器支持库。如果引入了不兼容性，导致较新的编译器支持库无法与较旧的编译器一起使用，您将收到足够的警告，并且库将被进行版本控制，以便已部署的应用程序继续正常工作。

### 解决私有模型的共享库依赖（Resolve Shared Library Dependencies for Private Model）

使用以下一般步骤来解决应用程序对共享库的引用，为使用私有模型进行部署做准备。

1. 确定运行时依赖项。

对每个程序和组件使用以下命令之一，列出应用程序依赖的共享库：

Linux

```bash
ldd programOrComponentName
```

Windows

```bash
dumpbin /DEPENDENTS programOrComponentName
```

注意： 这些命令足以列出大多数程序的依赖项。

对于使用 SYCL 或 OpenMP 卸载（offload）的应用程序，另请参阅设备卸载的共享库依赖（Shared Library Dependencies for Device Offload）中的卸载依赖列表，以完善您的应用程序依赖列表。

2. 找到要再分发的共享库。编译器运行时包将共享库安装到以下位置。

面向 CPU 原生目标的应用程序的运行时库：

Linux

组件目录布局：

```text
<oneAPI-install-dir>/compiler/<version>/
```

统一目录布局：

```text
<oneAPI-install-dir>/<toolkit_version>/<install>/<version>/lib/
```

Windows

组件目录布局：

```text
C:\Program Files (x86)\Common Files\intel\Shared Libraries
```

统一目录布局：

```text
<oneAPI-install-dir>\bin\share\doc\compiler\
```

使用 SYCL 或 OpenMP 卸载的应用程序的运行时库：

Linux

组件目录布局：

```text
<oneAPI-install-dir>/compiler/<version>/lib/
```

统一目录布局：

```text
<oneAPI-install-dir>/<toolkit_version>/lib/
```

<!-- ==== PAGE 413 ==== -->

Windows

组件目录布局：

```text
<oneAPI-install-dir>\compiler\<version>\lib\
```

统一目录布局：

```text
<oneAPI-install-dir>\<toolkit_version>\lib\
```

3. 决定在哪里打包您的依赖项。此决定的主要要求是考虑在应用程序运行期间解析依赖项的能力。这取决于操作系统以及应用程序中嵌入或通过环境变量解析的任何已定义搜索路径。

### 解决公共模型的共享库依赖（Resolve Shared Library Dependencies for Public Model）

以下信息有助于在使用公共部署模型时，帮助您的用户安装 Intel 提供的运行时包。

- 运行时包可从 oneAPI Standalone Components（独立组件）页面获取
- 运行时包安装到固定位置：

Linux

```text
/opt/intel/oneapi/lib 或 /opt/intel/oneapi/<toolkit_version>/lib
```

Windows

```text
C:\Program Files (x 86)\Common Files\intel\Shared Libraries
```

- 设置应用程序环境变量。

Linux

根据已安装包确定的位置，可以通过设置 LD_LIBRARY_PATH 环境变量或通过 RPATH 相关构造嵌入搜索位置来解析依赖项。

Windows

给定 dll 的解析通常通过设置适当的 PATH 或将 dll 放在可执行文件位置来完成。系统注册也是一种选项。

### 设备卸载的共享库依赖（Shared Library Dependencies for Device Offload）

如果您的应用程序使用卸载（offload），您需要：

1. 再分发您的应用程序所依赖的共享库（由「解决私有模型的共享库依赖」一节中第一步的结果列出）。
2. 为您编程的每个目标再分发共享库。

### Intel oneAPI 产品次要版本中的兼容性（Compatibility in the Minor Releases of the Intel oneAPI Products）

对于 Intel oneAPI 产品，产品的每个次要版本都与同一发行版（例如 2021）的其他次要版本兼容。当 API 或 ABI 发生破坏性更改时，主版本号会增加。例如，如果您使用 2021.1 版本的 Intel oneAPI 产品测试了应用程序，它将适用于所有 2021.x 版本。不保证它适用于 2022.x 或 19.x 版本。

### 解决对共享库的引用（Resolve References to Shared Libraries）

如果您依赖随 Intel® oneAPI toolkits 分发的共享库，则必须确保用户系统上存在这些共享库。

<!-- ==== PAGE 414 ==== -->

如果您正在构建将部署到用户社区的应用程序，并且依赖随 Intel® oneAPI 工具分发的共享库（Linux 上的 .so 共享对象，Windows 上的 .dll 动态库），则必须确保用户系统上存在这些共享库。要确定您依赖哪些共享库，请对每个程序和组件使用以下命令之一：

Linux

```bash
ldd
```

Windows

```bash
dumpbin /DEPENDENTS programOrComponentName
```

完成此操作后，您必须选择用户将如何获得这些库。

### 共享库部署（Shared Library Deployment）

构建、运行和调试应用程序后，必须将其部署给用户。该部署包括任何共享库，包括作为 Intel® oneAPI toolkits 组件的库。

#### 部署模型（Deployment Models）

您有两种选项来部署应用程序所依赖的 Intel oneAPI toolkit 中的共享库：

| 模型 | 说明 |
| ---- | ---- |
| 私有模型（Private Model） | 将 Intel oneAPI toolkit 中的共享库复制到您的应用程序环境中，然后随应用程序一起打包和部署。查看与您安装的 Intel oneAPI toolkits 和/或组件关联的许可证和第三方文件，以确定可以再分发的文件。<br>此模型的优点是您可以控制库和版本的选择，因此只打包和部署经过测试的库。缺点是如果多个已安装的应用程序都使用私有模型，最终用户可能会在其系统上看到安装了多个库。当需要更新时，您还负责更新这些库。 |
| 公共模型（Public Model） | 您指导用户使用 Intel 提供的运行时包。用户在安装应用程序时将包安装到其系统上。运行时包安装到固定位置，因此所有使用 Intel oneAPI 工具构建的应用程序都可以使用。<br>优点是每个库的一份副本由所有应用程序共享，从而带来更好的性能。您可以依靠运行时包的更新来解决库的问题，而无需与应用程序的更新时间绑定。缺点是运行时包的占用空间大于私有模型的包。另一个缺点是您测试的运行时库版本可能与最终用户的版本不同。 |

选择最适合您的环境、需求和用户需求的模型。

注意：
Intel 确保较新的编译器支持库可适用于较旧版本的生成编译器对象，但较新版本的对象需要较新版本的编译器支持库。如果引入了不兼容性，导致较新的编译器支持库无法与较旧的编译器一起使用，您将收到足够的警告，并且库将被进行版本控制，以便已部署的应用程序继续正常工作。

<!-- ==== PAGE 415 ==== -->

#### 附加步骤（Additional Steps）

在任一模型下，您都必须手动配置某些通常由 oneapi-vars、setvars 或 vars 脚本或模块文件处理的环境变量。

例如，对于 Intel® MPI Library，您必须在安装期间设置以下环境变量：

Linux

```text
I_MPI_ROOT=installPath
FI_PROVIDER_PATH=installPath/intel64/libfabric:/usr/lib64/libfabric
```

Windows

```text
I_MPI_ROOT=installPath
```

### Intel oneAPI 产品次要版本中的兼容性（Compatibility in the Minor Releases of the Intel oneAPI Products）

对于 Intel oneAPI 产品，产品的每个次要版本都与同一发行版（例如 2021）的其他次要版本兼容。当 API 或 ABI 发生破坏性更改时，主版本号会增加。例如，如果您使用 2021.1 版本的 Intel oneAPI 产品测试了应用程序，它将适用于所有 2021.x 版本。不保证它适用于 2022.x 或 19.x 版本。

### 可再分发库注意事项（Redistributable Library Considerations）

Intel Compiler 默认链接某些 Intel 和非 Intel 库；其他库通过不同的选项链接。请参阅下表了解选项及其链接的库。如果您的应用程序链接到可再分发的库，则需要确保这些库随应用程序一起打包。

C/C++/DPC++

| 选项 | Intel 库（Linux） | Intel 库（Windows） | 非 Intel 库（Linux） | 非 Intel 库（Windows） |
| ---- | ---- | ---- | ---- | ---- |
| default（static-intel） / default (MT) | libsvml.a、libirng.a、libimf.a、libirc.a | libirc_s.a、libircmt.lib、svml_dispmt.lib、libdecimal.lib、libmmt.lib | libstdc++.so（icpx）、libm.so、libgcc_s.so、libgcc.so、libdl.so、libc.so | libcmt.lib、oldnames.lib |

<!-- ==== PAGE 416 ==== -->

| 选项 | Intel 库（Linux） | Intel 库（Windows） | 非 Intel 库（Linux） | 非 Intel 库（Windows） |
| ---- | ---- | ---- | ---- | ---- |
| shared/shared-intel / MD | libsvml.so、libirng.so、libmf.so、libintlc.so、libirc_s.so | libircmt.lib、svml_dispmd.lib、libdecimal.lib、libmmd.lib | libstdc++.so、libm.so、libgcc.so、libgcc_s.so、libdl.so、libc.so | msvcrt.lib、oldnames.lib |
| — / MTd | — | libircmt.lib、svml_dispmt.lib、libdecimal.lib、libmmt.lib | — | libcmtd.lib、oldnames.lib |
| — / MDd | — | libircmt.lib、svml_dispmd.lib、libdecimal.lib、libmmdd.lib | — | msvcrtd.lib、oldnames.lib |
| fiopenmp / Qiopenmp | libiomp5.so | libiomp5md.lib | libpthread.so | — |
| fiopenmp -fopenmp-targets=spir64 / Qiopenmp -Qopenmp-targets=spir64 | libiomp5.so、libomptarget.so | libiomp5md.lib、omptarget.lib | libpthread.so | — |
| qopenmp-stubs / Qopenmp-stubs | libiompstubs5.so | libiompstubs5md.lib | — | — |
| fprofile-instr-generate/fprofile-generate | libclang_rt.profile.a | clang_rt.profile-x86_64.lib | — | — |
| fmemory-profile | libclang_rt.memprof.a、libclang_rt.memprof_cxx.a（icpx） | — | — | — |
| fortlib | libifcoremt.a | — | libpthread.so | — |
| fortlib shared/shared-intel | libifcoremt.so | — | libpthread.so | — |
| fsycl | libsycl.so、libsycl-devicelib-host.so | sycl.lib、sycl-devicelib-host.lib | — | — |
| qdaal / Qdaal | libonedal_core.a、libonedal_thread.a、libtbb.a | tbb.lib、onedal_core.lib、onedal_thread.lib | — | — |
| qmkl=parallel / Qmkl:parallel | libmkl_intel_lp64.a、libmkl_intel_thread.a | mkl_intel_lp64.lib、mkl_intel_thread.lib | libpthread.so | — |

<!-- ==== PAGE 417 ==== -->

| 选项 | Intel 库（Linux） | Intel 库（Windows） | 非 Intel 库（Linux） | 非 Intel 库（Windows） |
| ---- | ---- | ---- | ---- | ---- |
| （qmkl=parallel / Qmkl:parallel 续） | libmkl_core.a、libiomp5.a | mkl_core.lib、libiomp5md.lib | — | — |
| qmkl=sequential / Qmkl:sequential | libmkl_intel_lp64.a、libmkl_intel_sequential.a、libmkl_core.a、libiomp5.a | mkl_intel_lp64.lib、mkl_intel_sequential.lib、mkl_core.lib、libiomp5md.lib | libpthread.so | — |
| qtbb / Qtbb | libtbb | tbb.lib | — | — |
| qipp / Qipp | libippcv.a、libppch.a、libippcc.a、libippdc.a、libippe.a、libippi.a、libipps.a、libippvm.a、libippcore.a | ippcv.lib、ippch.lib、ippcc.lib、ippdc.lib、ipe.lib、ippi.lib、ipps.lib、ippvm.lib、ippcore.lib | — | — |
| qipp=crypto\|nonpic_crypto / Qipp:crypto | libippcp.a | ippcp.lib | — | — |
| qactypes / Qactypes | libdspba_mpir.a、libdspba_mpfr.a、ibac_types_fixed_point_math_x86.a、libac_types_vpfp_library.a | dspba_mpir.lib、dspba_mpfr.lib、ac_types_fixed_point_math_x86.lib、ac_types_vpfp_library.lib | — | — |

### Intel 的内存分配器库（Intel's Memory Allocator Library）

Intel 的 libqkmalloc 库用于快速内存分配，提供为性能优化的内存分配的 C 级接口。

您只能在 Linux 和 Windows 平台上的 Intel® 64 架构上以共享库方式链接 libqkmalloc 库。该库提供标准分配例程 malloc、calloc、realloc 和 free 的优化实现，并且符合 C99 标准。

<!-- ==== PAGE 418 ==== -->

注意： 此库仅限于在 Intel® 处理器上工作，如果在非 Intel® 处理器上使用，将在运行时重定向到标准 C 例程。

#### 使用 Intel 的自定义内存分配器库（Use Intel's Custom Memory Allocator Library）

您可以通过直接链接 libqkmalloc 库或使用 LD_PRELOAD 环境变量（仅限 Linux）来使用它。

为确保应用程序在 Linux 上使用 libqkmalloc 覆盖标准库分配例程，请在应用程序执行之前在命令行中设置环境变量 LD_PRELOAD。此环境变量允许您设置一个在任何其他库（包括 C 运行时库）之前加载的库路径。应用程序使用指定库中的符号，而不是标准库中的符号。

#### 限制（Restrictions）

此库不支持多线程代码（例如 OpenMP*），并且不是线程安全的。不应从多个线程同时使用。此库应配合大吞吐量工作负载使用以获得最佳效果。

产品和性能信息（Product and Performance Information）
性能因使用情况、配置和其他因素而异。了解更多信息请访问 www.Intel.com/PerformanceIndex。
通知修订版 #20201201

## SIMD 数据布局模板（SIMD Data Layout Templates）

SIMD 数据布局模板（SIMD Data Layout Templates，SDLT）是一个 C++11 模板库，提供表示普通旧数据（Plain Old Data）对象（数据成员没有任何指针/引用且没有虚函数的结构体）数组的容器，使用能够生成高效 SIMD（单指令多数据，single instruction multiple data）向量代码的布局。SDLT 使用标准 ISO C++11 代码。它不需要特殊的语言或编译器即可运行。尽管如此，它利用了可能并非所有编译器都可用的性能特性（例如 OpenMP* SIMD 扩展和 pragma ivdep）。它旨在促进可扩展的 SIMD 向量编程。要使用该库，请使用显式向量编程模型和 SDLT 容器指定 SIMD 循环和数据布局，并让编译器高效地生成高效的 SIMD 代码。

许多库接口采用泛型编程（generic programming），其中接口由对类型的要求而非特定类型来定义。C++ 标准模板库（STL）就是泛型编程的一个例子。泛型编程使 SDLT 既灵活又高效。泛型接口使您能够根据特定需求定制组件。

最终结果是，SDLT 使您能够以比重构代码并采用全新数据结构实现有效向量化更便捷的方式指定首选的 SIMD 数据布局，同时还能提高性能。

### 动机（Motivation）

C++ 程序通常以高级对象来表示算法。许多算法都有一组需要处理的数据。数据集通常表示为普通旧数据对象的数组。开发人员通常使用 C++ 标准模板库中的容器（如 std::vector）来表示该数组。例如：

```cpp
struct Point3s 
{
    float x;
    float y;
```

<!-- ==== PAGE 419 ==== -->

```cpp
    float z;
       // helper methods
};
std::vector<Point3s> inputDataSet(count);
std::vector<Point3s> outputDataSet(count);
for(int i=0; i < count; ++i) {
  Point3s inputElement = inputDataSet[i];
  Point3s result = // transformation of inputElement that is independent of other iterations
                   // can keep algorithm high level using object helper methods
  outputDataSet[i] = result;
}
```

在可能的情况下，编译器可能会尝试向量化上面的循环。然而，将结构数组（Array of Structures）数据集加载到向量寄存器中的开销可能会抵消向量化的任何性能提升。

表现出上述场景的程序可能是使用具有 SIMD 友好内部内存布局的 SDLT 容器的不错候选者。SDLT 容器提供访问器（accessor）对象，用于在底层内存布局和对象的原始表示之间导入和导出基元（primitive）。例如：

```cpp
SDLT_PRIMITIVE(Point3s, x, y, z)
sdlt::soa1d_container<Point3s> inputDataSet(count);
sdlt::soa1d_container<Point3s> outputDataSet(count);
auto inputData = inputDataSet.const_access();
auto outputData = outputDataSet.access();
#pragma forceinline recursive
#pragma omp simd
for(int i=0; i < count; ++i) {
  Point3s inputElement = inputData[i];
  Point3s result = // transformation of inputElement that is independent of other iterations
                   // can keep algorithm high level using object helper methods
  outputData[i] = result;
}
```

当循环内的局部变量使用该循环的索引初始化或存储时，编译器的向量化器（vectorizer）现在可以访问底层的 SIMD 友好数据格式，并在可能时执行单位步长（unit stride）加载。如果编译器可以证明循环外的任何内容都无法访问其局部对象，则它可以将循环对象的私有表示优化为结构数组（Structure of Arrays，SOA）。在我们的示例中，容器的底层内存布局也是 SOA，并且可以生成单位步长加载。容器还分配对齐的内存，其访问器对象为编译器提供正确的对齐信息，以便相应地优化代码生成。

### 版本信息（Version Information）

本文档适用于 SDLT 版本 2，该版本通过引入对 n 维容器的支持扩展了版本 1。

### 向后兼容性（Backwards Compatibility）

版本 2 的公共接口与版本 1 的接口完全向后兼容。

向后兼容性包括：

- 现有源代码兼容性。任何使用 SDLT v1 公共 API（非内部接口）的源代码都可以无需更改地针对 SDLT v2 头文件重新编译。
- 二进制兼容性：

<!-- ==== PAGE 420 ==== -->

- 由于 SDLT v2 API 存在于新的命名空间 sdlt::v2 中，所有 ABI 链接都不应与仅存在于 sdlt 命名空间中的任何现有 SDLT v1 ABI 冲突。
- 内部使用 SDLT v1 的二进制动态链接库可以链接到使用 SDLT v2 的程序中，反之亦然。

向后兼容性的限制包括：

- 将 SDLT 容器或访问器作为库公共 API（ABI）的一部分传递。当 SDLT 用作 ABI 的一部分时，该库和调用代码必须使用相同版本的 SDLT。版本必须匹配；不能混用。

此兼容性不包括内部实现。SDLT v1 的内部实现已更新并与 v2 中引入的部分统一，因此依赖内部接口的代码不保证向后兼容。

### 已弃用（Deprecated）

以下接口已弃用；请使用表中提供的替代品。

| 已弃用的接口 | 弃用版本 | 替代为 |
| ---- | ---- | ---- |
| sdlt::fixed_offset<> | v2 | sdlt::fixed<> |
| sdlt::aligned_offset<> | v2 | sdlt::aligned<> |

产品和性能信息（Product and Performance Information）
性能因使用情况、配置和其他因素而异。了解更多信息请访问 www.Intel.com/PerformanceIndex。
通知修订版 #20201201

### 函数调用和容器（Function Calls and Containers）

#### 函数调用（Function Calls）

函数调用是常用的编程结构。使用 SDLT 容器时，请遵循以下简单准则：

- 如果 SDLT Primitive（基元）按值、按指针或按引用传递给函数，请确保它们被内联（inline）
- 任何未内联的函数都应为 SIMD 启用（例如，用 #pragma omp declare simd 标记它们）。

如果循环变量传递给未内联的函数，当前的 C++ 应用二进制接口（Application Binary Interface，ABI）要求内存布局与对象的原始布局匹配，这可能会导致额外的数据转换或阻碍向量化。因此，SDLT 方法在调用的所有方法或函数都被内联或使用 #pragma omp declare simd 时效果最佳。显式或隐式地将函数标记为「inline」只是一个提示。编译器有一些限制和启发式方法可能导致函数不被内联。为避免此问题，我们建议使用 #pragma forceinline recursive，它指示编译器忽略其限制和启发式方法：导致以下代码块中所有可以内联的函数与任何被调用的函数、以及它们调用的函数等一起实际内联。另请注意，这可能导致循环体和/或函数体变得过大而无法优化。在这种情况下，请仔细检查并重组函数调用边界，并考虑应用未内联的、启用 SIMD 的函数调用。

#### 一维容器概述（1-Dimensional Containers Overview）

如果 std::vector<typename> 可以在内部以 SIMD 友好的格式存储数据，同时向程序员公开 AOS 视图，会怎样？

<!-- ==== PAGE 421 ==== -->

SDLT 中的一维容器旨在实现这一目标。它们可以将对象数组的内存中数据布局抽象为：

1. AOS（结构数组，Array of Structures）
2. SOA（数组结构，Structure of Arrays），对 SIMD 友好

#### 仅导入/导出（Import/Export Only）

由于内存布局被抽象化，并且可能与原始结构的布局不匹配，因此容器无法提供对底层数据的内存引用。只能将对象导入或导出到容器中的特定元素。在使用中，算法可能需要一些小的代码更改以遵循导入/导出范例，但算法本身应该以相同的方式读取/流动。

SDLT 中的一维容器是动态可调整大小的，其接口类似于 std::vector<T>。为避免将容器复制到 C++11 lambda 函数中的意外误用，我们选择删除容器的复制构造函数，而是提供显式的「clone」方法。

容器为 SIMD 循环提供 SDLT 概念的访问器（accessor）和 const_accessor，std::vector 兼容接口旨在便于集成，而非高性能。

与 std::vector 一样，容器拥有数组数据，其作用域控制该数据的生命周期。

#### n 维容器概述（n-Dimensional Containers Overview）

多维容器概括了一维容器的思想；它们以抽象的方式将多维访问语义与存储逻辑分离。多维 SDLT 容器是处理任意数量维度的通用容器，同时按需在内部表示数据。与一维容器不同，多维容器不可调整大小，也没有像 std::vector 那样的接口。一维容器类似于具有解耦存储的 std::vectors，而多维容器更类似于数组（静态大小或可变长度）。

下面是一个 n 维容器的示例，由三个关注点参数化：数据项（primitive 基元）类型、内存中的存储布局以及容器的观察形状。

```cpp
n_container<PrimitiveT, LayoutT, ExtentsT>
```

| 模板参数 | 说明 |
| ---- | ---- |
| typename PrimitiveT | 将包含的基元类型。 |
| typename LayoutT | 数据布局的类型。 |
| typename ExtentsT | 指定容器的维度。 |

产品和性能信息（Product and Performance Information）
性能因使用情况、配置和其他因素而异。了解更多信息请访问 www.Intel.com/PerformanceIndex。
通知修订版 #20201201

#### 构造 n_container（Construct an n_container）

说明

N 维（多维）容器在使用前必须先构造。要包含的数据类型必须首先声明为 SDLT_PRIMITIVE，然后选择数据布局，最后确定容器的形状，描述每个维度的范围（extent）。

#### 指定数据布局（Specify Data Layout）

<!-- ==== PAGE 422 ==== -->

与其为不同的数据布局定义不同的容器，不如将要使用的数据布局指定为容器的模板参数。

可用布局总结在下表中。完整细节可以在 n_container 主题的表中找到。

| 布局 | 说明 |
| ---- | ---- |
| layout::soa<> | 结构数组（Structure of Arrays，SOA）。Primitive（基元）的每个数据成员都有自己的 N 维数组。 |
| layout::soa_per_row<> | 每行结构数组（Structure of Arrays Per Row）。Primitive（基元）的每个数据成员每行都有自己的 1 维数组。对剩余的 N-1 维重复该布局。 |
| layout::aos_by_struct | 按结构访问的结构数组（Array of Structures Accessed by Struct）。原生 AOS 布局和数据访问。 |
| layout::aos_by_stride | 按步长访问的结构数组（Array of Structures Accessed by Stride）。通过指向成员内置类型的指针进行原生 SOA 数据访问，使用步长来考虑 Primitive（基元）的大小。 |

#### 数字和常量（Numbers and Constants）

为了定义形状，可以以三种不同形式提供整数值，每种形式依次向编译器提供更少的信息。建议尽可能使用精确的规格说明。编译器掌握的信息越多，优化效果可能越好。

| 整数值规格说明 | 说明 |
| ---- | ---- |
| fixed\<int NumberT\> | 在编译时已知。foo(fixed<1080>(), fixed<1920>()); 后缀 _fixed 将声明一个等效的字面量（literal）。例如，(1080_fixed 等效于 fixed<1080>。foo(1080_fixed, 1920_fixed); ) |
| aligned\<int AlignmentT\>(number) | 程序员保证该数字是 AlignmentT 的倍数。foo(aligned<8>(height), aligned<128>(width)); |
| "int" | 任意整数值。foo(width, height); |

#### 指定容器形状（Specify Container Shape）

n_extent_t<…> 是一个可变参数（variadic）模板，接受定义维度的任意数量的参数。由于使用此类型的构造可能看起来不清楚，因此提供了生成器对象 n_extent，使用熟悉的类似数组定义的语法为所有维度构造范围。可以使用上述尽可能精确的表示形式来指定范围值，以允许编译器更好地证明任何潜在的数据对齐。

```cpp
n_extent[height][width];                 // OK
n_extent[height][aligned<128>(width)];  // Better
n_extent[1080_fixed][1920_fixed];       // Best
```

#### 定义 n_container（Define an n_container）

使用先前声明的基元（与 SDLT v1 相同），

```cpp
struct RGBAs { float red, green, blue, alpha; };
SDLT_PRIMITIVE(RGBAs, red, green, blue, alpha)
```

<!-- ==== PAGE 423 ==== -->

可以如下例所示，声明并实例化一个 HD 图像大小 1920x0180 的 RGBAs 二维容器。

```cpp
typedef n_container<RGBAs, layout::soa, 
                    n_extent_t<fixed<1080>, fixed<1920>>> HdImage;
HdImage image1;
```

如果大小未知，则可以定义范围对编译器未知但在创建容器实例时运行时已知的容器。

```cpp
typedef n_container<RGBAs, layout::soa, n_extent_t<int, int>> Image;
Image image2(n_extent[height][width]);
```

此外，可以使用模板工厂函数 make_n_container<PrimitiveT, LayoutT> 创建容器。

```cpp
auto image1 = make_n_container<RGBAs, 
                          layout::soa>(n_extent[1080_fixed][1920_fixed]);
auto image2 = make_n_container<RGBAs, 
                           layout::soa>(n_extent[height][width]);
```

#### 访问单元格（Access Cells）

容器拥有数据。要访问内部的数据，请使用「访问器（accessor）」。

```cpp
auto ca = image1.const_access();
auto a = image2.access();
```

通过一系列对数组下标运算符 [] 的调用来指定每个维度的索引，类似于 C 中的多维数组。

```cpp
RGBAs pixel = ca[y][x];
float greyscale = (pixel.red + pixel.green + pixel.blue)/3;
a[y][x] = RGBAs(greyscale, greyscale, greyscale); 
```

#### 发现范围（Discover Extents）

访问器知道它们的范围。

使用模板函数 extent_d<int DimensionT>(object)。

```cpp
for (int y = 0; y < extent_d<0>(ca); ++y)
    for (int x = 0; x < extent_d<1>(ca); ++x) {
          RGBAs pixel = ca[y][x];
         // …
    }
```

为方便起见，也提供了非模板方法。

```cpp
for (int y = 0; y < ca.extent_d0(); ++y)
    for (int x = 0; x < ca.extent_d1(); ++x) {
          RGBAs pixel = ca[y][x];
         // …
    }
```

#### 较低维度（Lower Dimensions）

不指定访问器所需的所有维度的结果是创建一个新的较低秩（lower rank）访问器，然后可以访问它。

```cpp
auto cay = ca[y];
RGBAs pixel = cay[x];
```

<!-- ==== PAGE 424 ==== -->

#### 边界（Bounds）

| 类型 | 说明 |
| ---- | ---- |
| bounds_t\<LowerT, UpperT\> | 保存半开区间的下界和上界。它是模板化的，以允许下界和上界使用不同的整数表示形式。其目的是在单个维度上建模有效的迭代空间。 |

边界可用于迭代整个范围，或限制范围内的迭代空间。

##### 创建边界（Creating Bounds）

可以使用完整的 bounds_t 类型创建边界，但这可能很繁琐。

```cpp
bounds_t<int, int>(start, finish)
bounds_t<int, aligned<16>>(start, aligned<16>(finish))
bounds_t<fixed<0>, fixed<1920>>()
```

使用工厂函数 bounds 构建 bounds_t<> 更简单、更清晰。

```cpp
bounds(start,finish);
bounds(start, aligned<16>(finish));
bounds(0_fixed, 1920_fixed)
```

##### 发现边界（Discovering Bounds）

访问器知道其有效的迭代空间。访问器的初始边界设置为下界为 fixed<0>，上界设置为在构造 n_container 时指定的维度的范围值和类型（fixed<>、aligned<> 或 int）。

要查询访问器的给定维度的边界，请使用模板函数 bounds_d<int DimensionT>(object)。

```cpp
auto b0 = bounds_d<0>(ca);
auto b1 = bounds_d<1>(ca);
for (int y = b0.lower(); y < b0.upper(); ++y)
    for (int x = b1.lower(); x < b1.upper(); ++x) {
          RGBAs pixel = ca[y][x];
         // …
    }
```

bounds_t 可以参与 C++11 基于范围的 for 循环。

```cpp
for (auto y: bounds_d<0>(ca))
    for (auto x: bounds_d<1>(ca)) {
          RGBAs pixel = ca[y][x];
         // …
    }
for (auto y: ca.bounds_d0())
    for (auto x: ca.bounds_d1()) {
          RGBAs pixel = ca[y][x];
         // …
    }
```

#### N 维索引和边界（N-Dimensional Indexes and Bounds）

为了在多个维度上建模索引和边界值，分别提供以下模板类：n_index_t<…> 和 n_bounds_t<…>。两者都是可变参数模板，接受任意数量的参数。

n_index 是简化创建 n_index_t 实例的生成器。

```cpp
n_index[540][960]
```

<!-- ==== PAGE 425 ==== -->

n_bounds 是简化创建 n_bounds_t 实例的生成器。

```cpp
n_bounds[bounds(540,1080)][bounds(960,1920)]
```

或者，n_bounds_t 可以用 n_index_t 和 n_extent_t 来定义。

```cpp
n_bounds(n_index[540][960], n_extent[540][960]);
```

#### 访问子部分（Accessing Subsections）

从容器的访问器，可以创建由 n_bounds_t 定义的子部分上的新访问器。

```cpp
auto ca = c.const_access();
auto subsect = ca.section(n_bounds[bounds(540, 1080)][bounds(960,1920)]);
```

其效果是限制 bounds_d<int Dimension> 在子部分访问器上的结果。

您可以创建转换为不同索引空间的新访问器。

```cpp
auto offsetnewSpace = ca.translated_to(n_index[1000][2000]);
auto zeroSpace = ca.translated_to_zero();
```

访问将应用一个转换，将 n_index 映射回创建它的访问器的下界。这允许较小的容器在较大的索引空间中重用（通过块遍历），或将子部分索引空间移回原点。

### 用户级接口（User-Level Interface）

本节介绍 SIMD 数据布局模板（SDLT）的用户级接口。此 API 在 sdlt.h 及其相关头文件中定义。

#### SDLT 基元（SDLT Primitives）

基元（Primitive）表示我们要在 SIMD 中处理的数据。它们可以不仅仅是数据结构。作为 C++ 对象，它可以有自己的修改其数据的方法。

##### 规则（Rules）

- 必须是普通旧数据（Plain Old Data，POD）
- 具有平凡（trivial）复制构造函数
- 具有平凡移动构造函数
- 具有平凡析构函数
- 没有虚函数或虚基类
- 没有引用数据成员
- 没有联合（union）
- 没有位域（bit field）
- 没有 bool 类型
- 比较语义在 SIMD 中效率不高
- 使用 32 位整数并显式与已知值（如 0 或 1）进行比较
- 数据成员需要是公共的，或在对象定义中声明 SDLT_PRIMITIVE_FRIEND

##### 当前限制（Current Limitations）

- 没有指针数据成员
- 没有 C++11 强类型枚举——请改用整数。
- 没有基于数组的数据成员。
- 复制构造函数和赋值运算符（=）由各个成员赋值定义——强烈建议这样做以促进更好的代码生成

<!-- ==== PAGE 426 ==== -->

这些可能看起来是很大的限制，但通常代码可以轻松地重构以满足此要求。例如：

```cpp
class Point3d {
    // methods...
protected:
    double v[3];
};
```

可以重构为对数组中的每个元素都有公共数据成员，并将方法更新为使用 x、y 和 z 数据成员，而不是数组 v。

```cpp
class Point3d {
public:
    // methods...
    double x;
    double y;
    double z;
};
```

为了更好的代码生成，请通过各个成员赋值显式定义复制构造函数和赋值运算符（=）。

##### SDLT_PRIMITIVE 宏（SDLT_PRIMITIVE Macro）

一旦对象满足上述标准，我们就可以将其视为 SDLT 中的 Primitive（基元）类型。为了使 Container 能够导入和导出 Primitive，它必须理解其数据布局。不幸的是，C++11 缺乏编译时反射（reflection），因此用户必须向 SDLT 提供结构数据布局的描述。使用 SDLT_PRIMITIVE 辅助宏可以轻松完成此操作，该宏接受结构类型，后跟其数据成员的逗号分隔列表。

```cpp
SDLT_PRIMITIVE(STRUCT_NAME, DATA_MEMBER_1, ...)
```

示例用法：

```cpp
struct UserObject 
{
    float x;
    float y;
    double acceleration;
    int behavior;
};
SDLT_PRIMITIVE(UserObject, x, y, acceleration, behavior)
```

对象必须先声明为 Primitive，然后才能用于 Container。但是，内置类型（如 float、double、int 等）在使用 Container 之前无需声明为 Primitive。内置类型被 SDLT 自动视为基元。

支持嵌套基元（Nested Primitives），但嵌套基元必须在外层基元之前声明。

示例：由两个 3d 点组成的轴对齐包围盒（Axis Aligned Bounding Box）

```cpp
struct Point3s
{
    float x;
    float y;
    float z;
}; 
struct AABB 
{
    Point3s topLeft;
```

<!-- ==== PAGE 427 ==== -->

```cpp
    Point3s bottomRight;
};
SDLT_PRIMITIVE(Point3s, x, y, z)
SDLT_PRIMITIVE(AABB, topLeft, bottomRight)
```

请注意，结构定义本身不派生自 SDLT，也不使用其任何术语。这种独立性允许类在未使用 SDLT 的代码中使用，只有确实使用 SDLT Containers 的代码才需要看到 Primitive 声明。

#### soa1d_container

Primitive（基元）的一维容器「结构数组」（Structure of Arrays）内存布局的模板类。

```cpp
#include <sdlt/soa1d_container.h>
```

语法

```cpp
template<typename PrimitiveT, 
         int AlignD1OnIndexT = 0, 
         class AllocatorT = allocator::default_alloc>
class soa1d_container;
```

参数

| 参数 | 说明 |
| ---- | ---- |
| typename PrimitiveT | 数组中的每个元素将存储的类型 |
| int AlignD1OnIndexT = 0 | [可选] 数据访问将对齐到的索引（对模板（stencil）有用） |
| class AllocatorT = allocator::default_alloc | [可选] 指定要使用的分配器（allocator）类型。目前仅支持 allocator::default_alloc。 |

说明

Primitive（基元）元素的动态大小容器，内部内存布局为结构数组，提供：

- 与 std::vector 类似的动态调整大小接口
- 适合在 SIMD 循环内高效数据访问的访问器对象

| 成员 | 说明 |
| ---- | ---- |
| typedef size_t size_type; | 向容器方法指定大小时使用的类型。 |
| template \<typename OffsetT = no_offset\> using accessor; | 此容器的访问器的模板别名 |
| template \<typename OffsetT = no_offset\> using const_accessor; | 此容器的 const_accessor 的模板别名 |

<!-- ==== PAGE 428 ==== -->

| 成员类型 | 说明 |
| ---- | ---- |
| soa1d_container(size_type size_d1 = 0u, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个包含 size_d1 个元素的未初始化容器，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名（cache aliasing）。 |
| soa1d_container(size_type size_d1, const PrimitiveT &a_value, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个包含 size_d1 个元素的容器，每个元素用 a_value 初始化，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| template\<typename StlAllocatorT\> soa1d_container(const std::vector\<PrimitiveT, StlAllocatorT\> &other, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个容器，其中包含 other 中每个元素的副本，顺序相同，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| soa1d_container(const PrimitiveT *other_array, size_type number_of_elements, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个容器，其中包含数组 other_array 中 number_of_elements 个元素的副本，顺序相同，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| template\< typename IteratorT \> soa1d_container(IteratorT a_begin, IteratorT an_end, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个容器，其中包含与范围 [a_begin - an_end) 中一样多的元素，每个元素都复制该范围中对应元素的值，顺序相同，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| soa1d_container clone() const; | 返回：一个新的 soa1d_container 实例，带有自己的元素副本 |
| void resize(size_type new_size_d1); | 调整容器大小，使其包含 new_size_d1 个元素。如果新大小大于当前容器大小，则新元素未初始化。 |
| accessor\<\> access(); | 返回：没有嵌入索引偏移的访问器。 |
| accessor\<int\> access(int offset); | 返回：具有基于整数的嵌入索引偏移的访问器。 |

<!-- ==== PAGE 429 ==== -->

| 成员类型 | 说明 |
| ---- | ---- |
| template\<int IndexAlignmentT\> accessor\<aligned_offset\<IndexAlignmentT\> \> access(aligned_offset\<IndexAlignmentT\>); | 返回：具有基于 aligned_offset\<IndexAlignmentT\> 的嵌入索引偏移的访问器。 |
| template\<int OffsetT\> accessor\<fixed_offset\<OffsetT\> \> access(fixed_offset\<OffsetT\>); | 返回：具有基于 fixed_offset\<OffsetT\> 的嵌入索引偏移的访问器。 |
| const_accessor\<\> const_access() const; | 返回：没有嵌入索引偏移的 const_accessor。 |
| const_accessor\<int\> const_access(int offset) const; | 返回：具有基于整数的嵌入索引偏移的 const_accessor。 |
| const_accessor\<aligned_offset\<IndexAlignmentT\> \> const_access(aligned_offset\<IndexAlignmentT\> offset) const; | 返回：具有基于 aligned_offset\<IndexAlignmentT\> 的嵌入索引偏移的 const_accessor。 |
| template\<int OffsetT\> const_accessor\<fixed_offset\<OffsetT\> \> const_access(fixed_offset\<OffsetT\>) const; | 返回：具有基于 fixed_offset\<OffsetT\> 的嵌入索引偏移的 const_accessor。 |

#### STL 兼容性（STL Compatibility）

除了上表解释的性能导向接口外，soa1d_container 还实现了 std::vector 接口的子集，该子集旨在便于集成，而非高性能。由于仅导入/导出的要求，我们无法返回对象的引用，而是迭代器和 operator[] 返回 Proxy 对象，而其他「const」方法返回「value_type const」。此外，迭代器不支持 -> 运算符。尽管有此限制，迭代器仍可传递给任何 STL 算法。此外，出于性能原因，resize 不会初始化新元素。实现了以下 std::vector 接口方法：

- size、max_size、capacity、empty、reserve、shrink_to_fit
- assign、push_back、pop_back、clear、insert、emplace、erase
- cbegin、cend、begin、end、begin、end、crbegin、crend、rbegin、rend、rbegin、rend
- operator[]、front() const、back() const、at() const
- swap、==、!=
- swap、soa1d_container(soa1d_container&& donor)、soa1d_container & operator=(soa1d_container&& donor)

#### aos1d_container

Primitive（基元）的一维容器「结构数组」（Array of Structures）内存布局的模板类。

```cpp
#include <sdlt/aos1d_container.h>
```

语法

```cpp
template<
    typename PrimitiveT, 
    AccessBy AccessByT,
    class AllocatorT = allocator::default_alloc
>
class aos1d_container;
```

<!-- ==== PAGE 430 ==== -->

参数

| 参数 | 说明 |
| ---- | ---- |
| typename PrimitiveT | 数组中的每个元素将存储的类型 |
| access_by AccessByT | 控制如何访问内存布局的枚举。除非在向量化时遇到问题，否则建议使用 access_by_struct。有关更多详细信息，请参阅 access_by 的文档。 |
| class AllocatorT = allocator::default_alloc | [可选] 指定要使用的分配器类型。目前仅支持 allocator::default_alloc。 |

说明

提供与 soa1d_container 兼容的接口，同时内部保持结构数组（Array of Structures）的内存布局。用户可以通过更改使用的容器类型轻松切换数据布局。针对访问器、代理（Proxy）元素和成员编写的其余代码可以保持不变。

- 与 std::vector 类似的动态调整大小接口
- 适合在 SIMD 循环内高效数据访问的访问器对象

| 成员 | 说明 |
| ---- | ---- |
| typedef size_t size_type; | 向容器方法指定大小时使用的类型。 |
| template \<typename OffsetT = no_offset\> using accessor; | 此容器的访问器的模板别名 |
| template \<typename OffsetT = no_offset\> using const_accessor; | 此容器的 const_accessor 的模板别名 |

| 成员类型 | 说明 |
| ---- | ---- |
| aos1d_container(size_type size_d1 = 0u, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个包含 size_d1 个元素的未初始化容器，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| aos1d_container(size_type size_d1, const PrimitiveT &a_value, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个包含 size_d1 个元素的容器，每个元素用 a_value 初始化，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| template\<typename StlAllocatorT\> aos1d_container(const std::vector\<PrimitiveT, StlAllocatorT\> &other, buffer_offset_in_cachelines buffer_offset | 构造一个容器，其中包含 other 中每个元素的副本，顺序相同，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |

<!-- ==== PAGE 431 ==== -->

| 成员类型 | 说明 |
| ---- | ---- |
| = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 上表中构造函数的参数默认值延续（该行与上一行共同构成完整的模板构造函数签名）。 |
| aos1d_container(const PrimitiveT *other_array, size_type number_of_elements, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个容器，其中包含数组 other_array 中 number_of_elements 个元素的副本，顺序相同，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| template\< typename IteratorT \> aos1d_container(IteratorT a_begin, IteratorT an_end, buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const allocator_type & an_allocator = allocator_type()); | 构造一个容器，其中包含与范围 [a_begin-an_end) 中一样多的元素，每个元素都复制该范围中对应元素的值，顺序相同，使用可选指定的分配器实例，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名。 |
| aos1d_container clone() const; | 返回：一个新的 aos1d_container 实例，带有自己的元素副本 |
| void resize(size_type new_size_d1); | 调整容器大小，使其包含 new_size_d1 个元素。如果新大小大于当前容器大小，则新元素未初始化。 |
| accessor\<\> access(); | 返回：没有嵌入索引偏移的访问器。 |
| accessor\<int\> access(int offset); | 返回：具有基于整数的嵌入索引偏移的访问器。 |
| template\<int IndexAlignmentT\> accessor\<aligned_offset\<IndexAlignmentT\> \> access(aligned_offset\<IndexAlignmentT\>); | 返回：具有基于 aligned_offset\<IndexAlignmentT\> 的嵌入索引偏移的访问器。 |
| template\<int OffsetT\> accessor\<fixed_offset\<OffsetT\> \> access(fixed_offset\<OffsetT\>); | 返回：具有基于 fixed_offset\<OffsetT\> 的嵌入索引偏移的访问器。 |
| const_accessor\<\> const_access() const; | 返回：没有嵌入索引偏移的 const_accessor。 |
| const_accessor\<int\> const_access(int offset) const; | 返回：具有基于整数的嵌入索引偏移的 const_accessor。 |
| const_accessor\<aligned_offset\<IndexAlignmentT\> \> const_access(aligned_offset\<IndexAlignmentT\> offset) const; | 返回：具有基于 aligned_offset\<IndexAlignmentT\> 的嵌入索引偏移的 const_accessor。 |

<!-- ==== PAGE 432 ==== -->

| 成员类型 | 说明 |
| ---- | ---- |
| template\<int OffsetT\> const_accessor\<fixed_offset\<OffsetT\> \> const_access(fixed_offset\<OffsetT\>) const; | 返回：具有基于 fixed_offset\<OffsetT\> 的嵌入索引偏移的 const_accessor。 |

#### STL 兼容性（STL Compatibility）

除了上表解释的性能导向接口外，aos1d_container 还实现了 std::vector 接口的子集，该子集旨在便于集成，而非高性能。由于仅导入/导出的要求，我们无法返回对象的引用，而是迭代器和 operator[] 返回 Proxy 对象，而其他「const」方法返回「value_type const」。此外，迭代器不支持 -> 运算符。尽管有此限制，迭代器仍可传递给任何 STL 算法。此外，出于性能原因，resize 不会初始化新元素。实现了以下 std::vector 接口方法：

- size、max_size、capacity、empty、reserve、shrink_to_fit
- assign、push_back、pop_back、clear、insert、emplace、erase
- cbegin、cend、begin、end、crbegin、crend、rbegin、rend、rbegin、rend
- operator[]、front() const、back() const、at() const
- swap、==、!=
- swap、aos1d_container(aos1d_container&& donor)、aos1d_container & operator=(aos1d_container&& donor)

#### access_by

控制如何访问内存布局的枚举。

```cpp
#include <sdlt/access_by.h>
```

语法

```cpp
enum access_by
{
    access_by_struct,
    access_by_stride
};
```

说明

access_by_struct 通过结构成员访问进行数据访问。嵌套结构将以嵌套方式深入结构成员。例如，包含两个 Point3d 对象（具有 x、y、z 数据成员）的轴对齐包围盒（AABB）将逻辑上展开为类似：

```cpp
AABB local;
local = accessor.mData[i];
```

access_by_stride 将通过指向内置类型的指针进行数据访问，并使用步长来考虑基元（primitive）的大小。对于包含两个 Point3d 对象（具有 x、y、z 数据成员）的轴对齐包围盒（AABB）将逻辑上展开为类似：

```cpp
AABB local;
local.topLeft.x = *(accessor.mData + offsetof(AABB,topLeft) + offset(Point3d,x) + 
(sizeof(AABB)*i));
local.topLeft.y = *(accessor.mData + offsetof(AABB,topLeft) + offset(Point3d,y) + 
(sizeof(AABB)*i));
local.topLeft.z = *(accessor.mData + offsetof(AABB,topLeft) + offset(Point3d,z) + 
(sizeof(AABB)*i));
local.topRight.x = *(accessor.mData + offsetof(AABB,topRight) + offset(Point3d,x) + 
```

<!-- ==== PAGE 433 ==== -->

```cpp
(sizeof(AABB)*i));
local.topRight.y = *(accessor.mData + offsetof(AABB,topRight) + offset(Point3d,y) + 
(sizeof(AABB)*i));
local.topRight.z = *(accessor.mData + offsetof(AABB,topRight) + offset(Point3d,z) + 
(sizeof(AABB)*i));
```

在向量化时，access_by_struct 有时可以生成更好的代码，因为编译器可以执行宽加载（wide load）并使用 shuffle/insert 指令将数据移入 SIMD 寄存器。然而，根据基元（primitive）的复杂性，它也可能无法向量化，尤其是当基元包含嵌套结构时。

另一方面，access_by_stride 总是能成功向量化，因为数据访问被简化为带步长的数组指针。编译器能够处理任何复杂度的基元，因为它从未看到复杂性，而只是看到带步长访问的简单数组指针。

access_by_struct 可能是最佳选择，因为它提供了生成更好代码的机会，尤其是在 SIMD 循环之外使用时。但是，如果在向量化时遇到问题，请尝试 access_by_stride 看看是否可以缓解问题。

我们将此选择留给开发人员，并要求他们明确做出选择，因此这不是隐藏的行为。

#### n_container

N 维容器的模板类。包含的基元类型、精确的内存布局和容器形状通过模板参数定义。

语法

```cpp
template <typename PrimitiveT, 
          typename LayoutT, 
          typename ExtentsT,
          typename AllocatorT >
class n_container;
```

说明

PrimitiveT 元素的 N 维容器，具有预定义的内存布局和形状。提供适合在 SIMD 循环内灵活高效数据访问的访问器接口。

下表提供有关 n_container 模板参数的信息。

| 模板参数 | 说明 |
| ---- | ---- |
| typename PrimitiveT | 多维容器中每个单元格将存储的类型。<br>要求：PrimitiveT 必须事先用 SDLT_PRIMITIVE 宏声明。 |
| typename LayoutT | 容器中单元格的内存中数据布局。<br>要求：LayoutT 必须是 layout 命名空间中的类。 |
| typename ExtentsT | 容器的形状。<br>要求：ExtentsT 必须是 n_extent_t 可变参数模板的具体类型。 |
| class AllocatorT = allocator::default_alloc | [可选] 指定要使用的分配器类型。 |

<!-- ==== PAGE 434 ==== -->

| 模板参数 | 说明 |
| ---- | ---- |
| allocator::default_alloc 是目前唯一支持的分配器。 |

下表提供有关定义为 n_container 成员的类型的信息。

| 成员类型 | 说明 |
| ---- | ---- |
| typedef PrimitiveT primitive_type; | 容器每个单元格内的类型。 |
| typedef PrimitiveT allocator_type; | 容器使用的分配器的类型。 |
| typedef implementation-defined accessor | 可以对此容器写入或读取单元格的访问器的类型。 |
| typedef implementation-defined const_accessor; | 可以从此容器读取单元格的 const_accessor 的类型。 |

下表提供有关 n_container 方法的信息。

| 成员 | 说明 |
| ---- | ---- |
| n_container(const ExtentsT &a_extents, buffer_offset_in_cachelines buffer_offset =buffer_offset_in_cachelines(0), const AllocatorT &an_allocator=AllocatorT()) | 构造一个形状为 a_extents 的未初始化容器，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名，使用可选指定的分配器实例。 |
| n_container(buffer_offset_in_cachelines buffer_offset = buffer_offset_in_cachelines(0), const AllocatorT &an_allocator=AllocatorT()) | 构造一个形状通过模板参数 ExtentsT 定义的未初始化容器，使用可选指定的缓存行数在内存中偏移缓冲区起始位置，以允许管理 4k 缓存别名，使用可选指定的分配器实例。<br>ExtentsT 必须是默认可构造的。仅当 ExtentsT 完全由 fixed\<NumberT\> 类型组成时才为真。 |
| n_container(n_container&& donor) | 转移 donor 当前拥有的缓冲区和组织（如果有）。donor 上任何未完成的访问器都不再有效。 |
| n_container & operator = (n_container&& donor) | 释放任何现有缓冲区，然后转移 donor 当前拥有的缓冲区和组织（如果有）。donor 上任何未完成的访问器都不再有效。<br>返回：对此实例的引用。 |
| const ExtentsT& n_extent () const | 提供容器的形状。或者，可以使用自由模板函数 extent_d\<int DimensionT\>(const n_container &)。 |

<!-- ==== PAGE 435 ==== -->

| 成员 | 说明 |
| ---- | ---- |
| 返回：描述容器形状的 ExtentsT 实例的常量引用。 |
| const_accessor const_access(); | 构造一个了解底层数据组织的 const_accessor，以读取容器内的单元格。<br>返回：容器的 const_accessor |
| accessor access(); | 构造一个了解底层数据组织的访问器，以写入或读取容器内的单元格。<br>返回：容器的访问器 |

下表提供有关 n_container 的友元（friend）函数的信息。

| 友元函数 | 说明 |
| ---- | ---- |
| std::ostream& operator \<\< (std::ostream& output_stream, const n_container & a_container) | 将 a_container 的范围值的字符串表示追加到 a_output_stream。<br>返回：用于链式调用的 a_output_stream 的引用。 |

### 布局（Layouts）

#### sdlt::layout 命名空间

与其为不同的数据布局使用不同的容器类型，库使用 layout 命名空间中的类型作为 n_container 的模板参数。

可用布局在命名空间 layout 中定义，并总结在下表中。

| 布局 | 说明 |
| ---- | ---- |
| template \<typename AlignOnColumnIndexT=0\> layout::soa | 结构数组（Structure of Arrays）：Primitive（基元）的每个数据成员都有自己的 N 维数组。这些数组在连续缓冲区中背靠背放置。模板参数 AlignOnColumnIndexT 标识行的哪个列索引应对齐缓存行。每一行的 AlignOnColumnIndexT 都按缓存行对齐。 |
| template \<typename AlignOnColumnIndexT\> layout::soa_per_row | 每行结构数组（Structure of Arrays Per Row）：Primitive（基元）的每个数据成员在行维度（Soa1d）上都有自己的 1 维数组，背靠背放置。每一行的 AlignOnColumnIndexT 都按缓存行对齐。多个这样的 Soa1d 按顺序排列以模拟剩余维度，实际上成为一个数组的结构数组（Array of Structures of Arrays），其中 SOA 的数组大小是行的范围。当行的范围可以是 fixed\<NumberT\> 时，这尤其高效。 |

<!-- ==== PAGE 436 ==== -->

| 布局 | 说明 |
| ---- | ---- |
| 注意：如果行的大小在编译时未知，请考虑添加一个固定为 fixed\<NumberT\> 的额外维度，并按其细分该行。 |
| layout::aos_by_struct | 按结构访问的结构数组（Array of Structures Accessed by Struct）：Primitive（基元）以原生格式背靠背放置在内存中，访问通过结构或成员访问进行。嵌套结构将以嵌套方式深入结构成员。 |
| layout::aos_by_stride | 按步长访问的结构数组（Array of Structures Accessed by Stride）：Primitive（基元）以原生格式背靠背放置在内存中，并通过指向内置类型的指针访问，使用步长来考虑 Primitive（基元）的大小。如果 aos_by_struct 无法向量化，这会很有用。 |

说明

这些类是空的，仅用于对指定布局的容器进行特化。

### 形状（Shape）

可变参数模板类 n_extent_t 描述 n 维容器的形状。具体来说，是维度的数量以及每个维度的大小。

语法

```cpp
template<typename... TypeListT>
class n_extent_t
```

说明

n_extent_t 将容器的形状表示为每个维度的大小序列。每个维度的大小可以由不同的类型表示。这种灵活性允许使用相同的接口来声明维度在编译时完全已知的 n_extents_t（使用 fixed\<int NumberT\>），或仅在运行时已知的（使用 int），或仅在运行时已知但保证是对齐的倍数的（使用 aligned\<int Alignment\>）。有关详细信息，请参阅数字表示部分。

下表提供有关 n_extent_t 模板参数的信息。

| 模板参数 | 说明 |
| ---- | ---- |
| typename... TypeListT | 逗号分隔的类型列表，其中提供的类型数量控制维度的数量。列表中的每个类型标识相应维度的大小如何表示。维度的顺序与声明多维数组的 C++ 下标顺序相同，从左到右。每个描述相应维度大小（范围）的值必须是 int、fixed\<NumberT\> 或 aligned\<AlignmentT\> 类型，按照 C++ 下标的常规顺序——从外到内。 |

下表提供有关 n_extent_t 成员的信息。
