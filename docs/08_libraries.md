<!-- ==== PAGE 406 ==== -->


库（Libraries）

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
<!-- ==== PAGE 437 ==== -->


| 成员 | 说明 |
| --- | --- |
| `n_extent_t()` | 要求：`TypeListT` 中的每个类型都可默认构造。效果：构造 `n_extent_t`，使用 `TypeListT` 中每个类型的默认值作为维度大小。一般而言，只有当每个类型都是 `fixed<NumberT>` 时才会被正确初始化。 |
| `n_extent_t(const n_extent_t &a_other)` | 效果：构造 `n_extent_t`，从 `a_other` 复制每个维度的大小。 |
| `explicit n_extent_t(const TypeListT & … a_values)` | 效果：构造 `n_extent_t`，使用作为参数传入的 `a_values` 列表中对应的值初始化每个维度。使用时，`a_values` 是一个以逗号分隔的值列表，其长度和类型由 `TypeListT` 定义。 |
| `template<int DimensionT> auto get() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：确定 `DimensionT` 的 extent（维度大小）。返回值：以 `DimensionT` 在 0 基 `TypeListT` 中的位置所声明的类型，返回指定 `DimensionT` 的 extent。 |
| `template<int DimensionT> auto rightmost_dimensions() const` | 要求：`DimensionT >= 0` 且 `DimensionT <= rank`。效果：通过从本实例复制最右侧的 `DimensionT` 个值，构造一个较低秩（rank）的 `n_extent_t`。返回值：`n_extent[get<rank - DimensionT>()][get<rank + 1 - DimensionT>()][get<…>()][get<row_dimension>()]` |
| `template<class... OtherTypeListT> bool operator == (const n_extent_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩（rank）与本实例相同。效果：比较每个维度的大小是否相等。仅比较数值，不比较各维度的类型。返回值：若所有维度数值相等则返回 `true`，否则返回 `false`。 |

<!-- ==== PAGE 438 ==== -->


| 成员 | 说明 |
| --- | --- |
| `template<class... OtherTypeListT> bool operator != (const n_extent_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的大小是否不相等。仅比较数值，不比较各维度的类型。返回值：若任一维度数值不同则返回 `true`，否则返回 `false`。 |
| `size_t size() const` | 返回值：extent 指定的元素数量。效果：通过将每个维度的当前 extent 值相乘，计算这些 extent 所表示的单元数量。返回值：`get<0>()*get<1>()*get<…>()*get<rank-1>()` |

下表提供有关 `n_extent_t` 友元函数的信息。

| 友元函数 | 说明 |
| --- | --- |
| `std::ostream& operator << (std::ostream& output_stream, const n_extent_t & a_extents)` | 效果：将 `a_extents` 值的字符串表示形式追加到 `a_output_stream`。返回值：返回对 `a_output_stream` 的引用，以支持链式调用。 |

### n_extent_generator

用于更简单、更清晰地创建 `n_extent_t` 对象。

**语法**

```cpp
template<typename... TypeListT>
class n_extent_generator;

namespace {
    // Instance of generator object
    n_extent_generator<> n_extent;
}
```

**说明**

生成器对象提供递归构造的 `operator []` 重载，可接受 `fixed<>`、`aligned<>` 和整数值，从而一次一个维度地构建 `n_extent_t<…>` 实例。其主要目的是支持与 C 多维数组定义类似的用法语法：

对比以下示例：直接实例化三个 `n_extent_t` 实例，与使用生成器对象实例化等效的实例。

```cpp
n_extent_t<int, int> ext1(height, width);
n_extent_t<int, aligned<128>> ext2(height, width);
n_extent_t<fixed<1080>, fixed<1920>> ext3(1080_fixed, 1920_fixed);
```

```cpp
auto ext1 = n_extent[height][width];
auto ext2 = n_extent[height][aligned<128>(width)];
auto ext3 = n_extent[1080_fixed][1920_fixed];
```

#### Class Hierarchy（类层次结构）

<!-- ==== PAGE 439 ==== -->


预期 `n_extent_generator<…>` 不会直接用作数据成员或参数，而只使用其派生的 `n_extent_t<...>`。生成器对象 `n_extent` 可在任何期望 `n_extent_t<…>` 的位置被自动向下转型（downcast）。

下表提供 `n_extent_generator` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定生成器当前表示的维度数量。列表中的每个类型标识相应维度的大小应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

下表提供有关 `n_extent_generator` 中除继承自 `n_extent_t` 之外所定义的成员类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef n_extent_t<TypeListT...> value_type` | 任何链式 `[]` 运算符调用所产生的值的类型。 |

下表提供有关 `n_extent_generator` 中除继承自 `n_extent_t` 之外所定义的成员的信息。

| 成员 | 说明 |
| --- | --- |
| `n_extent_generator()` | 要求：`TypeListT` 为空。效果：构造未指定任何 extent 的生成器。 |
| `n_extent_generator(const n_extent_generator &a_other)` | 效果：构造生成器，从 `a_other` 复制任何 extent 值。 |
| `n_extent_generator<TypeListT..., int> operator [] (int a_size) const` | 要求：`a_size >= 0`。返回值：带额外最右侧整数基 extent 的 `n_extent_generator<…>`。 |
| `n_extent_generator<TypeListT..., fixed<NumberT>> operator [] (fixed<NumberT> a_size) const` | 要求：`a_size >= 0`。返回值：带额外最右侧 `fixed<NumberT>` extent 的 `n_extent_generator<…>`。 |
| `n_extent_generator<TypeListT..., aligned<AlignmentT>> operator [] (aligned<AlignmentT> a_size)` | 要求：`a_size >= 0`。返回值：带额外最右侧基于 `aligned<AlignmentT>` 的 extent 的 `n_extent_generator<…>`。 |
| `value_type value() const` | 返回值：具有由生成器聚合的多维 extent 的正确类型和值的 `n_extent_t<…>`。 |

#### make_n_container 模板函数

<!-- ==== PAGE 440 ==== -->


用于基于传入的 `n_extent_t` 构造类型正确的 `n_container<…>` 实例的工厂函数。

**语法**

```cpp
template<
    typename PrimitiveT,
    typename LayoutT,
    typename AllocatorT = allocator::default_alloc,
    typename ExtentsT
>
auto make_n_container(const ExtentsT &_extents)
->n_container<PrimitiveT, LayoutT, ExtentsT, AllocatorT>
```

**说明**

使用 `make_n_container` 可以通过模板参数推导（template argument deduction）更轻松地创建 n 维容器，并避免指定 extents 的类型。

下面是实例化高清（High Definition）图像对象的示例。

```cpp
typedef n_container<RGBAs, layout::soa,
                    n_extent_t<int, int>> HdImage;
HdImage image1(n_extent[1080][1920]);
```

或者，也可以使用带 C++11 关键字 `auto` 的工厂函数，如下所示。

```cpp
auto image1 = make_n_container<RGBAs,
                          layout::soa>(n_extent[1080][1920]);
```

#### extent_d 模板函数

**语法**

```cpp
template<int DimensionT, typename ObjT>
auto extent_d(const ObjT &a_obj)
```

**说明**

该模板函数提供了一种一致的方式来确定多维对象某个维度的 extent。当只需要单个维度的 extent 时，可以避免提取完整的 `n_extent_t<…>`。

| 模板参数 | 说明 |
| --- | --- |
| `int DimensionT` | 从最左侧维度开始的 0 基索引，指示要查询哪个 n 维度的 extent。要求：`DimensionT >= 0` 且 `DimensionT < ObjT::rank`。 |

<!-- ==== PAGE 441 ==== -->


| 模板参数 | 说明 |
| --- | --- |
| `typename ObjT` | 要从中检索 extent 的 n 维对象的类型。要求：`ObjT` 为以下之一：`n_container<…>`、`n_extent_t<…>`、`n_extent_generator<…>`。 |

**返回值**

返回与所请求的 `a_obj` 的 `DimensionT` 对应的、类型正确的 extent。

**示例**

```cpp
template <typename VolumeT>
void foo(const VolumeT & a_volume)
{
    int extent_z = extent_d<0>(volume);
    int extent_y = extent_d<1>(volume);
    int extent_x = extent_d<2>(volume);
    /…
}
```

### Bounds（边界）

本节提供与 SIMD 数据布局模板（SDLT）的边界（bounds）相关的信息。

#### bounds_t

表示具有下界和上界的半开区间（half-open interval）的类。`#include <sdlt/bounds.h>`

**语法**

```cpp
template<typename LowerT = int, typename UpperT = int>
struct bounds_t
```

**说明**

`bounds_t` 保存半开区间的下界和上界。它是模板化的，允许下界和上界使用不同的表示。支持的类型包括 `fixed<NumberT>`、`aligned<AlignmentT>` 和整数值。`bounds_t` 对单个维度上的有效迭代空间（iteration space）进行建模。`bounds_t` 可用于表示维度整个 extent 上的迭代空间，也可用于将迭代空间限制在 extent 之内。`n_bounds_t` 聚合多个 `bounds_t` 对象，以允许构造限制多个 extent 的多维子区域。

该类接口与 C++ 基于范围的循环（range-based loops）兼容，以简化迭代。

| 模板参数 | 说明 |
| --- | --- |
| `typename LowerT = int` | 下界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |
| `typename UpperT = int` | 上界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

| 成员类型 | 说明 |
| --- | --- |
| `typedef LowerT lower_type` | 下界的类型。 |

<!-- ==== PAGE 442 ==== -->


| 成员类型 | 说明 |
| --- | --- |
| `typedef UpperT upper_type` | 上界的类型。 |
| `typedef implementation-defined iterator` | 用于支持 C++ 基于范围的循环的迭代器类型。 |

| 成员 | 说明 |
| --- | --- |
| `bounds_t()` | 效果：构造下界和上界均未初始化的 `bounds_t`。 |
| `bounds_t(lower_type l, upper_type u)` | 要求：`u >= l`。效果：构造表示半开区间 `[l, u)` 的 `bounds_t`。 |
| `bounds_t(const bounds_t & a_other)` | 效果：构造 `bounds_t`，其下界和上界以 `a_other` 的对应值初始化。 |
| `template<typename OtherLowerT, typename OtherUpperT> bounds_t(const bounds_t<OtherLowerT, OtherUpperT> & a_other)` | 要求：`OtherLowerT` 和 `OtherUpperT` 可以合法地转换为 `lower_type` 和 `upper_type`。例如，将 `int` 转换为 `fixed<8>()` 是非法的。效果：构造 `bounds_t`，其下界和上界以 `a_other` 的对应值初始化。 |
| `void set(lower_type l, upper_type u)` | 效果：设置包含式（inclusive）下界的索引和排他式（exclusive）上界的索引。 |
| `void set_lower(lower_type a_lower)` | 效果：设置包含式下界的索引。 |
| `void set_upper(upper_type a_upper)` | 效果：设置排他式上界的索引。 |
| `lower_type lower() const` | 返回值：包含式下界的索引。 |
| `upper_type upper() const` | 返回值：排他式上界的索引。 |
| `iterator begin() const` | 返回值：包含式下界的索引迭代器。注意：C++11 基于范围的循环需要 `begin()` 和 `end()`。 |
| `iterator end() const` | 返回值：排他式上界的索引迭代器。注意：C++11 基于范围的循环需要 `begin()` 和 `end()`。 |
| `auto width() const` | 效果：确定 `lower()` 和 `upper()` 边界之间半开区间内的迭代空间宽度。返回值：`upper() – lower()`。注意：返回类型取决于 `upper()` 和 `lower()` 的类型相减所得的类型。 |

<!-- ==== PAGE 443 ==== -->


| 成员 | 说明 |
| --- | --- |
| `template<typename OtherLowerT, typename OtherUpperT> bool contains(const bounds_t<OtherLowerT, OtherUpperT> &a_other) const` | 效果：确定 `a_other` 的区间是否完全包含在本对象的边界内。返回值：`(a_other.lower() >= lower() && a_other.upper() <= upper())` |
| `template<typename T> auto operator + (const T &offset) const` | 效果：创建新的 `bounds_t` 实例，下界和上界均加上 offset。返回值：`bounds(lower() + offset, upper()+offset)`。注意：由于加上 offset 的结果，返回的 `bounds_t` 的 `lower_type` 和 `upper_type` 可能会不同。 |
| `template<typename T> auto operator - (const T & offset) const` | 效果：创建新的 `bounds_t` 实例，下界和上界均减去 offset。返回值：`bounds(lower() - offset, upper()-offset)`。注意：由于减去 T 的结果，返回对象的 `lower_type` 和 `upper_type` 可能会不同。 |
| `bool operator == (const bounds_t &a_other) const` | 效果：与同类型的 `bounds_t` 对象进行相等比较。返回值：`(lower() == a_other.lower() && upper() == a_other.upper())` |
| `template<typename OtherLowerT, typename OtherUpperT> bool operator == (const bounds_t<OtherLowerT, OtherUpperT> &a_other) const` | 效果：与 `lower_type` 或 `upper_type` 不同的 `bounds_t` 对象进行相等比较。返回值：`(lower() == a_other.lower() && upper() == a_other.upper())` |
| `bool operator != (const bounds_t &) const` | 效果：与同类型的 `bounds_t` 对象进行不等比较。返回值：`(lower() != a_other.lower() || upper() != a_other.upper())` |
| `template<typename OtherLowerT, typename OtherUpperT> bool operator != (const bounds_t<OtherLowerT, OtherUpperT> &a_other) const` | 效果：与 `lower_type` 或 `upper_type` 不同的 `bounds_t` 对象进行不等比较。返回值：`(lower() != a_other.lower() || upper() != a_other.upper())` |

| 友元函数 | 说明 |
| --- | --- |
| `std::ostream& operator << (std::ostream& a_output_stream, const bounds_t &a_bounds)` | 效果：将 `bounds_t` 的下界和上界值的字符串表示形式追加到 `a_output_stream`。返回值：返回对 `a_output_stream` 的引用，以支持链式调用。 |

#### 基于范围的循环支持（Range-based Loops Support）

<!-- ==== PAGE 444 ==== -->


`bounds_t` 提供返回迭代器的 `begin()` 和 `end()` 方法，以支持 C++11 基于范围的循环。当对多维容器的边界进行迭代时，这可以节省不少输入量并提高代码清晰度。

对比以下两种写法：

```cpp
auto ca = image_container.const_access();
auto b0 = bounds_d<0>(ca);
auto b1 = bounds_d<1>(ca);
for (auto y = b0.lower(); y < b0.upper(); ++y)
    for (auto x = b1.lower(); x < b1.upper(); ++x) {
          RGBAs pixel = ca[y][x];
            // …
    }
```

和：

```cpp
auto ca = image_container.const_access();
for (auto y: bounds_d<0>(ca))
    for (auto x: bounds_d<1>(ca)) {
          RGBAs pixel = ca[y][x];
            // …
    }
```

注意，迭代器只给出边界内的索引值，而不是对象值。它应像上面的示例一样用于对访问器（accessor）进行索引。

#### sdlt::bounds 模板函数

为创建 `bounds_t` 对象而提供的工厂函数。`#include <sdlt/bounds.h>`

**语法**

```cpp
template<typename LowerT, typename UpperT>
auto bounds(LowerT a_lower, UpperT a_upper)
```

**说明**

为了使 `bounds_t` 对象的创建更简洁，提供了工厂函数 `bounds`。它基本上可以根据传入的参数推导出 `LowerT` 和 `UpperT`。

| 模板参数 | 说明 |
| --- | --- |
| `typename LowerT = int` | 下界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |
| `typename UpperT = int` | 上界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

**返回值**

返回与传入工厂函数的 `a_lower` 和 `a_upper` 的类型相对应的、类型正确的 `bounds_t<LowerT, UpperT>`。

**示例：**

对比实例化 bounds 的两种方式：

```cpp
bounds_t<fixed<0>, aligned<16>> my_bounds1(0_fixed, aligned<16>(upper))
auto my_bounds2 = bounds_t<fixed<0>, aligned<16>>(0_fixed, aligned<16>(upper))
```

使用工厂函数：

```cpp
auto my_bounds = bounds(0_fixed, aligned<16>(upper))
```

<!-- ==== PAGE 445 ==== -->


#### n_bounds_t

描述 N 维容器上有效迭代空间的可变参数模板类。`#include <sdlt/n_bounds.h>`

**语法**

```cpp
template<typename... TypeListT>
class n_bounds_t
```

**说明**

`n_bounds_t` 将 `n_container` 或其访问器上的有效迭代空间表示为每个维度的 `bounds_t` 序列。每个维度的 `bounds_t` 可以由不同类型表示。这种灵活性使得同一个接口既可以用于声明维度在编译时完全已知（使用 `fixed<int NumberT>`）的 `n_bounds_t`，也可以用于仅在运行时才知道（使用 `int`）的 `n_bounds_t`，或者仅在运行时才知道但保证是对齐（`aligned<int Alignment>`）的倍数的 `n_bounds_t`。有关详细信息，请参阅「Number Representation（数值表示）」一节。

创建 `n_container` 时，其 `n_bounds_t` 每个维度的包含式下界总是从 `fixed<0>` 开始，排他式上界与维度的 extent 匹配。访问器可以平移（translate）到不同的索引空间，也可以将其迭代空间限制为子区域，这将改变这些访问器提供的 `n_bounds_t`。

下表提供有关 `n_bounds_t` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的边界应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：列表中的类型为 `bounds_t<LowerT, UpperT>`。 |

下表提供有关 `n_bounds_t` 成员类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef implementation-defined lower_type` | 由方法 `lower()` 返回的 `n_index_t<…>` 的类型。 |
| `typedef implementation-defined upper_type` | 由方法 `upper()` 返回的 `n_index_t<…>` 的类型。 |

下表提供有关 `n_bounds_t` 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int rank;` | 维度数量。 |
| `static constexpr int row_dimension = rank-1;` | 被视为行的最后一个维度的索引。 |

<!-- ==== PAGE 446 ==== -->


| 成员 | 说明 |
| --- | --- |
| `n_bounds_t()` | 要求：`TypeListT` 中的每个 `bounds_t` 都可默认构造。效果：构造 `n_bounds_t`，使用 `TypeListT` 中每个 `bounds_t` 的默认值作为维度大小。一般而言，只有当每个 `bounds_t` 的 `LowerT` 和 `UpperT` 都是 `fixed<NumberT>` 时才会被正确初始化。 |
| `n_bounds_t(const n_bounds_t &a_other)` | 效果：构造 `n_bounds_t`，从 `a_other` 复制每个维度的边界。 |
| `template<int DimensionT> auto get() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：确定 `DimensionT` 的边界。返回值：以 `DimensionT` 在 0 基 `TypeListT` 中的位置所声明的类型，返回指定 `DimensionT` 的 `bounds_t`。 |
| `lower_type lower()` | 效果：构建表示所有维度包含式下界的 `n_index<…>`。返回值：`n_index[get<0>().lower()][get<1>().lower()][get<…>().lower()][get<row_dimension>().lower()]` |
| `upper_type upper()` | 效果：构建表示所有维度排他式上界的 `n_index<…>`。返回值：`n_index[get<0>().upper()][get<1>().upper()][get<…>().upper()][get<row_dimension>().upper()]` |
| `template<typename... OtherTypeListT> bool contains(n_bounds_t<OtherTypeListT...> &a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：确定传入的 `n_bounds_t` 的每个维度是否完全包含在本对象每个维度的边界内。返回值：`get<0>().contains(a_other.get<0>()) && get<1>().contains(a_other.get<1>()) && get<…>().contains(a_other.get<…>()) && get<row_dimension>().contains(a_other.get<row_dimension>())` |
| `template<class... OtherTypeListT> bool operator == (const n_bounds_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的边界是否相等。仅比较数值，不比较各维度的类型。返回值：若所有维度数值相等则返回 `true`，否则返回 `false`。 |

<!-- ==== PAGE 447 ==== -->


| 成员 | 说明 |
| --- | --- |
| `template<class... OtherTypeListT> bool operator == (const n_bounds_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的边界是否相等。仅比较数值，不比较各维度的类型。返回值：若所有维度数值相等则返回 `true`，否则返回 `false`。 |
| `template<class... OtherTypeListT> bool operator != (const n_bounds_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的边界是否不相等。仅比较数值，不比较各维度的类型。返回值：若任一维度数值不同则返回 `true`，否则返回 `false`。 |
| `template<class ...OtherTypeListT> auto operator+ (const n_index_t<OtherTypeListT...> a_offset) const` | 要求：`a_other` 的秩与本实例相同。效果：构造一个 `n_bounds_t`，其每个维度的类型和边界值由各维度的边界加上 `a_offset` 中该维度的偏移量确定。返回值：`n_bounds[get<0>() + a_offset.get<0>()][get<1>() + a_offset.get<1>()][get<…>() + a_offset.get<…>()][get<row_dimension>() + a_offset.get<row_dimension>()]` |
| `template<int DimensionT> auto rightmost_dimensions() const` | 要求：`DimensionT >= 0` 且 `DimensionT <= rank`。效果：通过从本实例复制最右侧的 `DimensionT` 个值，构造一个较低秩的 `n_bounds_t`。返回值：`n_bounds[get<rank – DimensionT>()][get<rank + 1 – DimensionT>()][get<…>()][get<row_dimension>()]` |
| `template<class... OtherTypeListT> auto overlay_rightmost(const n_bounds_t<OtherTypeListT...> & a_other) const` | 要求：`a_other` 的秩 <= 本实例的秩。效果：构造 `n_bounds_t` 的副本，其中最右侧维度的值从 `a_other` 复制，即有效地将 `a_other` 覆盖在本实例的最右侧维度上。返回值：`n_bounds[get<0>()][get<1>()][get<…>()][get<rank-a_other::rank>()][a_other.get<0>()][a_other.get<…>()][a_other.get<a_other::row_dimension>()]` |

下表提供有关 `n_bounds_t` 友元函数的信息。

| 友元函数 | 说明 |
| --- | --- |
| `std::ostream& operator << (std::ostream& output_stream, const n_bounds_t & a_bounds_list)` | 效果：将 `a_bounds_list` 值的字符串表示形式追加到 `a_output_stream`。返回值：返回对 `a_output_stream` 的引用，以支持链式调用。 |

<!-- ==== PAGE 448 ==== -->


#### n_bounds_generator

简化 `n_bounds_t` 对象的创建。`#include <sdlt/n_bounds.h>`

**语法**

```cpp
template<typename... TypeListT>
class n_bounds_generator;

namespace {
    // Instance of generator object
    n_bounds_generator<> n_bounds;
}
```

**说明**

生成器对象提供递归构造的 `operator []` 重载，可接受 `bounds_t<LowerT, UpperT>` 值，从而一次一个维度地构建 `n_bounds_t<…>` 实例。其主要目的是支持与 C 多维数组定义类似的用法语法：

对比创建两个 `n_bounds_t` 实例：

```cpp
n_bounds_t<bounds_t<fixed<540>, fixed<1080>>,
           bounds_t<fixed<960>, fixed<1920>>> bounds1(bounds_t<540_fixed,1080_fixed>(),
        bounds_t<960_fixed, 1920_fixed>));
n_bounds_t<bounds_t<int, int>,
           bounds_t<int, int>> bounds2(bounds_t<int, int>(540,960),
        bounds_t<int, int>(960, 1920));
```

以及使用生成器对象和工厂函数创建等效实例：

```cpp
auto bounds1 = n_bounds[bounds(540_fixed, 1080_fixed)]
                       [bounds(960_fixed, 1920_fixed)];
auto bounds2 = n_bounds[bounds(540, 1080)]
                       [bounds(960, 1920)];
```

<!-- ==== PAGE 449 ==== -->


或者，也可以使用带 `n_index_t` 和 `n_extent_t` 生成器对象的 `operator()`：

```cpp
auto bounds1 = n_bounds(n_index[540_fixed][960_fixed],
                         n_extent[540_fixed][960_fixed]);
auto bounds2 = n_bounds(n_index[540][960],
                        n_extent[540][960]);
```

#### Class Hierarchy（类层次结构）

预期 `n_bounds_generator<…>` 不会直接用作数据成员或参数，而只使用其派生的 `n_bounds_t<...>`。生成器对象 `n_bounds` 可在任何期望 `n_bounds_t<…>` 的位置被自动向下转型。

下表提供 `n_bounds_generator` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的边界应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：列表中的类型为 `bounds_t<LowerT, UpperT>`。 |

下表提供有关 `n_bounds_generator` 中除继承自 `n_bounds_t` 之外所定义的成员类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef n_bounds_t<TypeListT...> value_type` | 任何链式 `[]` 运算符调用所产生的值的类型。 |

下表提供有关 `n_bounds_generator` 中除继承自 `n_bounds_t` 之外所定义的成员的信息。

| 成员 | 说明 |
| --- | --- |
| `n_bounds_generator()` | 要求：`TypeListT` 为空。效果：构造未指定任何边界的生成器。 |
| `n_bounds_generator(const n_bounds_generator &a_other)` | 效果：构造生成器，从 `a_other` 复制任何边界值。 |
| `template<typename LowerT, typename UpperT> auto operator [] (const bounds_t<LowerT, UpperT> & a_bounds) const` | 效果：构建带额外最右侧基于 `bounds_t<LowerT, UpperT>` 维度的 `n_bounds_generator<…>`。返回值：`n_bounds_generator<TypeListT..., bounds_t<LowerT, UpperT>>` |
| `template<class... IndexTypeListT, class... ExtentTypeListT> auto operator () (const n_index_t<IndexTypeListT...> & a_indices, const n_extent_t<ExtentTypeListT...> & a_extents) const` | 要求：`a_indices` 的秩与 `a_extents` 的秩相同，且 `TypeListT` 为空。效果：构建 `n_bounds_generator<…>`，其中 n 个下界由 `a_indices` 指定，n 个上界通过将 `a_extents` 加到 `a_indices` 计算得出。返回值：`n_bounds[bounds(a_indices.get<0>(), a_indices.get<0>() + a_extents.get<0>())][bounds(a_indices.get<1>(), a_indices.get<1>() + a_extents.get<1>())][bounds(a_indices.get<…>(), a_indices.get<…>() + a_extents.get<…>())][bounds(a_indices.get<row_dimension>(), a_indices.get<row_dimension>() + a_extents.get<row_dimension>())]` |

<!-- ==== PAGE 450 ==== -->


| 成员 | 说明 |
| --- | --- |
| `template<class... IndexTypeListT, class... ExtentTypeListT> auto operator () (const n_index_t<IndexTypeListT...> & a_indices, const n_extent_t<ExtentTypeListT...> & a_extents) const` | 要求：`a_indices` 的秩与 `a_extents` 的秩相同，且 `TypeListT` 为空。效果：构建 `n_bounds_generator<…>`，其中 n 个下界由 `a_indices` 指定，n 个上界通过将 `a_extents` 加到 `a_indices` 计算得出。返回值：`n_bounds[bounds(a_indices.get<0>(), a_indices.get<0>() + a_extents.get<0>())][bounds(a_indices.get<1>(), a_indices.get<1>() + a_extents.get<1>())][bounds(a_indices.get<…>(), a_indices.get<…>() + a_extents.get<…>())][bounds(a_indices.get<row_dimension>(), a_indices.get<row_dimension>() + a_extents.get<row_dimension>())]` |
| `value_type value() const` | 返回值：具有由生成器聚合的多维边界的正确类型和值的 `n_bounds_t<…>`。 |

#### bounds_d 模板函数

提供一种一致的方式来确定多维对象某个维度的边界。`#include <sdlt/n_extent.h>`

**语法**

```cpp
template<int DimensionT, typename ObjT>
auto bounds_d(const ObjT &a_obj)
```

**说明**

一致地确定多维对象某个维度的边界的方法。当只需要单个维度的 extent 时，可以避免提取完整的 `n_bounds_t<…>`。

| 模板参数 | 说明 |
| --- | --- |
| `int DimensionT` | 从最左侧维度开始的 0 基索引，指示要查询哪个 n 维度的边界。要求：`DimensionT >= 0` 且 `DimensionT < ObjT::rank`。 |
| `typename ObjT` | 要从中检索 extent 的 n 维对象的类型。要求：`ObjT` 为以下之一：`n_container<…>`、`n_bounds_t<…>`、`n_bounds_generator<…>`、`n_container<…>::accessor`。 |

<!-- ==== PAGE 451 ==== -->


| 模板参数 | 说明 |
| --- | --- |
| `typename ObjT` | 要从中检索 extent 的 n 维对象的类型。要求：`ObjT` 为以下之一：`n_container<…>::const_accessor`，或任何分段（sectioned）或平移（translated）的访问器。 |

**返回值**

返回与所请求的 `a_obj` 的 `DimensionT` 对应的、类型正确的 `bounds_t<LowerT, UpperT>`。

**示例：**

```cpp
template <typename VolumeT>
void foo(const VolumeT & a_volume)
{
    auto bounds_z = bounds_d<0>(volume);
    auto bounds_y = bounds_d<1>(volume);
    auto bounds_x = bounds_d<2>(volume);
    for(auto z : bounds_z)
        for(auto y : bounds_y)
            for(auto x : bounds_x) {
                // …
            }
}
```

### Accessors（访问器）

本节提供与 SIMD 数据布局模板（SDLT）的访问器（accessor）相关的信息。

#### soa1d_container::accessor 与 aos1d_container::accessor

轻量级对象，提供对 `soa1d_container` 或 `aos1d_container` 内部元素进行高效数组下标 `[]` 读取或写入访问。`#include <sdlt/soa1d_container.h>` 和 `#include <sdlt/aos1d_container.h>`

**语法**

```cpp
template <typename OffsetT> soa1d_container::accessor;
template <typename OffsetT> aos1d_container::accessor;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `typename OffsetT` | 将应用于每次 `operator[]` 调用的偏移量类型，由传入 `soa1d_container::access(offset)` / `aos1d_container::access(offset)`（用于构造访问器）的偏移量类型决定。 |

**说明**

accessor 提供 `[]` 运算符，返回表示容器内 Element 的代理对象（proxy object），该代理可以导出或导入 Primitive 的数据。可以使用偏移量重新访问，以创建新的 accessor，当访问其 `[0]` 位置时，实际访问的是与嵌入偏移量对应的索引。它很轻量，旨在按值传入函数或 lambda 闭包。使用 accessor 代替指针来访问逻辑数组数据。

<!-- ==== PAGE 452 ==== -->


| 成员 | 说明 |
| --- | --- |
| `accessor();` | 可默认构造（Default Constructible）。 |
| `accessor(const accessor &);` | 可复制构造（Copy Constructible）。 |
| `accessor & operator = (const accessor &);` | 可复制赋值（Copy Assignable）。 |
| `const int & get_size_d1() const;` | 返回值：容器中的元素数量。 |
| `auto operator [] (int index_d1) const` | 返回值：表示容器中 `index_d1` 处元素的代理 Element。 |
| `template<typename IndexT_D1> auto operator [] (const IndexT_D1 index_d1);` | 条件：`IndexT_D1` 是 SDLT 定义或生成的 Index 类型之一。返回值：表示容器中 `index_d1` 处元素的代理 Element。 |
| `auto reaccess(const int offset) const;` | 返回值：带基于整数的嵌入式索引偏移量的 accessor。 |
| `template<int IndexAlignmentT> auto reaccess(aligned_offset<IndexAlignmentT> offset) const;` | 返回值：带基于 `aligned_offset<IndexAlignmentT>` 的嵌入式索引偏移量的 accessor。 |
| `template<int fixed_offsetT> auto reaccess(fixed_offset<fixed_offsetT>) const;` | 返回值：带基于 `fixed_offset<OffsetT>` 的嵌入式索引偏移量的 accessor。 |

#### soa1d_container::const_accessor 与 aos1d_container::const_accessor

轻量级对象，提供对 `soa1d_container` 或 `aos1d_container` 内部元素进行高效数组下标 `[]` 读取访问。`#include <sdlt/soa1d_container.h>` 和 `#include <sdlt/aos1d_container.h>`

**语法**

```cpp
template <typename OffsetT> soa1d_container::const_accessor;
template <typename OffsetT> aos1d_container::const_accessor;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `typename OffsetT` | 将应用于每次 `operator[]` 调用的嵌入式偏移量类型。 |

**说明**

const_accessor 提供 `[]` 运算符，返回表示容器内 const Element 的代理对象，该代理可以导出 Primitive 的数据。可以使用偏移量重新访问，以创建新的 const_accessor，当访问其 `[0]` 位置时，实际访问的是与嵌入式偏移量对应的索引。它很轻量，旨在按值传入函数或 lambda 闭包。使用 const_accessor 代替 const 指针来访问逻辑数组数据。

<!-- ==== PAGE 453 ==== -->


| 成员 | 说明 |
| --- | --- |
| `const_accessor();` | 可默认构造。 |
| `const_accessor(const const_accessor &);` | 可复制构造。 |
| `const_accessor & operator = (const const_accessor &);` | 可复制赋值。 |
| `const int & get_size_d1() const;` | 返回值：容器中的元素数量。 |
| `auto operator [] (int index_d1) const` | 返回值：表示容器中 `index_d1` 处元素的代理 ConstElement。 |
| `template<typename IndexT_D1> auto operator [] (const IndexT_D1 index_d1);` | 条件：`IndexT_D1` 是 SDLT 定义或生成的 Index 类型之一。返回值：表示容器中 `index_d1` 处元素的代理 ConstElement。 |
| `auto reaccess(const int offset) const;` | 返回值：带基于整数的嵌入式索引偏移量的 const_accessor。 |
| `template<int IndexAlignmentT> auto reaccess(aligned_offset<IndexAlignmentT> offset) const;` | 返回值：带基于 `aligned_offset<IndexAlignmentT>` 的嵌入式索引偏移量的 const_accessor。 |
| `template<int fixed_offsetT> auto reaccess(fixed_offset<fixed_offsetT>) const;` | 返回值：带基于 `fixed_offset<OffsetT>` 的嵌入式索引偏移量的 const_accessor。 |

#### Accessor Concept（访问器概念）

通过 `n_container::access()` 和 `n_container::const_access()` 获得的 Accessor 和 const_accessor 对象提供对 `n_container` 内部单元进行读取或写入的访问。

**语法**

以下方法返回满足访问器概念要求的对象。

```cpp
auto n_container::access();
auto n_container::const_access();
auto accessor_concept::section(n_bounds_t<…>);
auto accessor_concept::translated_to(n_index_t<…>);
auto accessor_concept::translated_to_zero();
```

**说明**

访问器对象提供对 n 维容器单个单元的读/写访问。传递给一系列数组下标运算符调用的索引值将产生一个代理概念（proxy concept），它可以导入或导出容器中相应单元的基本类型数据。

```cpp
auto image = make_n_container<MyStruct, layout::soa>(n_extent[128][256]);
auto acc = image.access();
MyStruct in_value(100.0f, 200.0f, 300.0f);
```

<!-- ==== PAGE 454 ==== -->


```cpp
acc[64][128] = in_value;
MyStruct out_value = acc[64][128];
assert(out_value == in_value);
```

访问器还知道其有效迭代空间，可以使用模板函数 `bounds_d<int DimensionT>(accessor)` 查询。

```cpp
assert(bounds_d<0>(acc) == bounds(0_fixed,128));
assert(bounds_d<1>(acc) == bounds(0_fixed,256));
```

如果访问器嵌入了平移（translation），则其索引空间可能非零，`bounds_d` 将反映任何此类平移。

```cpp
auto shifted_acc = acc.translated_to(n_index[1000][2000]);
assert(bounds_d<0>(shifted_acc) == bounds(1000,1128));
assert(bounds_d<1>(shifted_acc) == bounds(2000,2256));
```

这在让较小尺寸的容器参与更大索引空间一部分的计算时很有用，可简化编程，因为可以使用相同的索引变量，而访问器负责应用必要的平移。访问器可以表示原始 extent 上的子区域（subsection），`bounds_d` 将标识该访问器的有效迭代空间。

```cpp
auto subsection_acc = a.section(n_bounds[bounds(64,96)][bounds(128,160)]);
assert(bounds_d<0>(subsection_acc) == bounds(64, 96));
assert(bounds_d<1>(subsection_acc) == bounds(128, 160);
```

让子区域平移回迭代空间从 0 开始也可能很有用。为提高效率，提供了 `translated_to_zero()` 方法，用于创建平移回零的访问器。

```cpp
auto zb_sub_acc = a.section( n_bounds[bounds(64, 96)][bounds(128, 160)] ).translated_to_zero();
assert(bounds_d<0>(zb_sub_acc) == bounds(0, 32));
assert(bounds_d<1>(zb_sub_acc) == bounds(0, 32));
```

如果应用于访问器的数组下标调用次数少于其秩，则结果是较低秩的另一个访问器。这对于获取适合传给期望较低秩访问器的代码的访问器很有用。例如，通过数组下标仅指定一个索引，从 4 维容器获取 3 维访问器。其效果是将该维度的索引值嵌入访问器内部。当最后一个维度被切片（sliced）时，结果是容器内单元的代理对象，对应于切片访问器内部嵌入的索引值。

```cpp
auto image4d = make_n_container<MyStruct, layout::soa>(n_extent[10][20][128][256]);
MyStruct in_value(100.0f, 200.0f, 300.0f);
auto acc4d = image4d.access();
auto acc3d = acc4d[5];
auto acc2d = acc3d[10];
auto acc1d = acc2d[64];
acc1d[128] = in_value;
MyStruct out_value = acc4d[5][10][64][128];
assert(out_value == in_value);
```

下表提供有关访问器概念要求的信息。

| 伪签名（Pseudo-Signature） | 说明 |
| --- | --- |
| `typedef PrimitiveT primitive_type;` | 容器单元内的数据类型。 |
| `static constexpr int rank;` | 访问器的自由维度（free dimension）数量。 |

<!-- ==== PAGE 455 ==== -->


| 伪签名 | 说明 |
| --- | --- |
| `accessor_concept(const accessor_concept &a_other)` | 效果：构造另一个类型完全相同的访问器的副本。 |
| `template<typename IndexT> element_concept operator[] (const IndexT a_index) const` | 要求：`rank == 1` 且 `IndexT` 为以下之一：`int`、`aligned<AlignmentT>`、`fixed<NumberT>`、`linear_index` 或 `simd_index<LaneCountT>`。效果：当只剩 1 个自由维度时，`operator[]` 将构造 element_concept，它是容器内单元的代理。如果此访问器是通过 `const_access()` 获得的，则代理将提供对单元数据的只读接口。返回值：容器内单元的代理对象，对应于 `a_index` 标识的位置以及其它维度任何嵌入的索引值。 |
| `template<typename IndexT> accessor_concept operator[] (const IndexT a_index) const` | 要求：`rank > 1` 且 `IndexT` 为以下之一：`int`、`aligned<AlignmentT>`、`fixed<NumberT>`、`linear_index` 或 `simd_index<LaneCountT>`。效果：当剩余 2 个或更多自由维度时，`operator[]` 将构造另一个较低秩的 accessor_concept，将 `a_index` 嵌入其中，从而有效地固定该维度的索引值，用于通过返回的 accessor_concept 进行的任何访问。返回值：较低秩的 accessor_concept（自由维度少一个）。 |
| `template<int DimensionT> auto bounds_d() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：使用 `DimensionT` 作为从最左侧维度开始的 0 基索引，确定自由维度的边界。返回值：`DimensionT` 的 bounds_t。 |
| `auto bounds_dXX() const`，其中 XX 为 0-19 | 要求：`XX >= 0` 且 `XX < rank` 且 `XX < 20`。效果：非模板方法，使用 XX 作为从最左侧维度开始的 0 基索引，确定自由维度的边界。返回值：XX 维度的 bounds_t。 |
| `template<int DimensionT> auto extent_d() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：使用 `DimensionT` 作为从最左侧维度开始的 0 基索引，确定自由维度的 extent。返回值：`DimensionT` 的 extent。 |
| `auto extent_dXX() const`，其中 XX 为 0-19 | 要求：`XX >= 0` 且 `XX < rank` 且 `XX < 20`。效果：非模板方法，使用 XX 作为从最左侧维度开始的 0 基索引，确定自由维度的 extent。返回值：XX 维度的 extent。 |

<!-- ==== PAGE 456 ==== -->


| 伪签名 | 说明 |
| --- | --- |
| `template<typename ...IndexListT> accessor_concept translated_to(n_index_t<IndexListT...> a_n_index) const` | 要求：`a_n_index` 与访问器具有相同的秩。效果：构造带嵌入式平移的 accessor_concept，使得访问 `a_n_index` 将对应回当前的下界。一种简单的理解方式是：当前迭代空间被平移至 `a_n_index` 空间。返回值：extent 相同、但下界从提供的 `a_n_index` 开始的 accessor_concept。 |
| `template<typename ...IndexListT> accessor_concept translated_to_zero() const` | 效果：构造带嵌入式平移的 accessor_concept，使得对所有维度访问 `[0]` 索引将对应回当前的下界。一种简单的理解方式是：当前迭代空间对所有自由维度被平移至 `[0]`。返回值：extent 相同、但下界从 `[0]…[0]` 开始的 accessor_concept。 |
| `template<typename ...BoundsTypeListT> auto section(const n_bounds_t<BoundsTypeListT...> &a_n_bounds) const` | 要求：`a_n_bounds` 与访问器具有相同的秩，且 `a_n_bounds` 被访问器当前的边界所包含。效果：使用提供的 `a_n_bounds` 表示其有效迭代空间来构造 accessor_concept。由于 `a_n_bounds` 必须包含在现有边界内，实际上我们是在容器的某个区域上创建访问器。一种简单的理解方式是：当前边界被限制为 `a_n_bounds`。注意：对返回值链接调用 `translated_to_zero()` 可能很有用。返回值：边界设置为所提供 `a_n_bounds` 的 accessor_concept。 |

#### Proxy Objects（代理对象）

访问器无法返回对 Primitive 的引用，因为其内存布局是抽象的。相反，返回一个代理（Proxy）对象。该代理支持向容器导入数据或从容器导出数据。代理对象的实际类型是实现细节，但它们都支持相同的公共接口，我们将对此进行说明。

每个 accessor 的 `[index]` 运算符返回一个 Proxy 对象。

<!-- ==== PAGE 457 ==== -->


每个 const_accessor 的 `[index]` 运算符返回一个 ConstProxy 对象。

代理对象提供数据成员接口（Data Member Interface）：对于它们所代表的 value_type 的每个数据成员，都定义了一个成员访问方法，返回仅代表该数据成员的新 Proxy 或 ConstProxy。用户可以深入复杂的数据结构，获得代表其确切需要的数据成员的 Proxy，而不必导入和导出整个 Primitive 值。

如果底层 value_type 支持以下运算符，代理对象还会重载这些运算符：`==, !=, <, >, <=, >=, +, -, *, /, %, &&, ||, &, |, ^, ~, *, +, -, !, +=, -=, *=, /=, %=, >>=, <<=, &=, |=, ^=, ++, --`

#### Proxy（代理）

Proxy 对象提供对容器中某个元素的特定 Primitive、Primitive 数据成员或 Primitive 内嵌套数据成员的访问。

**说明**

accessor `[index]` 或 Proxy 对象的数据成员接口返回 Proxy 对象。该 Proxy 对象表示容器中某个元素的 Primitive、Primitive 数据成员或 Primitive 内的嵌套数据成员。Proxy 对象具有以下特性：

- 可以从 Proxy 导出或导入 value_type。
- 转换运算符用于导出 value_type。
- 或者，可以将 Proxy 传给函数 `unproxy` 以导出 value_type。
- 赋值运算符 `=` 用于将 value_type 导入 Proxy。
- 如果底层 value_type 支持以下运算符，则重载这些运算符：`==, !=, <, >, <=, >=, +, -, *, /, %, &&, ||, &, |, ^, ~, *, +, -, !, +=, -=, *=, /=, %=, >>=, <<=, &=, |=, ^=, ++, --`
- 调用运算符时会发生以下情况：
  - 导出 value_type
  - 将运算符应用于导出的值
  - 如果运算符是赋值，则将结果导入回 Member，并返回代理
  - 否则返回结果
- 数据成员接口（Data Member Interface）。
  - 对于 value_type 的每个数据成员
    - 定义了一个成员访问方法，返回仅代表该成员的 Member 代理。

| 成员类型 | 说明 |
| --- | --- |
| `typedef implementation-defined value_type` | Proxy 所表示的数据的类型。 |

| 成员 | 说明 |
| --- | --- |
| `operator value_type const () const;` | 返回值：导出 Proxy 值的副本。注意：常量返回值可防止对结构体进行右值（rvalue）赋值，对期望可修改引用的代码提供一定保护。 |
| `const value_type & operator = (const value_type &a_value);` | 将 `a_value` 导入容器中 Proxy 所表示的位置。返回值：返回传入的同一个常量 value_type。注意：此行为不同于返回 `*this` 的传统赋值运算符。选择这种方式是为了实现赋值运算符的高效链式调用，而不是返回需要导出刚导入值的 Proxy。 |

<!-- ==== PAGE 458 ==== -->


| 成员 | 说明 |
| --- | --- |
| `Proxy & operator = (const Proxy &other);` | 从另一个 Proxy 导出值并导入。返回值：返回对此 Proxy 对象的引用。 |
| `auto name_of_values_data_member_1() const;` | 返回值：表示 value_type 第 1 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 1 个数据成员的名称。 |
| `auto name_of_values_data_member_2() const;` | 返回值：表示 value_type 第 2 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 2 个数据成员的名称。 |
| `auto name_of_values_data_member_...() const;` | 返回值：表示 value_type 第 … 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 … 个数据成员的名称。 |
| `auto name_of_values_data_member_N() const;` | 返回值：表示 value_type 第 N 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 N 个数据成员的名称。 |

#### ConstProxy（常量代理）

ConstProxy 对象提供对容器中某个元素的特定常量 Primitive、常量 Primitive 数据成员或 Primitive 内嵌套常量数据成员的访问。

**说明**

const_accessor `[index]` 或 ConstProxy 对象的数据成员接口返回 ConstProxy 对象。该 ConstProxy 对象表示容器中某个元素的常量 Primitive、常量 Primitive 数据成员或 Primitive 内的嵌套常量数据成员。ConstProxy 对象具有以下特性：

- 可以从 ConstProxy 导出或导入 value_type。
- 转换运算符用于导出 value_type。
- 或者，可以将 ConstProxy 传给函数 `unproxy` 以导出 value_type。
- 如果底层 value_type 支持以下运算符，则重载这些运算符：`==, !=, <, >, <=, >=, +, -, *, /, %, &&, ||, &, |, ^, ~, *, +, -, !`
- 调用运算符时会发生以下情况：
  - 导出 value_type
  - 将运算符应用于导出的值
  - 返回结果
- 数据成员接口（Data Member Interface）。

<!-- ==== PAGE 459 ==== -->


- 对于 value_type 的每个数据成员
  - 定义了一个成员访问方法，返回仅代表该成员的 Member ConstProxy。

| 成员类型 | 说明 |
| --- | --- |
| `typedef implementation-defined value_type` | ConstProxy 所表示的数据的类型。 |

| 成员 | 说明 |
| --- | --- |
| `operator value_type const () const;` | 返回值：导出 ConstProxy 值的副本。注意：常量返回值可防止对结构体进行右值赋值，对期望可修改引用的代码提供一定保护。 |
| `auto name_of_values_data_member_1() const;` | 返回值：表示 value_type 第 1 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 1 个数据成员的名称。 |
| `auto name_of_values_data_member_2() const;` | 返回值：表示 value_type 第 2 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 2 个数据成员的名称。 |
| `auto name_of_values_data_member_...() const;` | 返回值：表示 value_type 第 … 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 … 个数据成员的名称。 |
| `auto name_of_values_data_member_N() const;` | 返回值：表示 value_type 第 N 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 N 个数据成员的名称。 |

### Number Representation（数值表示）

指定容器的 extent、内部位置或边界时，数值可以用三种不同的方式表示：fixed（固定）、aligned（对齐）和 int。fixed 最精确，int 最不精确。建议尽可能使用精确的指定方式。编译器获得的信息越多，越有可能进行更好的优化。

#### Fixed（固定值）

表示在编译时指定数值的数值常量。

```cpp
template <int NumberT> class fixed;
```

如果应用于 SIMD 循环内索引值的偏移量在编译时已知，编译器就可以利用该信息。例如，为保持对齐访问，如果访问底层数据布局时的边界是固定的且已知对齐。当多个访问发生在彼此附近时，编译器将有机会检测哪些访问发生在相同的缓存行中，并可能避免重复预取同一缓存行。此外，如果迭代空间的起点在编译时已知，且是 SIMD 通道数（lane count）的倍数，编译器可以跳过生成剥离循环（peel loop）。只要可能，应优先使用 fixed 值，而不是 aligned 值或任意整数值。

<!-- ==== PAGE 460 ==== -->


虽然 `std::integral_constant<int>` 提供相同的功能，但该库定义了自有类型，以提供重载运算符，并避免与其它代码与 `std::integral_constant<int>` 的交互发生冲突。

下表提供有关 fixed 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `int NumberT` | fixed 将表示的数值。 |

下表提供有关 fixed 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int value = NumberT` | 编译时已知的数值。 |
| `constexpr operator value_type() const` | 返回值：该数值。 |
| `constexpr value_type operator()() const;` | 返回值：该数值。 |

为类型 `sdlt::fixed<>` 定义了常量表达式算术运算符 `+`、`-`（一元和二元）、`*` 和 `/`，并将在编译时求值。

后缀 `_fixed` 是 C++11 用户自定义字面量（user-defined literal）。例如，`1080_fixed` 等价于 `fixed<1080>`。请比较下面两个示例的可读性。

```cpp
foo3d(fixed<1080>(), fixed<1920>());
```

与

```cpp
foo3d(1080_fixed, 1920_fixed);
```

注意：本说明不适用于 SYCL。`sdlt::fixed<NumberT>` 类型取代了 SDLT v1 中已弃用的 `sdlt::fixed_offset<OffsetT>` 类型。强烈建议使用 `sdlt::fixed<NumberT>`。不过，在此版本中提供了模板别名，将 `sdlt::fixed_offset<OffsetT>` 映射到 `sdlt::fixed<NumberT>`。

#### Aligned（对齐值）

表示在编译时已知为某个 IndexAlignment 的倍数的整数值。

```cpp
template <int IndexAlignmentT> class aligned;
```

如果您能告诉编译器，您知道某个整数将是已知值的倍数，那么当与 SIMD 循环内的循环索引结合时，编译器就可以利用该信息，在访问底层数据布局时保持对齐访问。

在内部，整数值转换为块计数（block count），其中：

```
block_count = value/IndexAlignmentT;
```

重载的数学运算随后可以根据需要使用该对齐的块计数。`value()` 表示为 `AlignmentT*block_count`，使编译器能够证明 `value()` 是 `AlignmentT` 的倍数，从而可以利用对齐优化。

下表提供有关 aligned 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `int IndexAlignmentT` | 用户声明该数字是其中倍数的对齐值。`IndexAlignmentT` 必须是 2 的幂。 |

<!-- ==== PAGE 461 ==== -->


下表提供有关 aligned 中定义为成员的类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef int value_type` | 数值的类型。 |
| `typedef int block_type` | block_count 的类型。 |

下表提供有关 aligned 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static const int index_alignment` | `IndexAlignmentT` 的值。 |
| `aligned()` | 构造空（未初始化）对象。 |
| `explicit aligned(value_type)` | 构造时计算 `block_count = a_value / IndexAlignmentT`。 |
| `aligned(const aligned& a_other)` | 构造时从 `a_other` 复制 block_count。`a_other` 必须具有相同的 `IndexAlignmentT`。 |
| `template<int OtherAlignment> explicit aligned(const aligned& other)` | 构造时通过避免计算 `other.value()` 来优化 block_count 的计算。必须满足 `a_other` 的 `IndexAlignmentT < IndexAlignmentT` 且 `other.value()` 是 `IndexAlignmentT` 的倍数。 |
| `template<int OtherAlignment> aligned(const aligned& other)` | 构造时用乘法代替除法计算 block_count。必须满足 `a_other` 的 `IndexAlignmentT > IndexAlignmentT`。 |
| `static aligned from_block_count(block_type block_count)` | 直接使用提供的 block_count 创建 aligned 实例，避免任何数学运算。 |
| `value_type value() const` | 计算 aligned 所表示的值。返回值：`aligned_block_count()*IndexAlignmentT` |
| `operator value_type()` | 转换为 int。返回值：`value()` |
| `block_type aligned_block_count() const` | 转换为 int。返回值：块计数。 |

aligned 类型支持以下运算。

| 运算 | 说明 |
| --- | --- |
| `operator *(int)`，可交换（commutative） | 缩放值。返回值：`aligned<IndexAlignmentT>` |
| `operator *(fixed<V>)`，可交换 | 将 IndexAlignment 缩放 2^M，将值缩放 K。必须满足 `V = 2^M*K`（V 是 2 的幂的倍数）。返回值：`aligned<IndexAlignmentT*(2^M)>` |
| `operator *(aligned<OtherAl>)` | 将 IndexAlignment 缩放 OtherAl，将 block_count 缩放参数。返回值：`aligned<IndexAlignmentT*OtherAl>` |
| `int operator/(fixed<IndexAlignmentT>)` | 返回值：`aligned_block_count()` |
| `int operator/(fixed<-IndexAlignmentT>)` | 返回值：`-aligned_block_count()` |
| `int operator/(fixed<V>)` | 必须满足 `abs(V) > IndexAlignmentT && IndexAlignmentT%V == 0`。返回值：`aligned_block_count()/(V/IndexAlignmentT)` |
| `int operator/(fixed<V>)` | 必须满足 `abs(V) < IndexAlignmentT && V % IndexAlignmentT == 0`。返回值：`aligned_block_count()*(IndexAlignmentT/V)` |

<!-- ==== PAGE 462 ==== -->


| 运算 | 说明 |
| --- | --- |
| `aligned operator -()` | 返回值：取负值后的同类型 aligned。 |
| `aligned operator -(const aligned &) const` | 返回值：差值对应的同类型 aligned。 |
| `template<int OtherAl> aligned<?> operator -(const aligned<OtherAl>&) const` | 与其它对齐值的差。行为与返回的对齐类型取决于操作数对齐值之间的关系。返回值：按传入对齐值的较小者表示差值。 |
| `template<int V> aligned<?> operator -(const fixed<V> &) const` | 与固定值的差。行为与返回的对齐类型取决于 `aligned<>` 操作数的对齐值与 V 的值之间的关系。返回值：调整后的差值 aligned 值。 |
| `aligned operator +(const aligned &) const` | 返回值：和值对应的同类型 aligned。 |
| `template<int OtherAl> aligned<?> operator +(const aligned<OtherAl>&) const` | 与其它对齐值的和。行为与返回的对齐类型取决于操作数对齐值之间的关系。返回值：按传入对齐值的较小者表示和值。 |
| `template<int V> aligned<?> operator +(const fixed<V> &) const` | 与固定值的和。行为与返回的对齐类型取决于 `aligned<>` 操作数的对齐值与 V 的值之间的关系。返回值：调整后的和值 aligned 值。 |

<!-- ==== PAGE 463 ==== -->


| 运算 | 说明 |
| --- | --- |
| `template<int OtherAl> aligned operator +=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则递增 aligned 对象的值。返回值：带递增值的 aligned。 |
| `template<int OtherAl> aligned operator -=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则递减 aligned 对象的值。返回值：带递减值的同类型 aligned。 |
| `template<int OtherAl> aligned operator *=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则乘以 aligned 对象的值。返回值：带相乘结果的同类型 aligned。 |
| `template<int OtherAl> aligned operator /=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则除以 aligned 对象的值。返回值：带相除结果的同类型 aligned。 |

注意：本说明不适用于 SYCL。`sdlt::aligned<>` 类型取代了 SDLT v1 中已弃用的 `sdlt::aligned_offset<>` 类型。强烈建议使用 `sdlt::aligned<>`，不过在此版本中提供了模板别名，将 `sdlt::aligned_offset<>` 映射到 `sdlt::aligned<>`。

#### int

表示任意整数值。在支持 `fixed<>` 和 `aligned<>` 值的接口中，也可以使用普通的整数值。它在三者中提供的信息最少，因此对编译器优化的帮助也最少。

#### aligned_offset（对齐偏移）

表示基于整数的偏移量，其值是编译时指定的某个 IndexAlignment 的倍数。`#include <sdlt/aligned_offset.h>`

**语法**

```cpp
template<int IndexAlignmentT>
class aligned_offset;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `int IndexAlignmentT` | 用户声明偏移量所具有的索引对齐值。 |

**说明**

aligned_offset 是一个已弃用的功能。

如果我们能告诉编译器，我们知道某个偏移量将是已知值的倍数，那么当与 SIMD 循环内的循环索引结合时，编译器就可以利用该信息，在访问底层数据布局时保持对齐访问。

在内部，偏移量值转换为块计数。

```
Block Count = offsetValue/IndexAlignmentT;
```

<!-- ==== PAGE 464 ==== -->


索引随后可以根据需要使用该对齐的块计数。

| 成员 | 说明 |
| --- | --- |
| `static const int IndexAlignment = IndexAlignmentT;` | 偏移量是其倍数的对齐值。 |
| `explicit aligned_offset(const int offset)` | 基于偏移量构造实例。 |
| `static aligned_offset from_block_count(int aligned_block_count);` | 返回值：基于 aligned_block_count 的实例，其中偏移量值 = `IndexAlignment*aligned_block_count`。 |
| `int aligned_block_count() const;` | 返回值：表示偏移量值所需的 IndexAlignment 块的数量。 |
| `int value() const;` | 返回值：偏移量值。 |

#### fixed_offset（固定偏移）

表示基于整数的偏移量，其值在编译时指定。`#include <sdlt/fixed_offset.h>`

**语法**

```cpp
template <int OffsetT> fixed_offset;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `int OffsetT` | fixed_offset 将表示的值。 |

**说明**

fixed_offset 是一个已弃用的功能。

如果我们能在编译时告诉编译器某个偏移量，那么当与 SIMD 循环内的循环索引结合时，编译器就可以利用该信息，在访问底层数据布局时保持对齐访问（如果该偏移量是对齐的）。当多个访问发生在彼此附近时，编译器将有机会检测哪些访问发生在相同的缓存行中，并可能避免重复预取同一缓存行。只要可能，应优先使用 fixed_offset，而不是 aligned_offset 或基于整数的偏移量。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int value = OffsetT` | 编译时已知的偏移量值。 |

<!-- ==== PAGE 465 ==== -->


### Indexes（索引）

`soa1d_container` 和 `aos1d_container` 的访问器 `[]` 运算符可以接受基于整数的循环索引。但是，如果对该循环索引应用了任何修改，则其在传递给 `[]` 运算符之前被处理时，该索引是循环索引这一事实可能会被编译器丢失。

为避免这种情况，SDLT 提供了一些类来包装循环索引，这些类可捕获偏移量的多次加法或减法（请参阅「Offsets（偏移量）」一节）。生成的索引可以传给 `[]`，并保留原始循环索引，同时跟踪要应用于底层数据布局的、带偏移量的任何算术运算。

基于模板（stencil）的算法在数据访问期间通常需要应用偏移量。

对于常规线性循环，请使用 `linear_index` 包装循环索引。

#### linear_index（线性索引）

包装在迭代空间中线性迭代的基于整数的循环索引。`#include <sdlt/linear_index.h>`

**语法**

```cpp
class linear_index;
```

**说明**

在线性循环内部，将循环索引包装为 `linear_index`，以允许添加或减去偏移量。

| 成员 | 说明 |
| --- | --- |
| `explicit linear_index(int an_index);` | 从循环索引构造实例。 |
| `int value() const;` | 返回原始循环索引。 |

#### n_index_t

可变参数模板类 `n_index_t` 描述 N 维容器内的位置。具体而言，即维度数量以及每个维度的索引值。

**语法**

```cpp
template<typename... TypeListT>
class n_index_t
```

**说明**

`n_index_t` 将 n 维空间内的位置表示为每个维度的索引值序列。每个维度的索引可以由不同类型的值表示。这种灵活性使得同一个接口既可以用于声明索引在编译时完全已知（使用 `fixed<int NumberT>`）的 `n_index_t`，也可以用于仅在运行时才知道（使用 `int`）的 `n_index_t`，或者仅在运行时才知道但保证是对齐（`aligned<int Alignment>`）的倍数的 `n_index_t`。有关更多详细信息，请参阅「Number Representation（数值表示）」一节。

此类的对象可用于标识容器中的单元、描述 `n_bounds()` 的包含式下界、以及访问器 `translated_to()` 的 n 维位置。

下表提供有关 `n_index_t` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的索引应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：类型必须为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

<!-- ==== PAGE 466 ==== -->


下表提供有关 `n_index_t` 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int rank;` | 维度数量。 |
| `static constexpr int row_dimension = rank-1;` | 最后一个维度（行，row）的索引。 |
| `n_index_t()` | 默认构造函数。对 extent 类型使用默认值。要求：`TypeListT` 中的每个类型都可默认构造。效果：构造 `n_index_t`，使用 `TypeListT` 中每个类型的默认值作为维度大小。一般而言，只有当每个类型都是 `fixed<NumberT>` 时才会被正确初始化。 |
| `n_index_t(const n_extent_t &a_other)` | 复制构造函数。效果：构造 `n_index_t`，从 `a_other` 复制每个维度的索引值。 |
| `explicit n_index_t(const TypeListT & … a_values)` | 返回值：以原生类型返回最后一个 extent。效果：构造 `n_index_t`，使用作为参数传入的 `a_values` 列表中对应的值初始化每个维度。使用时，`a_values` 是一个以逗号分隔的值列表，其长度和类型由 `TypeListT` 定义。 |
| `template<int DimensionT> auto get() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：确定 `DimensionT` 的索引值。返回值：以 `DimensionT` 在 0 基 `TypeListT` 中的位置所声明的类型，返回指定 `DimensionT` 的索引值。 |
| `n_index_t operator +() const` | 效果：确定每个维度索引的正一元值，实际上不执行任何操作。返回值：当前实例的副本。 |
| `auto operator -() const` | 效果：确定每个维度索引的负一元值。返回值：`n_index[-get<0>()][-get<1>()][-get<…>()][-get<row_dimension>()]` |
| `template<class... OtherTypeListT> auto operator +(const n_index_t<OtherTypeListT...> & a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：构建 `n_index_t`，其值为每个维度的索引值与 `a_other` 对应值相加的结果。 |


<!-- ==== PAGE 467 ==== -->


| 成员 | 描述 |
| ---- | ---- |
| template\<class... OtherTypeListT\> auto operator -(const n_index_t\<OtherTypeListT...\> &a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：构造一个 n_index_t，其每个维度的索引值为本实例各维度索引值减去 a_other 对应维度索引值的结果。<br>返回：n_index[get\<0\>() - a_other.get\<0\>()][get\<1\>() - a_other.get\<1\>()][get\<…\>() - a_other.get\<…\>()][get\<row_dimension\>() - a_other.get\<row_dimension\>()] |
| template\<class... OtherTypeListT\> bool operator == (const n_index_t\<OtherTypeListT...\> a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：逐维度比较索引是否相等。仅比较数值，不比较各维度的类型。<br>返回：若所有维度数值相等则为 true，否则为 false。 |
| template\<class... OtherTypeListT\> bool operator != (const n_index_t\<OtherTypeListT...\> a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：逐维度比较索引是否不相等。仅比较数值，不比较各维度的类型。<br>返回：若任一维度数值不同则为 true，否则为 false。 |
| template\<int DimensionT\> auto rightmost_dimensions() const | 要求：DimensionT >= 0 且 DimensionT <= rank。<br>作用：通过从本实例拷贝最右侧的 DimensionT 个值，构造一个秩更低的 n_index_t。<br>返回：n_index[get\<rank - DimensionT\>()][get\<rank + 1 - DimensionT\>()][get\<…\>()][get\<row_dimension\>()] |

<!-- ==== PAGE 468 ==== -->


| 成员 | 描述 |
| ---- | ---- |
| template\<class... OtherTypeListT\> auto overlay_rightmost(const n_index_t\<OtherTypeListT...\> &a_other) const | 要求：a_other 的秩 <= 本实例的秩。<br>作用：构造 n_index_t 的副本，其中最右侧维度的值从 a_other 拷贝，实际上是将 a_other 覆盖（overlay）在本实例最右侧的维度之上。<br>返回：n_index[get\<0\>()][get\<1\>()][get\<…\>()][get\<rank-a_other::rank\>()][a_other.get\<0\>()][a_other.get\<…\>()][a_other.get\<a_other::row_dimension\>()] |

下表提供 n_index_t 友元函数（friend functions）的信息：

| 友元函数 | 描述 |
| ---- | ---- |
| std::ostream& operator << (std::ostream& output_stream, const n_index_t &a_indices) | 作用：将 a_indices 值的字符串表示追加到 output_stream。<br>返回：对 output_stream 的引用，以支持链式调用。 |

## n_index_generator

为了更简单地创建 n_index_t 对象，提供了生成器对象（generator object）n_index。

**语法**

```cpp
template<typename... TypeListT>
class n_index_generator;
namespace { 
    // 生成器对象实例
    n_index_generator<> n_index; 
}
```

**描述**

生成器对象为 fixed\<\>、aligned\<\> 和整数值提供递归构造的运算符 []，允许一次一个维度地构建 n_index_t\<…\> 实例。其主要目的是提供一种与 C 语言多维数组定义类似的用法语法。

比较以下示例：实例化三个 n_index_t 实例，并使用生成器对象实例化等价的实例。

```cpp
n_index_t<int, int> idx1(row, col);
n_index_t<int, aligned<16>> idx2(row, aligned<16>(col));
n_index_t<fixed<540>, fixed<960>> idx3(540_fixed, 960_fixed);
```

```cpp
auto idx1 = n_index[row][col];
auto idx2 = n_index[row][aligned<16>(col)];
auto idx3 = n_index[540_fixed][960_fixed];
```

<!-- ==== PAGE 469 ==== -->


### 类层次（Class Hierarchy）

预期 n_index_generator\<…\> 不直接用作数据成员或参数，而是只使用其派生类 n_index_t\<...\>。生成器对象 n_index 可以在任何期望 n_index_t\<…\> 的地方自动向下转换。

下表提供 n_index_generator 的模板参数：

| 模板参数 | 描述 |
| ---- | ---- |
| typename... TypeListT | 以逗号分隔的类型列表，其中提供的类型数量控制生成器当前表示的维度数。列表中的每个类型标识对应维度尺寸的表示方式。维度顺序与 C++ 声明多维数组时下标的顺序相同——从左到右。<br>要求：类型为 int、fixed\<NumberT\> 或 aligned\<AlignmentT\>。 |

下表提供 n_index_generator 中定义为成员类型（除继承自 n_index_t 的成员外）的信息：

| 成员类型 | 描述 |
| ---- | ---- |
| typedef n_index_t\<TypeListT...\> value_type | 任何链式 [] 运算符调用所生成的值的类型。 |

下表提供 n_index_generator 的成员（除继承自 n_index_t 的成员外）信息：

| 成员 | 描述 |
| ---- | ---- |
| n_index_generator() | 要求：TypeListT 为空。<br>作用：构造未指定任何索引的生成器。 |
| n_index_generator(const n_index_generator &a_other) | 作用：构造生成器，从 a_other 拷贝任何索引值。 |
| n_index_generator\<TypeListT..., int\> operator [] (int a_index) const | 要求：a_size >= 0。<br>返回：带有附加最右侧整数索引的 n_index_generator\<…\>。 |
| n_index_generator\<TypeListT..., fixed\<NumberT\>\> operator [] (fixed\<NumberT\> a_index) const | 要求：a_size >= 0。<br>返回：带有附加最右侧 fixed\<NumberT\> 索引的 n_index_generator\<…\>。 |
| n_index_generator\<TypeListT..., aligned\<AlignmentT\>\> operator [] (aligned\<AlignmentT\> a_index) | 要求：a_size >= 0。<br>返回：带有附加最右侧 aligned\<AlignmentT\> 索引的 n_index_generator\<…\>。 |
| value_type value() const | 返回：具有生成器聚合的多维尺寸（extents）的正确类型和值的 n_extent_t\<…\>。 |

<!-- ==== PAGE 470 ==== -->


### index_d 模板函数

**语法**

```cpp
template<int DimensionT, typename ObjT>
auto index_d(const ObjT &a_obj)
```

**描述**

该模板函数提供了一种确定多维对象某维度索引的一致方法。当只需要单个维度的尺寸（extent）时，它可以避免提取整个 n_index_t\<…\>。

| 模板参数 | 描述 |
| ---- | ---- |
| int DimensionT | 从最左侧维度开始的 0 基索引，指示要查询哪个 n 维度的索引。<br>要求：DimensionT >= 0 且 DimensionT < ObjT::rank |
| typename ObjT | 要从中获取尺寸的 n 维对象的类型。<br>要求：ObjT 是以下之一：n_index_t\<…\>、n_index_generator\<…\> |

**返回**

与请求的 a_obj 的 DimensionT 维度对应的、类型正确的索引。

**示例**

```cpp
template <typename IndicesT>
void foo(const IndicesT & a_pos)
{
    int z = index_d<0>(a_pos);
    int y = index_d<1>(a_pos);
    int x = index_d<2>(a_pos);
    /…
}
```

### 便利性与正确性（Convenience and Correctness）

用户可以包含单个头文件 sdlt.h，它包含所有受支持的公共特性；也可以包含将要使用的各个特性的独立头文件（构建可能更快）。换句话说：

```cpp
#include <sdlt/sdlt.h>
```

而不是：

```cpp
#include <sdlt/primitive.h>
#include <sdlt/soa1d_container.h>
```

为方便起见，SDLT 提供了一个宏来封装 #pragma forceinline recursive：

```cpp
SDLT_INLINE_BLOCK
```

<!-- ==== PAGE 471 ==== -->


SDLT 通过信任程序员为其传递模板参数和函数参数的有效值来降低开销。在 SIMD 循环内部添加条件检查可能导致不必要的代码生成，并通过在循环中创建多个出口点而抑制向量化（vectorization）。为帮助验证程序确实向 SDLT 传递了有效值，程序员可以在其构建中添加一个编译标志来定义 SDLT_DEBUG=1：

```bash
-DSDLT_DEBUG=1
```

如果定义了 _DEBUG 而 SDLT_DEBUG 尚未定义为 0 或 1，则 SDLT_DEBUG 会自动设置为 1。当设置为 1 时，每个 operator[] 都会进行边界检查（bounds check），并且所有地址都会验证对齐（alignment）是否正确。这对于追踪任何用法错误非常有用。

宏 __SDLT_VERSION 预定义为 2001。如果未来更新中出现不兼容，程序可以使用它进行条件编译。

C++ 的 std::min 和 std::max 实现有时会对性能产生负面影响。SDLT 定义了 min_val 和 max_val，有助于避免此类性能损失。

### max_val

如果右侧值大于左侧值则返回右侧值，否则返回左侧值。#include \<sdlt/min_max_val.h\>

**语法**

```cpp
template<typename T>
T max_val(const T left, const T right);
```

**参数**

| 参数 | 描述 |
| ---- | ---- |
| typename T | 左侧和右侧值的类型 |

**描述**

C++ 的 std::min 和 std::max 实现会创建返回其参数引用的条件控制流，这可能导致低效的向量代码生成。max_val 是一个非常简单的模板，按值而非按引用返回，从而允许生成更高效的向量代码。在大多数情况下，算法并不需要输入值的引用，按值拷贝即可满足要求。它应该内联（inline），不增加任何开销。在 SIMD 循环内部，我们建议使用 sdlt::max_val 代替 std::max。

要求为类型 T 定义 < 运算符。

### min_val

如果右侧值大于左侧值则返回左侧值，否则返回右侧值。#include \<sdlt/min_max_val.h\>

**语法**

```cpp
template<typename T>
T min_val(const T left, const T right);
```

**参数**

| 参数 | 描述 |
| ---- | ---- |
| typename T | 左侧和右侧值的类型 |

<!-- ==== PAGE 472 ==== -->


**描述**

C++ 的 std::min 和 std::max 实现会创建返回其参数引用的条件控制流，这可能导致低效的向量代码生成。min_val 是一个非常简单的模板，按值而非按引用返回，从而允许生成更高效的向量代码。在大多数情况下，算法并不需要输入值的引用，按值拷贝即可满足要求。它应该内联，不增加任何开销。在 SIMD 循环内部，我们建议使用 sdlt::min_val 代替 std::min。

要求为类型 T 定义 < 运算符。

### 示例（Examples）

本节中的示例程序演示了以下内容：

- 使用 SDLT 及其数组结构（Structure of Arrays, SoA）方法相对于典型的结构数组（Array of Structures, AoS）的效率
- 更复杂 SDLT 原语（primitive）的构造
- 前向依赖（forward-dependency）情况下的性能改进
- 在 SDLT 原语上使用偏移量（offsets）和调用方法
- RGB 到 YUV 的转换

### 使用数组结构（SoA）的效率示例

本示例通过比较使用结构数组（AoS）方法的简单 SIMD 循环生成的汇编代码与使用 SDLT 的 SoA 方法生成的汇编代码，演示使用数组结构（SoA）方法的效率。

#### 结构数组：非单位步长访问版本

源代码：

```cpp
#include <stdio.h>
#define N 1024
typedef struct RGBs {
    float r;
    float g;
    float b;
} RGBTy;
void main()
{
    RGBTy a[N];  
    #pragma omp simd
    for (int k = 0; k<N; ++k) {
        a[k].r = k*1.5;  // non-unit stride access
        a[k].g = k*2.5;  // non-unit stride access
        a[k].b = k*3.5;  // non-unit stride access
    }
    std::cout << "k =" << 10 <<
        ", a[k].r =" << a[10].r <<
        ", a[k].g =" << a[10].g <<
        ", a[k].b =" << a[10].b << std::endl;
}
```

生成的 AVX2 汇编代码（69 条指令）：

```asm
..TOP_OF_LOOP:
        vcvtdq2ps %ymm7, %ymm1
        lea       (%rax), %rcx
```

<!-- ==== PAGE 473 ==== -->


```asm
        vcvtdq2ps %ymm5, %ymm2
        vpaddd    %ymm3, %ymm7, %ymm7
        vpaddd    %ymm3, %ymm5, %ymm5
        vmulps    %ymm1, %ymm4, %ymm8
        vmulps    %ymm1, %ymm6, %ymm12
        vmulps    %ymm2, %ymm6, %ymm14
        vmulps    %ymm1, %ymm0, %ymm1
        vmulps    %ymm2, %ymm4, %ymm10
        addl      $16, %edx
        vextractf128 $1, %ymm8, %xmm9
        vmovss    %xmm8, (%rsp,%rcx)
        vmovss    %xmm9, 48(%rsp,%rcx)
        vextractps $1, %xmm8, 12(%rsp,%rcx)
        vextractps $2, %xmm8, 24(%rsp,%rcx)
        vextractps $3, %xmm8, 36(%rsp,%rcx)
        vmulps    %ymm2, %ymm0, %ymm8
        vextractps $1, %xmm9, 60(%rsp,%rcx)
        vextractps $2, %xmm9, 72(%rsp,%rcx)
        vextractps $3, %xmm9, 84(%rsp,%rcx)
        vextractf128 $1, %ymm12, %xmm13
        vextractf128 $1, %ymm14, %xmm15
        vextractf128 $1, %ymm1, %xmm2
        vextractf128 $1, %ymm8, %xmm9
        vmovss    %xmm12, 4(%rsp,%rax)
        vmovss    %xmm13, 52(%rsp,%rax)
        vextractps $1, %xmm12, 16(%rsp,%rax)
        vextractps $2, %xmm12, 28(%rsp,%rax)
        vextractps $3, %xmm12, 40(%rsp,%rax)
        vextractps $1, %xmm13, 64(%rsp,%rax)
        vextractps $2, %xmm13, 76(%rsp,%rax)
        vextractps $3, %xmm13, 88(%rsp,%rax)
        vmovss    %xmm14, 100(%rsp,%rax)
        vextractps $1, %xmm14, 112(%rsp,%rax)
        vextractps $2, %xmm14, 124(%rsp,%rax)
        vextractps $3, %xmm14, 136(%rsp,%rax)
        vmovss    %xmm15, 148(%rsp,%rax)
        vextractps $1, %xmm15, 160(%rsp,%rax)
        vextractps $2, %xmm15, 172(%rsp,%rax)
        vextractps $3, %xmm15, 184(%rsp,%rax)
        vmovss    %xmm1, 8(%rsp,%rax)
        vextractps $1, %xmm1, 20(%rsp,%rax)
        vextractps $2, %xmm1, 32(%rsp,%rax)
        vextractps $3, %xmm1, 44(%rsp,%rax)
        vmovss    %xmm2, 56(%rsp,%rax)
        vextractps $1, %xmm2, 68(%rsp,%rax)
        vextractps $2, %xmm2, 80(%rsp,%rax)
        vextractps $3, %xmm2, 92(%rsp,%rax)
        vmovss    %xmm8, 104(%rsp,%rax)
        vextractps $1, %xmm8, 116(%rsp,%rax)
        vextractps $2, %xmm8, 128(%rsp,%rax)
        vextractps $3, %xmm8, 140(%rsp,%rax)
        vmovss    %xmm9, 152(%rsp,%rax)
        vextractps $1, %xmm9, 164(%rsp,%rax)
        vextractps $2, %xmm9, 176(%rsp,%rax)
        vextractps $3, %xmm9, 188(%rsp,%rax)
        addq      $192, %rax
        vextractf128 $1, %ymm10, %xmm11
        vmovss    %xmm10, 96(%rsp,%rcx)
```

<!-- ==== PAGE 474 ==== -->


```asm
        vmovss    %xmm11, 144(%rsp,%rcx)
        vextractps $1, %xmm10, 108(%rsp,%rcx)
        vextractps $2, %xmm10, 120(%rsp,%rcx)
        vextractps $3, %xmm10, 132(%rsp,%rcx)
        vextractps $1, %xmm11, 156(%rsp,%rcx)
        vextractps $2, %xmm11, 168(%rsp,%rcx)
        vextractps $3, %xmm11, 180(%rsp,%rcx)
        cmpl      $1024, %edx
        jb        ..TOP_OF_LOOP
```

#### 数组结构：使用 SDLT 实现单位步长访问

为引入 SDLT 的使用，以下代码将：

- 声明一个原语（primitive）
- 使用 soa1d_container 代替数组
- 在 SIMD 循环内部使用访问器（accessor）以生成高效的代码
- 使用代理对象（proxy object）的数据成员接口访问容器内元素的数据成员

源代码：

```cpp
#include <stdio.h>
#include <sdlt/sdlt.h>
#define N 1024
typedef struct RGBs {
    float r;
    float g;
    float b;
} RGBTy;
SDLT_PRIMITIVE(RGBTy, r, g, b)
void main()
{
    // Use SDLT to get SOA data layout
    sdlt::soa1d_container<RGBTy> aContainer(N);
    auto a = aContainer.access();
    // use SDLT Data Member Interface to access struct members r, g, and b.
    // achieve unit-stride access after vectorization
    #pragma omp simd
    for (int k = 0; k<N; k++) {
        a[k].r() = k*1.5;
        a[k].g() = k*2.5;
        a[k].b() = k*3.5;
    }
    std::cout << "k =" << 10 <<
        ", a[k].r =" << a[10].r() <<
        ", a[k].g =" << a[10].g() <<
        ", a[k].b =" << a[10].b() << std::endl;
}
```

生成的 AVX2 汇编代码（19 条指令）：

```asm
..TOP_OF_LOOP:
        vpaddd    %ymm4, %ymm3, %ymm12
        vcvtdq2ps %ymm3, %ymm7
```

<!-- ==== PAGE 475 ==== -->


```asm
        vcvtdq2ps %ymm12, %ymm10
        vmulps    %ymm7, %ymm2, %ymm5
        vmulps    %ymm7, %ymm1, %ymm6
        vmulps    %ymm7, %ymm0, %ymm8
        vmulps    %ymm10, %ymm2, %ymm3
        vmulps    %ymm10, %ymm1, %ymm9
        vmulps    %ymm10, %ymm0, %ymm11
        vmovups   %ymm5, (%r13,%rax,4)
        vmovups   %ymm6, (%r15,%rax,4)
        vmovups   %ymm8, (%rbx,%rax,4)
        vmovups   %ymm3, 32(%r13,%rax,4)
        vmovups   %ymm9, 32(%r15,%rax,4)
        vmovups   %ymm11, 32(%rbx,%rax,4)
        vpaddd    %ymm4, %ymm12, %ymm3
        addq      $16, %rax
        cmpq      $1024, %rax
        jb        ..TOP_OF_LOOP
```

两个版本似乎都将循环展开了两次。检查为 AVX2 指令集生成的汇编代码时，可以看到当能够使用 SDLT 执行单位步长访问时，指令数量显著减少（19 条对比 69 条）。此外，在运行时，soa1d_container 对其数据分配进行了对齐，并将获得使用对齐而非未对齐 SIMD 存储所带来的任何架构优势。

### 复杂 SDLT 原语构造示例

本示例演示嵌套原语（nested primitives）的使用以及在 SIMD 循环内部使用访问器以生成高效的代码。

```cpp
#include <stdio.h>
#include <sdlt/sdlt.h>
#define N 1024
typedef struct XYZs {
    float x;
    float y;
    float z;
} XYZTy;
SDLT_PRIMITIVE(XYZTy, x, y, z)
typedef struct RGBs {
    float r;
    float g;
    float b;
    XYZTy w;
} RGBTy;
SDLT_PRIMITIVE(RGBs, r, g, b, w)
void main()
{
    sdlt::soa1d_container<RGBTy> aContainer(N);
    auto a = aContainer.access();
    #pragma omp simd
    for (int k = 0; k<N; k++) {
        RGBTy c;
```

<!-- ==== PAGE 476 ==== -->


```cpp
        c.r = k*1.5f;
        c.g = k*2.5f;
        c.b = k*3.5f;
        c.w.x = k*4.5f;
        c.w.y = k*5.5f;
        c.w.z = k*6.5f;
        a[k] = c;
    }
    const RGBTy c = a[10];
    printf("k = %d, a[k].r = %f, a[k].g = %f, a[k].b = %f \n",
        10, c.r, c.g, c.b);
    printf("k = %d, a[k].w.x = %f, a[k].w.y = %f, a[k].w.z = %f \n",
        10, c.w.x, c.w.y, c.w.z);
```

### 前向依赖示例

本示例演示声明一个数组结构（SoA）与前向依赖（forward dependency）交互的情况。

```cpp
#include <stdio.h>
#include <sdlt/primitive.h>
#include <sdlt/soa1d_container.h>
#define N 1024
typedef struct RGBs {
    float r;
    float g;
    float b;
} RGBTy;
SDLT_PRIMITIVE(RGBTy, r, g, b)
void main()
{
    // RGBTy a[N];  // AOS data layout
    sdlt::soa1d_container<RGBTy> aContainer(N);
    auto a = aContainer.access();    // SOA data layout
    // use SDLT access method to access struct members r, g, and b.
    // with unit-stride access  after vectorization
    #pragma omp simd
    for (int k = 0; k<N; k++) {
        a[k].r() = k*1.5;
        a[k].g() = k*2.5;
        a[k].b() = k*3.5;
    }
    // Test forward-dependency on SOA memory access
    #pragma omp simd
    for (int i = 0; i<N - 1; i++) {
        sdlt::linear_index k(i);
        a[k].r() = a[k + 1].r() + k*1.5;
        a[k].g() = a[k + 1].g() + k*2.5;
        a[k].b() = a[k + 1].b() + k*3.5;
    }
    std::cout << "k =" << 10 <<
```

<!-- ==== PAGE 477 ==== -->


```cpp
        ", a[k].r =" << a[10].r() <<
        ", a[k].g =" << a[10].g() <<
        ", a[k].b =" << a[10].b() << std::endl;
}
```

### 在 SDLT 原语上使用偏移量和方法的示例

本示例演示使用内嵌偏移量（embedded offsets）的线性化二维模板算子（stencil），并在原语上调用方法。

```cpp
#include <sdlt/sdlt.h>
// Typical C++ object to represent a pixel in an image
struct RGBs
{
    float red;
    float green;
    float blue;
    RGBs() {}
    RGBs(const RGBs &iOther)
        : red(iOther.red)
        , green(iOther.green)
        , blue(iOther.blue)
    {
    }
    RGBs & operator =(const RGBs &iOther)
    {
        red = iOther.red;
        green = iOther.green;
        blue = iOther.blue;
        return *this;
    }
    RGBs operator + (const RGBs &iOther) const
    {
        RGBs sum;
        sum.red = red + iOther.red;
        sum.green = green + iOther.green;
        sum.blue = blue + iOther.blue;
        return sum;
    }
    RGBs operator * (float iScalar) const
    {
        RGBs scaledColor;
        scaledColor.red = red * iScalar;
        scaledColor.green = green * iScalar;
        scaledColor.blue = blue * iScalar;
        return scaledColor;
    }
};
SDLT_PRIMITIVE(RGBs, red, green, blue)
const int StencilHaloSize = 1;
const int width = 1920;
const int height = 1080;
```

<!-- ==== PAGE 478 ==== -->


```cpp
template<typename AccessorT> void loadImageStub(AccessorT) {}
template<typename AccessorT> void saveImageStub(AccessorT) {}
// performs average color filtering with neighbors left,right,above,below
void main(void)
{
    // We are padding +-1 so we can avoid boundary conditions
    const int paddedWidth = width + 2 * StencilHaloSize;
    const int paddedHeight = height + 2 * StencilHaloSize;
    int elementCount = paddedWidth*paddedHeight;
    sdlt::soa1d_container<RGBs> inputImage(elementCount);
    sdlt::soa1d_container<RGBs> outputImage(elementCount);
    loadImageStub(inputImage.access());
    SDLT_INLINE_BLOCK
    {
        const int endOfY = StencilHaloSize + height;
        const int endOfX = StencilHaloSize + width;
        for (int y = StencilHaloSize; y < endOfY; ++y)
        {
            // Embed offsets into Accessors to get the to correct row
            auto prevRow = inputImage.const_access((y - 1)*paddedWidth);
            auto curRow = inputImage.const_access(y*paddedWidth);
            auto nextRow = inputImage.const_access((y + 1)*paddedWidth);
            auto outputRow = outputImage.access(y*paddedWidth);
            #pragma omp simd
            for (int ix = StencilHaloSize; ix < endOfX; ++ix)
            {
                sdlt::linear_index x(ix);
                const RGBs color1 = curRow[x - 1];
                const RGBs color2 = curRow[x];
                const RGBs color3 = curRow[x + 1];
                const RGBs color4 = prevRow[x];
                const RGBs color5 = nextRow[x];
                // Despite looking like AOS code, compiler is able to create
                // privatized instances and call inlinable methods on the objects
                // keeping the algorithm at very high level
                const RGBs sumOfColors = color1 + color2 + color3 + color4 + color5;
                const RGBs averageColor = sumOfColors*(1.0f / 5.0f);
                outputRow[x] = averageColor;
            }
        }
    }
    saveImageStub(outputImage.access());
}
```

<!-- ==== PAGE 479 ==== -->


### RGB 到 YUV 转换示例

本示例将二维图像从 RGB 格式转换为 YUV 格式。它演示了将两幅图像存储于二维 SoA n_container 中如何提高性能。

```cpp
#include <iostream>
#include <sdlt/sdlt.h>
using namespace sdlt;
#define WIDTH 1024
#define HEIGHT 1024
struct RGBs {
    float r;
    float g;
    float b;
};
struct YUVs {
    float y;
    float u;
    float v;
    
    YUVs(){ };
    YUVs& operator=(const RGBs &tmp){
        y = 0.229f * tmp.r + 0.587f * tmp.g + 0.114f * tmp.b;
        u = -0.147f * tmp.r - 0.289f * tmp.g + 0.436f * tmp.b;
        v = 0.615 * tmp.r - 0.515f * tmp.g - 0.100 * tmp.b;
        return *this;
    }
    YUVs(const RGBs &tmp){
        y = 0.229f * tmp.r + 0.587f * tmp.g + 0.114f * tmp.b;
        u = -0.147f * tmp.r - 0.289f * tmp.g + 0.436f * tmp.b;
        v = 0.615 * tmp.r - 0.515f * tmp.g - 0.100 * tmp.b;
   }
};
SDLT_PRIMITIVE(RGBs, r, g, b)
SDLT_PRIMITIVE(YUVs, y, u, v)
int main(){
    typedef layout::soa<> LayoutT;
    n_extent_t<int, int> extents(HEIGHT, WIDTH);
    /*  Creating a typedef for SoA N-dimensional container.
        RGBTy and YUVTy are user defined structures whose collection needs to be stored in SoA 
format in memory.
        Layout in memory specified as layout::soa.
        In the below case N-dimensional SoA container is used in 2-D context
    */
    typedef sdlt::n_container< RGBs, LayoutT, decltype(extents) > ContainerRGB;
    typedef sdlt::n_container< YUVs, LayoutT, decltype(extents) > ContainerYUV;
    //Instantiate Input and Output Containers
    ContainerRGB inputRGB(extents);
    ContainerYUV outputYUV(extents);
    auto input = inputRGB.const_access();   //Get Constant Accessor object for inputRGB
    auto output = outputYUV.access();       //Get Accessor object for outputYUV
```

<!-- ==== PAGE 480 ==== -->


```cpp
    //Select the iteration range in each dimension
    const auto iRGB1 = bounds_d<1>(input);  //bound_d<1>(input);
    const auto iRGB0 = bounds_d<0>(input);  //bound_d<0>(input);
    for(int y = iRGB0.lower(); y < iRGB0.upper(); y++)
    {
        #pragma simd
        for (int x = iRGB1.lower(); x < iRGB1.upper(); x++){
            const RGBs temp1 = input[y][x];
            YUVs temp2 = temp1;
            output[y][x] = temp2;
        }
    }
    return 0;
}
```

## Intel® C++ 类库（Intel® C++ Class Libraries）

Intel® C++ 类库支持单指令多数据（Single-Instruction, Multiple-Data，SIMD）操作。SIMD 操作的原理是通过并行处理来利用微处理器架构。并行处理的效果是以更少的时钟周期提高数据吞吐量。其目标是提升复杂且计算密集的音频、视频和图形数据比特流的应用程序性能。

### 硬件和软件要求

Intel® C++ 类库是从 Intel® 处理器上可用的指令扩展中抽象出来的函数。

### 库的详细信息

用于 SIMD 操作的 Intel® C++ 类库提供了便捷的接口，用于访问上述处理器的底层指令。这些处理器指令扩展使用单指令多数据（SIMD）技术实现并行处理，如下图所示。

### SIMD 数据流

使用单条指令执行四次操作，可使该特定指令的效率提高四倍。

这些新的处理器指令可以通过汇编内联（assembly inlining）、内建函数（intrinsics）或 C++ SIMD 类来实现。比较使用每种可用接口将四个 32 位浮点值相加所需的编码：

<!-- ==== PAGE 481 ==== -->


#### 内联、内建函数与类库之间的比较

下表显示了使用汇编内联、内建函数和类库对四个单精度浮点值进行加法运算。可以看到使用 Intel C++ SIMD 类库编码要容易得多。除了更少的击键次数和更少的代码行之外，其符号表示与 C++ 中的标准符号类似，使得实现比其它方法容易得多。

| 汇编内联 | 内建函数（Intrinsics） | SIMD 类库 |
| ---- | ---- | ---- |
| ```cpp<br>... __m128 a,b,c;<br>__asm{ movaps xmm0,b<br>movaps xmm1,c addps<br>xmm0,xmm1 movaps a,<br>xmm0 } ...``` | ```cpp<br>#include <xmmintrin.h> ...<br>__m128 a,b,c; a =<br>_mm_add_ps(b,c); ...``` | ```cpp<br>#include <fvec.h> ...<br>F32vec4 a,b,c; a = b<br>+c; ...``` |

### C++ 类与 SIMD 操作

使用 C++ 类进行 SIMD 操作允许在单个操作中处理数据数组或向量。考虑两个向量 A 和 B 的加法，其中每个向量包含四个元素。使用整型向量类，A[i] 和 B[i] 这两个数组中各元素按照下面示例片段中典型的循环逐元素相加方法求和：

```cpp
int a[4], b[4], c[4]; 
for (i=0; i<4; i++) /* needs four iterations */ 
c[i] = a[i] + b[i]; /* computes c[0], c[1], c[2], c[3] */
```

以下示例显示使用整型类通过一次操作获得相同的结果，展示了使用 Ivec 类进行元素相加的 SIMD 方法：

```cpp
Is16vec4 ivecA, ivecB, ivec C; /*needs one iteration*/ 
ivecC = ivecA + ivecB; /*computes ivecC0, ivecC1, ivecC2, ivecC3 */
```

### 可用类

C++ SIMD 类提供了使用 C++ 典型机制难以实现的并行性。下表显示了 C++ 类如何使用 SIMD 类和库。

#### SIMD 向量类

| 指令集 | 类 | 有符号性 | 数据类型 | 位宽 | 元素数 | 头文件 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| MMX™ 技术 | I64vec1 | 未指定 | __m64 | 64 | 1 | ivec.h |
| MMX™ 技术 | I32vec2 | 未指定 | int | 32 | 2 | ivec.h |
| MMX™ 技术 | Is32vec2 | 有符号 | int | 32 | 2 | ivec.h |
| MMX™ 技术 | Iu32vec2 | 无符号 | int | 32 | 2 | ivec.h |
| MMX™ 技术 | I16vec4 | 未指定 | short | 16 | 4 | ivec.h |
| MMX™ 技术 | Is16vec4 | 有符号 | short | 16 | 4 | ivec.h |
| MMX™ 技术 | Iu16vec4 | 无符号 | short | 16 | 4 | ivec.h |
| MMX™ 技术 | I8vec8 | 未指定 | char | 8 | 8 | ivec.h |
| MMX™ 技术 | Is8vec8 | 有符号 | char | 8 | 8 | ivec.h |

<!-- ==== PAGE 482 ==== -->


| 指令集 | 类 | 有符号性 | 数据类型 | 位宽 | 元素数 | 头文件 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| MMX™ 技术 | Iu8vec8 | 无符号 | char | 8 | 8 | ivec.h |
| Intel® 流式 SIMD 扩展（Intel® SSE） | F32vec4 | 未指定 | float | 32 | 4 | fvec.h |
| Intel® 流式 SIMD 扩展（Intel® SSE） | F32vec1 | 未指定 | float | 32 | 1 | fvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | F64vec2 | 未指定 | double | 64 | 2 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I128vec1 | 未指定 | __m128i | 128 | 1 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I64vec2 | 未指定 | long int | 64 | 2 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I32vec4 | 未指定 | int | 32 | 4 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Is32vec4 | 有符号 | int | 32 | 4 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Iu32vec4 | 无符号 | int | 32 | 4 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I16vec8 | 未指定 | int | 16 | 8 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Is16vec8 | 有符号 | int | 16 | 8 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Iu16vec8 | 无符号 | int | 16 | 8 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I8vec16 | 未指定 | char | 8 | 16 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Is8vec16 | 有符号 | char | 8 | 16 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Iu8vec16 | 无符号 | char | 8 | 16 | dvec.h |
| Intel® 高级矢量扩展（Intel® AVX） | F32vec8 | 未指定 | float | 32 | 8 | dvec.h |
| Intel® 高级矢量扩展（Intel® AVX） | F64vec4 | 未指定 | double | 64 | 4 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | F32vec16 | 未指定 | float | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | F64vec8 | 未指定 | double | 64 | 8 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | M512vec | 未指定 | __m512i | 512 | 1 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | I32vec16 | 未指定 | int | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Is32vec16 | 有符号 | int | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Iu32vec16 | 无符号 | int | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | I64vec8 | 未指定 | long int | 64 | 8 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Is64vec8 | 有符号 | long int | 64 | 8 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Iu64vec8 | 无符号 | long int | 64 | 8 | dvec.h |

<!-- ==== PAGE 483 ==== -->


| 指令集 | 类 | 有符号性 | 数据类型 | 位宽 | 元素数 | 头文件 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Intel® AVX-512 字节和字指令（BWI） | I16vec32 | 未指定 | int | 16 | 32 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Is16vec32 | 有符号 | int | 16 | 32 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Iu16vec32 | 无符号 | int | 16 | 32 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | I8vec64 | 未指定 | int | 8 | 64 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Is8vec64 | 有符号 | int | 8 | 64 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Iu8vec64 | 无符号 | int | 8 | 64 | dvec.h |

大多数类对所有数据类型都包含类似的功能，并由所有可用的内建函数表示。然而，某些能力在从一种数据类型转换到另一种数据类型时会遭受性能损失，因此被排除在个别类之外。

注意：使用立即值（immediate values）且难以在类中表达的内建函数没有实现。例如：

- _mm_shuffle_ps
- _mm_shuffle_pi16
- _mm_shuffle_ps
- _mm_extract_pi16
- _mm_insert_pi16

#### 使用头文件访问类

所需的类头文件随 Intel® oneAPI DPC++/C++ Compiler 安装到 include 目录中。要启用这些类，请在程序文件中使用 #include 指令，如下表所示。

启用类的包含指令：

| 指令集扩展 | 包含指令 |
| ---- | ---- |
| MMX™ 技术 | #include \<ivec.h\> |
| Intel® SSE | #include \<fvec.h\> |
| Intel® SSE2 | #include \<dvec.h\> |
| Intel® 流式 SIMD 扩展 3（Intel® SSE3） | #include \<dvec.h\> |
| Intel® 流式 SIMD 扩展 4（Intel® SSE4） | #include \<dvec.h\> |
| Intel® AVX | #include \<dvec.h\> |

自上而下的每个后续文件都包含前一个类。如果只想同时使用 Ivec 和 Fvec 类，只需包含 fvec.h。同样，要使用包括 Intel® SSE2 类在内的所有类，只需包含 dvec.h 文件。

<!-- ==== PAGE 484 ==== -->


### 使用注意事项（Usage Precautions）

使用 C++ 类时，应遵循一些通用准则。每个类更详细的使用规则列在整型向量类（Integer Vector Classes）和浮点向量类（Floating-point Vector Classes）中。

#### 清空 MMX™ 技术寄存器

如果同时使用 Ivec 和 Fvec 类，程序可能会将 Ivec 类调用的 MMX™ 技术指令与 Fvec 类调用的 Intel® 架构浮点指令混用。x87 浮点指令存在于以下 Fvec 函数中：

- fvec 构造函数
- 调试函数（cout 和元素访问）
- rsqrt_nr

注意：MMX™ 技术寄存器是浮点寄存器的别名，因此在发出 x87 浮点指令之前，应使用 EMMS 指令内建函数清空 MMX™ 技术状态。

示例：

| 用法 | 说明 |
| ---- | ---- |
| ivecA = ivecA & ivecB; | 使用 MMX™ 技术指令的 Ivec 逻辑操作。 |
| empty (); | 创建清空状态。 |
| cout << f32vec4a; | 使用 x87 浮点指令的 F32vec4 操作。 |

小心：未能清空 MMX™ 技术寄存器可能因寄存器状态不正确而导致错误执行或性能不佳。

### C++ SIMD 类的能力

每个 C++ SIMD 类的基本能力包括：

- 计算（Computation）
- 水平数据支持（Horizontal data support）
- 分支压缩/消除（Branch compression/elimination）
- 缓存提示（Caching hints）

理解这些能力中的每一个以及它们如何交互，对于实现预期结果至关重要。

#### 计算

SIMD C++ 类为大多数算术运算提供垂直运算符支持，包括移位和饱和（saturation）。

计算操作包括：+、-、*、/、倒数（rcp 和 rcp_nr）、平方根（sqrt）和倒数平方根（rsqrt 和 rsqrt_nr）。

rcp 和 rsqrt 操作是近似指令，具有非常短的延迟，产生至少 12 位精度的结果。如果在非 Intel 处理器上使用，可能会得到不同的答案。rcp_nr 和 rsqrt_nr 操作使用软件求精技术来提高近似值的精度，对性能的影响最小。（nr 代表 Newton-Raphson，一种使用近似结果提高性能的数学技术。）

<!-- ==== PAGE 485 ==== -->


#### 水平数据支持

C++ SIMD 类为某些算术操作提供水平支持。术语"水平"表示在一个向量的各元素之间进行计算，而不是在两个不同向量之间进行的逐元素垂直操作。

add_horizontal、unpack_low 和 pack_sat 函数是水平数据支持的示例。此支持使得某些无法利用 SIMD 指令全部潜力的算法得以实现。

Shuffle 内建函数是水平数据流的另一个示例。由于其立即参数，shuffle 内建函数不在 C++ 类中表达。然而，C++ 类实现允许将 shuffle 内建函数与其它 C++ 函数混合使用。例如：

```cpp
F32vec4 fveca, fvecb, fvecd; 
fveca += fvecb; 
fvecd = _mm_shuffle_ps(fveca,fvecb,0);
```

#### 分支压缩与消除

SIMD 架构中的分支可能复杂且代价高昂。SIMD C++ 类提供使用逻辑运算、max 和 min 函数、条件选择（conditional selects）和比较来消除分支的函数。考虑以下示例：

```cpp
short a[4], b[4], c[4];
for (i=0; i<4; i++) 
c[i] = a[i] > b[i] ? a[i] : b[i];
```

此操作与 i 的值无关。对于每个 i，结果可能是 A 或 B，取决于实际值。完全消除分支的一种简单方法是使用 select_gt 函数，如下所示：

```cpp
Is16vec4 a, b, c 
c = select_gt(a, b, a, b)
```

#### 缓存提示

Intel® 流式 SIMD 扩展提供预取（prefetching）和流式（streaming）提示。预取数据可以最大限度地减少内存延迟的影响。流式提示允许指定某些数据不应被缓存。

## 整型向量类（Integer Vector Classes）

Ivec 类使用各种大小的整型向量提供单指令多数据（SIMD）处理接口。类层次结构如下图所示。

### Ivec 类层次结构

<!-- ==== PAGE 486 ==== -->


M64 和 M128 类定义了 __m64 和 __m128i 数据类型，其余 Ivec 类都派生自它们。第一代子类（中间类）基于 128、64、32、16 和 8 位的元素大小派生：

I128vec1, I64vec1, I64vec2, I32vec2, I32vec4, I16vec4, I16vec8, I8vec8, I8vec16

第二代指定有符号性：

Is64vec2, Iu64vec2, Is32vec2, Iu32vec2, Is32vec4, Iu32vec4, Is16vec4, Iu16vec4, Is16vec8, Iu16vec8, Is8vec8, Iu8vec8, Is8vec16, Iu8vec16

小心：混合使用 M64 和 M128 数据类型将导致意外行为。

### 术语与语法

以下是本章中用于描述类及其相关操作功能的特殊术语和语法。

#### Ivec 类语法约定

每个类的名称使用以下通用格式表示数据类型、有符号性、位大小和元素数量：

```
<type><signedness><bits>vec<elements>
{ F | I } { s | u } { 128 | 64 | 32 | 16 | 8 } vec { 16 | 8 | 4 | 2 | 1 }
```

其中：

- type 表示浮点（F）或整型（I）。
- signedness 表示有符号（s）或无符号（u）。对于 Ivec 类，将此字段留空表示中间类。对于 Fvec 类，此字段为空，因为没有无符号 Fvec 类。
- bits 指定每个元素的位数。
- elements 指定元素数量。

#### 特殊术语与约定

以下术语用于定义本手册中定义的类和操作的功能与特性。

- 最近公共祖先（Nearest Common Ancestor）：两个大小相同的类的中间类或父类。例如，Iu8vec8 和 Is8vec8 的最近公共祖先是 I8vec8，而 Iu8vec8 与 I16vec4 之间的最近公共祖先是 M64。
- 类型转换（Casting）：将数据类型从一类更改为另一类。当操作使用不同数据类型作为操作数时，操作的返回值必须赋给单一数据类型，并且一个或多个数据类型必须转换为所需的数据类型。这种转换称为类型转换（typecast）。虽然类型转换偶尔是自动的，但在非自动的情况下，必须使用特殊语法显式地自行进行类型转换。
- 运算符重载（Operator Overloading）：能够在给定类的用户自定义数据类型上使用各种运算符。对于 Ivec 和 Fvec 类，一旦声明了变量，就可以进行加、减、乘以及一系列操作。每个类族接受指定范围的运算符，并且必须遵守头文件中定义的有关类型转换和运算符重载的规则与限制。

#### 运算符规则

要使用 Ivec 类的运算符，必须使用以下三种语法约定之一，其中：

- [ operator ] 表示运算符（例如，&、| 或 ^）
- [ Ivec_Class ] 表示 Ivec 类
- R、A、B 变量使用相关的 Ivec 类声明

<!-- ==== PAGE 487 ==== -->


**约定一**

语法：

```
[ Ivec_Class ] R = [ Ivec_Class ] A [ operator ][ Ivec_Class ] B
```

示例：

```cpp
 I64vec1 R = I64vec1 A & I64vec1 B;
```

**约定二**

语法：

```
[ Ivec_Class ] R =[ operator ] ([ Ivec_Class ] A,[ Ivec_Class ] B)
```

示例：

```cpp
 I64vec1 R = andnot(I64vec1 A, I64vec1 B);
```

**约定三**

语法：

```
[ Ivec_Class ] R [ operator ]= [ Ivec_Class ] A
```

示例：

```cpp
 I64vec1 R &= I64vec1 A;
```

##### 主要运算符规则汇总

下表列出了自动和显式的符号与大小类型转换。显式意味着在没有显式类型转换的情况下混合不同类型是非法的。自动意味着可以自由混合类型，编译器将为你进行类型转换。

| 运算符 | 符号类型转换 | 大小类型转换 | 其它类型转换要求 |
| ---- | ---- | ---- | ---- |
| 赋值 | 不适用 | 不适用 | 不适用 |
| 逻辑 | 自动 | 自动（向左） | 赋值右侧非逻辑表达式中使用不同类型时需要显式类型转换。 |
| 加法和减法 | 自动 | 显式 | 不适用 |
| 乘法 | 自动 | 显式 | 不适用 |
| 移位 | 自动 | 显式 | 需要类型转换以确保算术移位。 |
| 比较 | 自动 | 显式 | 对于有符号类的小于或大于操作，需要显式类型转换。 |
| 条件选择 | 自动 | 显式 | 对于有符号类的小于或大于操作，需要显式类型转换。 |

<!-- ==== PAGE 488 ==== -->


#### 数据声明与初始化

下表列出了所有类大小的构造函数声明和数据初始化的字面示例。所有值均按最高有效元素在左侧、最低有效元素在右侧的方式初始化。

| 操作 | 类 | 语法 |
| ---- | ---- | ---- |
| 声明 | M128 | I128vec1 A; Iu8vec16 A; |
| 声明 | M64 | I64vec1 A; Iu8vec8 A; |
| __m128 初始化 | M128 | I128vec1 A(__m128 m); Iu16vec8(__m128 m); |
| __m64 初始化 | M64 | I64vec1 A(__m64 m); Iu8vec8 A(__m64 m); |
| __int64 初始化 | M64 | I64vec1 A = __int64 m; Iu8vec8 A =__int64 m; |
| int i 初始化 | M64 | I64vec1 A = int i; Iu8vec8 A = int i; |
| int 初始化 | I32vec2 | I32vec2 A(int A1, int A0); Is32vec2 A(signed int A1, signed int A0); Iu32vec2 A(unsigned int A1, unsigned int A0); |
| int 初始化 | I32vec4 | I32vec4 A(int A3, int A2, int A1, int A0); Is32vec4 A(signed int A3, ..., signed int A0); Iu32vec4 A(unsigned int A3, ..., unsigned int A0); |
| short int 初始化 | I16vec4 | I16vec4 A(short A3, short A2, short A1, short A0); Is16vec4 A(signed short A3, ..., signed short A0); Iu16vec4 A(unsigned short A3, ..., unsigned short A0); |
| short int 初始化 | I16vec8 | I16vec8 A(short A7, short A6, ..., short A1, short A0); Is16vec8 A(signed A7, ..., signed short A0); Iu16vec8 A(unsigned short A7, ..., unsigned short A0); |
| char 初始化 | I8vec8 | I8vec8 A(char A7, char A6, ..., char A1, char A0); |

<!-- ==== PAGE 489 ==== -->


| 操作 | 类 | 语法 |
| ---- | ---- | ---- |
| char 初始化 | I8vec8 | Is8vec8 A(signed char A7, ..., signed char A0); Iu8vec8 A(unsigned char A7, ..., unsigned char A0); |
| char 初始化 | I8vec16 | I8vec16 A(char A15, ..., char A0); Is8vec16 A(signed char A15, ..., signed char A0); Iu8vec16 A(unsigned char A15, ..., unsigned char A0); |

#### 赋值运算符

任何 Ivec 对象都可以赋给任何其它 Ivec 对象；从一个 Ivec 对象到另一个对象的赋值转换是自动的。例如：

```cpp
Is16vec4 A;
Is8vec8 B;
I64vec1 C;
A = B; /* assign Is8vec8 to Is16vec4 */
B = C; /* assign I64vec1 to Is8vec8 */
B = A & C; /* assign M64 result of '&' to Is8vec8 */
```

#### 逻辑运算符

逻辑运算符使用下表中列出的符号和内建函数。

| 按位操作 | 标准运算符符号 | 带赋值的运算符符号 | 标准语法用法 | 带赋值的语法用法 | 对应内建函数 |
| ---- | ---- | ---- | ---- | ---- | ---- |
| AND | & | &= | R = A & B | R &= A | _mm_and_si64<br>_mm_and_si128 |
| OR | \| | \|= | R = A \| B | R \|= A | _mm_and_si64<br>_mm_and_si128 |
| XOR | ^ | ^= | R = A^B | R ^= A | _mm_and_si64<br>_mm_and_si128 |
| ANDNOT | andnot | 不适用 | R = A andnot B | 不适用 | _mm_and_si64<br>_mm_and_si128 |

#### 示例与其它例外

- A 和 B 转换为 M64。结果赋给 Iu8vec8：

```cpp
I64vec1 A;
Is8vec8 B;
```

<!-- ==== PAGE 490 ==== -->


```cpp
Iu8vec8 C;
C = A & B;
```

- 相同大小和符号性的运算符返回最近公共祖先：

```cpp
I32vec2 R = Is32vec2 A ^ Iu32vec2 B;
```

- A&B 返回 M64，转换为 Iu8vec8：

```cpp
C = Iu8vec8(A&B)+ C;
```

- 当 A 和 B 属于同一类时，返回相同类型。当 A 和 B 属于不同类时，返回值是最近公共祖先的返回类型。

##### Ivec 逻辑运算符重载

以下表中列出的逻辑运算符对不同类组合返回的值，适用于 A 和 B 属于不同类的情况。

| 返回值 | AND | OR | XOR | NAND | 操作数 A | 操作数 B |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| I64vec1 R | & | \| | ^ | andnot | I[s\|u]64vec2 A | I[s\|u]64vec2 B |
| I64vec2 R | & | \| | ^ | andnot | I[s\|u]64vec2 A | I[s\|u]64vec2 B |
| I32vec2 R | & | \| | ^ | andnot | I[s\|u]32vec2 A | I[s\|u]32vec2 B |
| I32vec4 R | & | \| | ^ | andnot | I[s\|u]32vec4 A | I[s\|u]32vec4 B |
| I16vec4 R | & | \| | ^ | andnot | I[s\|u]16vec4 A | I[s\|u]16vec4 B |
| I16vec8 R | & | \| | ^ | andnot | I[s\|u]16vec8 A | I[s\|u]16vec8 B |
| I8vec8 R | & | \| | ^ | andnot | I[s\|u]8vec8 A | I[s\|u]8vec8 B |
| I8vec16 R | & | \| | ^ | andnot | I[s\|u]8vec16 A | I[s\|u]8vec16 B |

##### 带赋值的 Ivec 逻辑运算符重载

对于带赋值的逻辑运算符，R 的返回值始终与预先声明的 R 的数据类型相同，如下表所列：

| 返回类型 | 左侧 | AND | OR | XOR | 右侧（任何 Ivec 类型） |
| ---- | ---- | ---- | ---- | ---- | ---- |
| I128vec1 | I128vec1 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I64vec1 | I64vec1 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I64vec2 | I64vec2 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |

<!-- ==== PAGE 491 ==== -->


| 返回类型 | 左侧 | AND | OR | XOR | 右侧（任何 Ivec 类型） |
| ---- | ---- | ---- | ---- | ---- | ---- |
| I[x]32vec4 | I[x]32vec4 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]32vec2 | I[x]32vec2 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]16vec8 | I[x]16vec8 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]16vec4 | I[x]16vec4 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]8vec16 | I[x]8vec16 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]8vec8 | I[x]8vec8 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |

#### 加法和减法运算符

当右侧操作数符号不同时，加法和减法运算符返回最近公共祖先的类。以下代码片段展示了用法示例及其它例外。

- 返回最近公共祖先类型 I16vec4：

```cpp
Is16vec4 A;
Iu16vec4 B;
I16vec4 C;
C = A + B;
```

- 返回左侧操作数类型：

```cpp
Is16vec4 A;
Iu16vec4 B;
A += B;
B -= A;
```

- 显式将 B 转换为 Is16vec4：

```cpp
Is16vec4 A,C;
Iu32vec24 B;
C = A + C;
C = A + (Is16vec4)B;
```

下表列出加法和减法运算符及其对应的内建函数：

| 操作 | 符号 | 语法 | 对应内建函数 |
| ---- | ---- | ---- | ---- |
| 加法 | +<br>+= | R = A + B<br>R += A | _mm_add_epi64<br>_mm_add_epi32<br>_mm_add_epi16<br>_mm_add_epi8<br>_mm_add_pi32<br>_mm_add_pi16<br>_mm_add_pi8 |
| 减法 | -<br>-= | R = A - B<br>R -= A | _mm_sub_epi64<br>_mm_sub_epi32<br>_mm_sub_epi16<br>_mm_sub_epi8<br>_mm_sub_pi32<br>_mm_sub_pi16<br>_mm_sub_pi8 |

<!-- ==== PAGE 492 ==== -->


##### 加法和减法运算符重载

下表列出了当右侧操作数符号不同时，类组合的加法和减法返回值。两个操作数必须大小相同，否则必须显式指明类型转换。

| 返回值 | 加 | 减 | 右侧操作数（A） | 右侧操作数（B） |
| ---- | ---- | ---- | ---- | ---- |
| I64vec2 R | + | - | I[s\|u]64vec2 A | I[s\|u]64vec2 B |
| I32vec4 R | + | - | I[s\|u]32vec4 A | I[s\|u]32vec4 B |
| I32vec2 R | + | - | I[s\|u]32vec2 A | I[s\|u]32vec2 B |
| I16vec8 R | + | - | I[s\|u]16vec8 A | I[s\|u]16vec8 B |
| I16vec4 R | + | - | I[s\|u]16vec4 A | I[s\|u]16vec4 B |
| I8vec8 R | + | - | I[s\|u]8vec8 A | I[s\|u]8vec8 B |
| I8vec16 R | + | - | I[s\|u]8vec2 A | I[s\|u]8vec16 B |

##### 带赋值的加法和减法

下表列出了带赋值的加法和减法运算符操作数的返回数据类型值。左侧操作数决定返回值的大小和符号性。右侧操作数必须与左侧操作数大小相同；否则必须使用显式类型转换。

| 返回值 | 左侧操作数 | 加 | 减 | 右侧操作数 |
| ---- | ---- | ---- | ---- | ---- |
| I[x]32vec4 | I[x]32vec2 R | += | -= | I[s\|u]32vec4 A; |
| I[x]32vec2 | I[x]32vec2 R | += | -= | I[s\|u]32vec2 A; |
| I[x]16vec8 | I[x]16vec8 | += | -= | I[s\|u]16vec8 A; |
| I[x]16vec4 | I[x]16vec4 | += | -= | I[s\|u]16vec4 A; |
| I[x]8vec16 | I[x]8vec16 | += | -= | I[s\|u]8vec16 A; |

<!-- ==== PAGE 493 ==== -->


| 返回值 | 左侧操作数 | 加 | 减 | 右侧操作数 |
| ---- | ---- | ---- | ---- | ---- |
| I[x]8vec8 | I[x]8vec8 | += | -= | I[s\|u]8vec8 A; |

#### 乘法运算符

乘法运算符只能接受和返回 I[s|u]16vec4 或 I[s|u]16vec8 类的数据类型，如以下示例所示：

- 显式将 B 转换为 Is16vec4：

```cpp
Is16vec4 A,C; 
Iu32vec2 B; 
C = A * C; 
C = A * (Is16vec4)B; 
```

- 返回最近公共祖先类型 I16vec4：

```cpp
Is16vec4 A; 
Iu16vec4 B; 
I16vec4 C; 
C = A + B; 
```

- mul_high 和 mul_add 函数只接受 Is16vec4 数据：

```cpp
Is16vec4 A,B,C,D; 
C = mul_high(A,B);
D = mul_add(A,B);
```

##### 乘法运算符及其对应内建函数

| 符号 | 语法用法 | 内建函数 |
| ---- | ---- | ---- |
| *<br>*= | R = A * B<br>R *= A | _mm_mullo_pi16<br>_mm_mullo_epi16 |
| mul_high | 不适用<br>R = mul_high(A, B) | _mm_mulhi_pi16<br>_mm_mulhi_epi16 |
| mul_add | 不适用<br>R = mul_high(A, B) | _mm_madd_pi16<br>_mm_madd_epi16 |

##### 乘法运算符重载

乘法返回运算符始终返回最近公共祖先，如下表所列。两个操作数必须为 16 位大小，否则必须显式指明类型转换。

| R | 乘 | 操作数 A | 操作数 B |
| ---- | ---- | ---- | ---- |
| I16vec4 R | * | I[s\|u]16vec4 A | I[s\|u]16vec4 B |
| I16vec8 R | * | I[s\|u]16vec8 A | I[s\|u]16vec8 B |

<!-- ==== PAGE 494 ==== -->


| R | 乘 | 操作数 A | 操作数 B |
| ---- | ---- | ---- | ---- |
| Is16vec4 R | mul_add | Is16vec4 A | Is16vec4 B |
| Is16vec8 | mul_add | Is16vec8 A | Is16vec8 B |
| Is32vec2 R | mul_high | Is16vec4 A | Is16vec4 B |
| Is32vec4 R | mul_high | s16vec8 A | Is16vec8 B |

##### 带赋值的乘法

下表列出了带赋值的乘法运算符操作数的返回值和数据类型赋值。所有操作数大小必须为 16 字节。如果操作数大小不正确，必须使用显式类型转换。

| 返回值 | 左侧操作数 | 乘 | 右侧操作数 |
| ---- | ---- | ---- | ---- |
| I[x]16vec8 | I[x]16vec8 | *= | I[s\|u]16vec8 A; |
| I[x]16vec4 | I[x]16vec4 | *= | I[s\|u]16vec4 A; |

#### 移位运算符

右移位参数可以是任何整数或 Ivec 值，并隐式转换为 M64 数据类型。<< 的第一个或左侧操作数可以是除 I[s|u]8vec[8|16] 之外的任何类型。例如：

- 自动的大小和符号转换：

```cpp
Is16vec4 A,C;
Iu32vec2 B;
C = A;
```

- A&B 返回 I16vec4，必须转换为 Iu16vec4 以确保逻辑移位而非算术移位：

```cpp
Is16vec4 A, C;
Iu16vec4 B, R;
R = (Iu16vec4)(A & B) C;
```

- A&B 返回 I16vec4，必须转换为 Is16vec4 以确保算术移位而非逻辑移位：

```cpp
R = (Is16vec4)(A & B) C;
```

##### 移位运算符及其对应内建函数

| 操作 | 符号 | 语法用法 | 内建函数 |
| ---- | ---- | ---- | ---- |
| 左移 | <<<br>&= | R = A << B<br>R &= A | _mm_sll_si64<br>_mm_slli_si64<br>_mm_sll_pi32<br>_mm_slli_pi32<br>_mm_sll_pi16<br>_mm_slli_pi16 |
| 右移 | >><br>R = A >> B<br>R >>= A | _mm_srl_si64 | |

<!-- ==== PAGE 495 ==== -->


| 操作 | 符号 | 语法用法 | 内建函数 |
| ---- | ---- | ---- | ---- |
| 右移 | >> | R = A >> B<br>R >>= A | _mm_srli_si64<br>_mm_srl_pi32<br>_mm_srli_pi32<br>_mm_srl_pi16<br>_mm_srli_pi16<br>_mm_sra_pi32<br>_mm_srai_pi32<br>_mm_sra_pi16<br>_mm_srai_pi16 |

##### 移位运算符重载

带符号数据类型的右移操作使用算术移位。所有无符号和中间类对应逻辑移位。下表列出了返回类型如何由第一个参数类型确定：

| 选项 | R | 右移 | 左移 | A | B |
| ---- | ---- | ---- | ---- | ---- | ---- |
| 逻辑 | I64vec1 | >><br>>> = | <<<br><<= | I64vec1 A; | I64vec1 B; |
| 逻辑 | I32vec2 | >><br>>> = | <<<br><<= | I32vec2 A | I32vec2 B; |
| 算术 | Is32vec2 | >><br>>> = | <<<br><<= | Is32vec2 A | I[s\|u][N]vec[N] B; |
| 逻辑 | Iu32vec2 | >><br>>> = | <<<br><<= | Iu32vec2 A | I[s\|u][N]vec[N] B; |
| 逻辑 | I16vec4 | >><br>>> = | <<<br><<= | I16vec4 A | I16vec4 B |
| 算术 | Is16vec4 | >><br>>> = | <<<br><<= | Is16vec4 A | I[s\|u][N]vec[N] B; |
| 逻辑 | Iu16vec4 | >><br>>> = | <<<br><<= | Iu16vec4 A | I[s\|u][N]vec[N] B; |

#### 比较运算符

相等和不相等比较操作数可以混合符号性，但大小必须相同。小于和大于的比较运算符必须具有相同的符号和大小。例如：

- 相等/不相等比较操作返回最近公共祖先：

```cpp
Iu8vec8 A;
Is8vec8 B;
```

<!-- ==== PAGE 496 ==== -->


```cpp
I8vec8 C;
C = cmpneq(A,B);
```

- 相等/不相等比较需要针对不同大小的元素进行类型转换：

```cpp
Iu8vec8 A, C;
Is16vec4 B;
C = cmpeq(A,(Iu8vec8)B);
```

- 小于和大于比较需要针对符号或大小差异进行类型转换：

```cpp
Iu16vec4 A;
Is16vec4 B, C;
C = cmpge((Is16vec4)A,B);
C = cmpgt(B,C);
```

##### 不相等比较符号及对应内建函数

| 比较运算符 | 语法 | 内建函数 |
| ---- | ---- | ---- |
| 相等 | cmpeq<br>R = cmpeq(A, B) | _mm_cmpeq_pi32<br>_mm_cmpeq_pi16<br>_mm_cmpeq_pi8 |
| 不相等 | cmpneq<br>R = cmpneq(A, B) | _mm_cmpeq_pi32<br>_mm_cmpeq_pi16<br>_mm_cmpeq_pi8<br>_mm_andnot_si64 |
| 大于 | cmpgt<br>R = cmpgt(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8 |
| 大于或等于 | cmpge<br>R = cmpge(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8<br>_mm_andnot_si64 |
| 小于 | cmplt<br>R = cmplt(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8 |
| 小于或等于 | cmple<br>R = cmple(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8<br>_mm_andnot_si64 |

##### 比较运算符重载

比较运算符有一个限制，即操作数的大小和符号必须如下表所列。
<!-- ==== PAGE 497 ==== -->


| R | 比较运算符 | 操作数 A | 操作数 B |
| --- | --- | --- | --- |
| I32vec2 R | cmpeq | I[s\|u]32vec2 B | I[s\|u]32vec2 B |
| I16vec4 R | cmpne | I[s\|u]16vec4 B | I[s\|u]16vec4 B |
| I8vec8 R |  | I[s\|u]8vec8 B | I[s\|u]8vec8 B |
| I32vec2 R | cmpgt | Is32vec2 B | Is32vec2 B |
| I16vec4 R | cmpge | Is16vec4 B | Is16vec4 B |
| I8vec8 R | cmplt | Is8vec8 B | Is8vec8 B |
|  | cmple |  |  |

### 条件选择运算符（Conditional Select Operators）

对于条件选择操作数，第三个和第四个操作数决定返回的类型。若第三、第四个操作数大小相同但符号不同，则返回最近公共祖先数据类型。例如：

- 若第三、第四个操作数大小相同但符号不同，则返回最近公共祖先数据类型：

```cpp
I16vec4 R = select_neq(Is16vec4, Is16vec4, Is16vec4, Iu16vec4);
```

- 相等条件选择：

```cpp
R0 := (A0 == B0) ? C0 : D0;
R1 := (A1 == B1) ? C1 : D1;
R2 := (A2 == B2) ? C2 : D2;
R3 := (A3 == B3) ? C3 : D3;
```

- 不相等条件选择：

```cpp
R0 := (A0 != B0) ? C0 : D0;
R1 := (A1 != B1) ? C1 : D1;
R2 := (A2 != B2) ? C2 : D2;
R3 := (A3 != B3) ? C3 : D3;
```

### 条件选择符号及对应内建函数（Conditional Select Symbols and Corresponding Intrinsics）

下表列出了条件选择符号及其对应的内建函数：

| 条件选择运算符 | 语法 | 对应内建函数 | 附加内建函数（适用于所有） |
| --- | --- | --- | --- |
| 相等（Equality） | select_eq | `R = select_eq(A, B, C, D)` | `_mm_cmpeq_pi32` | `_mm_and_si64` |
|  |  |  | `_mm_cmpeq_pi16` | `_mm_or_si64` |
|  |  |  | `_mm_cmpeq_pi8` | `_mm_andnot_si64` |
| 不相等（Inequality） | select_neq | `R = select_neq(A, B, C, D)` | `_mm_cmpeq_pi32` |  |
|  |  |  | `_mm_cmpeq_pi16` |  |
|  |  |  | `_mm_cmpeq_pi8` |  |

<!-- ==== PAGE 498 ==== -->


| 条件选择运算符 | 语法 | 对应内建函数 | 附加内建函数（适用于所有） |
| --- | --- | --- | --- |
| 大于（Greater Than） | select_gt | `R = select_gt(A, B, C, D)` | `_mm_cmpgt_pi32` |  |
|  |  |  | `_mm_cmpgt_pi16` |  |
|  |  |  | `_mm_cmpgt_pi8` |  |
| 大于或等于（Greater Than or Equal To） | select_ge | `R = select_gt(A, B, C, D)` | `_mm_cmpge_pi32` |  |
|  |  |  | `_mm_cmpge_pi16` |  |
|  |  |  | `_mm_cmpge_pi8` |  |
| 小于（Less Than） | select_lt | `R = select_lt(A, B, C, D)` | `_mm_cmplt_pi32` |  |
|  |  |  | `_mm_cmplt_pi16` |  |
|  |  |  | `_mm_cmplt_pi8` |  |
| 小于或等于（Less Than or Equal To） | select_le | `R = select_le(A, B, C, D)` | `_mm_cmple_pi32` |  |
|  |  |  | `_mm_cmple_pi16` |  |
|  |  |  | `_mm_cmple_pi8` |  |

### 条件选择运算符重载（Conditional Select Operator Overloading）

所有条件选择操作数必须具有相同大小。返回数据类型是操作数 C 和 D 的最近公共祖先。对于使用大于或小于运算的条件选择操作，第一和第二个操作数必须按下表列为有符号类型：

| R | 比较运算符 | A 和 B | C | D |
| --- | --- | --- | --- | --- |
| I32vec2 R | select_eq | I[s\|u]32vec2 | I[s\|u]32vec2 | I[s\|u]32vec2 |
| I16vec4 R | select_ne | I[s\|u]16vec4 | I[s\|u]16vec4 | I[s\|u]16vec4 |
| I8vec8 R |  | I[s\|u]8vec8 | I[s\|u]8vec8 | I[s\|u]8vec8 |
| I32vec2 R | select_gt | Is32vec2 | Is32vec2 | Is32vec2 |
| I16vec4 R | select_ge | Is16vec4 | Is16vec4 | Is16vec4 |
| I8vec8 R | select_lt | Is8vec8 | Is8vec8 | Is8vec8 |
|  | select_le |  |  |  |

### 条件选择运算符返回值映射（Conditional Select Operator Return Value Mapping）

下表列出了任意元素数量下从 R0 到 R7 的返回值映射。当返回值少于四个时，同样适用相同的返回值映射。

| 返回值 | A 操作数 | 可用运算符 | B 操作数 | C 和 D 操作数 |
| --- | --- | --- | --- | --- |
| R0:= | A0 | == != > >= < <= | B0 | C0 : D0; |
| R1:= | A0 | == != > >= < <= | B0 | C1 : D1; |

<!-- ==== PAGE 499 ==== -->


| 返回值 | A 操作数 | 可用运算符 | B 操作数 | C 和 D 操作数 |
| --- | --- | --- | --- | --- |
| R2:= | A0 | == != > >= < <= | B0 | C2 : D2; |
| R3:= | A0 | == != > >= < <= | B0 | C3 : D3; |
| R4:= | A0 | == != > >= < <= | B0 | C4 : D4; |
| R5:= | A0 | == != > >= < <= | B0 | C5 : D5; |
| R6:= | A0 | == != > >= < <= | B0 | C6 : D6; |
| R7:= | A0 | == != > >= < <= | B0 | C7 : D7; |

### 调试运算（Debug Operations）

调试运算不映射到任何 MMX™ 指令的编译器内建函数（intrinsics）。它们仅用于调试程序。使用这些运算可能导致性能损失，因此除调试外不应使用。

### 输出示例（Output Examples）

- A 的四个 32 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is32vec4 A;
cout << Iu32vec4 A;
cout << hex << Iu32vec4 A; /* 以十六进制格式打印 */
"[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的两个 32 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is32vec2 A;
cout << Iu32vec2 A;
cout << hex << Iu32vec2 A; /* 以十六进制格式打印 */
"[1]:A1 [0]:A0"
```

对应内建函数：无

- A 的八个 16 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is16vec8 A;
cout << Iu16vec8 A;
cout << hex << Iu16vec8 A; /* 以十六进制格式打印 */
"[7]:A7 [6]:A6 [5]:A5 [4]:A4 [3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

<!-- ==== PAGE 500 ==== -->


对应内建函数：无

- A 的四个 16 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is16vec4 A;
cout << Iu16vec4 A;
cout << hex << Iu16vec4 A; /* 以十六进制格式打印 */
"[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的十六个 8 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is8vec16 A; cout << Iu8vec16 A; cout << hex << Iu8vec8 A;
/* 以十六进制格式而非十进制格式打印 */
"[15]:A15 [14]:A14 [13]:A13 [12]:A12 [11]:A11 [10]:A10 [9]:A9 [8]:A8 [7]:A7 [6]:A6 [5]:A5 [4]:A4
[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的八个 8 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is8vec8 A; cout << Iu8vec8 A;cout << hex << Iu8vec8 A;
/* 以十六进制格式而非十进制格式打印 */
"[7]:A7 [6]:A6 [5]:A5 [4]:A4 [3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

### 元素访问运算符（Element Access Operators）

访问并读取 A 的第 i 个元素。如果启用了 DEBUG 且用户试图访问 A 之外的元素，将打印一条诊断信息并中止程序。

对应内建函数：无

示例：

```cpp
int R = Is64vec2 A[i];
unsigned int R = Iu64vec2 A[i];
int R = Is32vec4 A[i];
unsigned int R = Iu32vec4 A[i];
int R = Is32vec2 A[i];
unsigned int R = Iu32vec2 A[i];
short R = Is16vec8 A[i];
unsigned short R = Iu16vec8 A[i];
short R = Is16vec4 A[i];
unsigned short R = Iu16vec4 A[i];
signed char R = Is8vec16 A[i];
unsigned char R = Iu8vec16 A[i];
signed char R = Is8vec8 A[i];
unsigned char R = Iu8vec8 A[i];
```

### 元素赋值运算符（Element Assignment Operators）

将 R 赋值给 A 的第 i 个元素。如果启用了 DEBUG 且用户试图将值赋给 A 之外的元素，将打印一条诊断信息并中止程序。

对应内建函数：无

<!-- ==== PAGE 501 ==== -->


示例：

```cpp
Is64vec2 A[i] = int R;
Is32vec4 A[i] = int R;
Iu32vec4 A[i] = unsigned int R;
Is32vec2 A[i] = int R;
Iu32vec2 A[i] = unsigned int R;
Is16vec8 A[i] = short R;
Iu16vec8 A[i] = unsigned short R;
Is16vec4 A[i] = short R;
Iu16vec4 A[i] = unsigned short R;
Is8vec16 A[i] = signed char R;
Iu8vec16 A[i] = unsigned char R;
Is8vec8 A[i] = signed char R;
Iu8vec8 A[i] = unsigned char R;
```

### 解包运算符（Unpack Operators）

- 将 A 高半部分的 64 位值与 B 高半部分的 64 位值交错：

```cpp
I64vec2 unpack_high(I64vec2 A, I64vec2 B);
Is64vec2 unpack_high(Is64vec2 A, Is64vec2 B);
Iu64vec2 unpack_high(Iu64vec2 A, Iu64vec2 B);
R0 = A1;
R1 = B1;
```

对应内建函数：`_mm_unpackhi_epi64`

- 将 A 高半部分的两个 32 位值与 B 高半部分的两个 32 位值交错：

```cpp
I32vec4 unpack_high(I32vec4 A, I32vec4 B);
Is32vec4 unpack_high(Is32vec4 A, Is32vec4 B);
Iu32vec4 unpack_high(Iu32vec4 A, Iu32vec4 B);
R0 = A1;
R1 = B1;
R2 = A2;
R3 = B2;
```

对应内建函数：`_mm_unpackhi_epi32`

- 将 A 高半部分的 32 位值与 B 高半部分的 32 位值交错：

```cpp
I32vec2 unpack_high(I32vec2 A, I32vec2 B);
Is32vec2 unpack_high(Is32vec2 A, Is32vec2 B);
Iu32vec2 unpack_high(Iu32vec2 A, Iu32vec2 B);
R0 = A1;
R1 = B1;
```

对应内建函数：`_mm_unpackhi_pi32`

- 将 A 高半部分的四个 16 位值与 B 高半部分的两个 16 位值交错：

```cpp
I16vec8 unpack_high(I16vec8 A, I16vec8 B);
Is16vec8 unpack_high(Is16vec8 A, Is16vec8 B);
Iu16vec8 unpack_high(Iu16vec8 A, Iu16vec8 B);
R0 = A2;
R1 = B2;
R2 = A3;
R3 = B3;
```

<!-- ==== PAGE 502 ==== -->


对应内建函数：`_mm_unpackhi_epi16`

- 将 A 高半部分的两个 16 位值与 B 高半部分的两个 16 位值交错：

```cpp
I16vec4 unpack_high(I16vec4 A, I16vec4 B);
Is16vec4 unpack_high(Is16vec4 A, Is16vec4 B);
Iu16vec4 unpack_high(Iu16vec4 A, Iu16vec4 B);
R0 = A2;R1 = B2;
R2 = A3;R3 = B3;
```

对应内建函数：`_mm_unpackhi_pi16`

- 将 A 高半部分的四个 8 位值与 B 高半部分的四个 8 位值交错：

```cpp
I8vec8 unpack_high(I8vec8 A, I8vec8 B);
Is8vec8 unpack_high(Is8vec8 A, Is8vec8 B);
Iu8vec8 unpack_high(Iu8vec8 A, Iu8vec8 B);
R0 = A4;
R1 = B4;
R2 = A5;
R3 = B5;
R4 = A6;
R5 = B6;
R6 = A7;
R7 = B7;
```

对应内建函数：`_mm_unpackhi_pi8`

- 将 A 高半部分的十六个 8 位值与 B 高半部分的四个 8 位值交错：

```cpp
I8vec16 unpack_high(I8vec16 A, I8vec16 B);
Is8vec16 unpack_high(Is8vec16 A, Is8vec16 B);
Iu8vec16 unpack_high(Iu8vec16 A, Iu8vec16 B);
R0 = A8;
R1 = B8;
R2 = A9;
R3 = B9;
R4 = A10;
R5 = B10;
R6 = A11;
R7 = B11;
R8 = A12;
R8 = B12;
R2 = A13;
R3 = B13;
R4 = A14;
R5 = B14;
R6 = A15;
R7 = B15;
```

对应内建函数：`_mm_unpackhi_epi16`

- 将 A 低半部分的 32 位值与 B 低半部分的 32 位值交错：

```cpp
R0 = A0;
R1 = B0;
```

对应内建函数：`_mm_unpacklo_epi32`

<!-- ==== PAGE 503 ==== -->


- 将 A 低半部分的 64 位值与 B 低半部分的 64 位值交错：

```cpp
I64vec2 unpack_low(I64vec2 A, I64vec2 B);
Is64vec2 unpack_low(Is64vec2 A, Is64vec2 B);
Iu64vec2 unpack_low(Iu64vec2 A, Iu64vec2 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
```

对应内建函数：`_mm_unpacklo_epi32`

- 将 A 低半部分的两个 32 位值与 B 低半部分的两个 32 位值交错：

```cpp
I32vec4 unpack_low(I32vec4 A, I32vec4 B);
Is32vec4 unpack_low(Is32vec4 A, Is32vec4 B);
Iu32vec4 unpack_low(Iu32vec4 A, Iu32vec4 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
```

对应内建函数：`_mm_unpacklo_epi32`

- 将 A 低半部分的 32 位值与 B 低半部分的 32 位值交错：

```cpp
I32vec2 unpack_low(I32vec2 A, I32vec2 B);
Is32vec2 unpack_low(Is32vec2 A, Is32vec2 B);
Iu32vec2 unpack_low(Iu32vec2 A, Iu32vec2 B);
R0 = A0;
R1 = B0;
```

对应内建函数：`_mm_unpacklo_pi32`

- 将 A 低半部分的两个 16 位值与 B 低半部分的两个 16 位值交错：

```cpp
I16vec8 unpack_low(I16vec8 A, I16vec8 B);
Is16vec8 unpack_low(Is16vec8 A, Is16vec8 B);
Iu16vec8 unpack_low(Iu16vec8 A, Iu16vec8 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
R4 = A2;
R5 = B2;
R6 = A3;
R7 = B3;
```

对应内建函数：`_mm_unpacklo_epi16`

- 将 A 低半部分的两个 16 位值与 B 低半部分的两个 16 位值交错：

```cpp
I16vec4 unpack_low(I16vec4 A, I16vec4 B);
Is16vec4 unpack_low(Is16vec4 A, Is16vec4 B);
Iu16vec4 unpack_low(Iu16vec4 A, Iu16vec4 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
```

<!-- ==== PAGE 504 ==== -->


对应内建函数：`_mm_unpacklo_pi16`

- 将 A 低半部分的四个 8 位值与 B 低半部分的四个 8 位值交错：

```cpp
I8vec16 unpack_low(I8vec16 A, I8vec16 B);
Is8vec16 unpack_low(Is8vec16 A, Is8vec16 B);
Iu8vec16 unpack_low(Iu8vec16 A, Iu8vec16 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
R4 = A2;
R5 = B2;
R6 = A3;
R7 = B3;
R8 = A4;
R9 = B4;
R10 = A5;
R11 = B5;
R12 = A6;
R13 = B6;
R14 = A7;
R15 = B7;
```

对应内建函数：`_mm_unpacklo_epi8`

- 将 A 低半部分的四个 8 位值与 B 低半部分的四个 8 位值交错：

```cpp
I8vec8 unpack_low(I8vec8 A, I8vec8 B);
Is8vec8 unpack_low(Is8vec8 A, Is8vec8 B);
Iu8vec8 unpack_low(Iu8vec8 A, Iu8vec8 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
R4 = A2;
R5 = B2;
R6 = A3;
R7 = B3;
```

对应内建函数：`_mm_unpacklo_pi8`

### 打包运算符（Pack Operators）

- 将 A 和 B 中的八个 32 位值以有符号饱和方式打包为八个 16 位值：

```cpp
Is16vec8 pack_sat(Is32vec2 A,Is32vec2 B);
```

对应内建函数：`_mm_packs_epi32`

- 将 A 和 B 中的四个 32 位值以有符号饱和方式打包为八个 16 位值：

```cpp
Is16vec4 pack_sat(Is32vec2 A,Is32vec2 B);
```

对应内建函数：`_mm_packs_pi32`

- 将 A 和 B 中的十六个 16 位值以有符号饱和方式打包为十六个 8 位值：

```cpp
Is8vec16 pack_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packs_epi16`

<!-- ==== PAGE 505 ==== -->


- 将 A 和 B 中的八个 16 位值以有符号饱和方式打包为八个 8 位值：

```cpp
Is8vec8 pack_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packs_pi16`

- 将 A 和 B 中的十六个 16 位值以无符号饱和方式打包为十六个 8 位值：

```cpp
Iu8vec16 packu_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packus_epi16`

- 将 A 和 B 中的八个 16 位值以无符号饱和方式打包为八个 8 位值：

```cpp
Iu8vec8 packu_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packs_pu16`

### 清除 MMX™ 状态运算符（Clear MMX™ State Operator）

清空 MMX™ 寄存器并清除 MMX 状态。请阅读使用 EMMS 指令内建函数的指南。

```cpp
void empty(void);
```

对应内建函数：`_mm_empty`

## Intel® 流式 SIMD 扩展的整数函数（Integer Functions for Intel® Streaming SIMD Extensions）

本主题包含有关 Intel® 流式 SIMD 扩展（Intel® SSE）整数函数的信息。

注意：您必须包含 fvec.h 头文件。

- 计算 A 和 B 中相应有符号整数字的逐元素最大值：

```cpp
Is16vec4 simd_max(Is16vec4 A, Is16vec4 B);
```

对应内建函数为：`_mm_max_pi16`

- 计算 A 和 B 中相应有符号整数字的逐元素最小值：

```cpp
Is16vec4 simd_min(Is16vec4 A, Is16vec4 B);
```

对应内建函数为：`_mm_min_pi16`

- 计算 A 和 B 中相应无符号字节的逐元素最大值：

```cpp
Iu8vec8 simd_max(Iu8vec8 A, Iu8vec8 B);
```

对应内建函数为：`_mm_max_pu8`

- 计算 A 和 B 中相应无符号字节的逐元素最小值：

```cpp
Iu8vec8 simd_min(Iu8vec8 A, Iu8vec8 B);
```

对应内建函数为：`_mm_min_pu8`

- 从 A 中各字节的最高有效位创建一个 8 位掩码：

```cpp
int move_mask(I8vec8 A);
```

对应内建函数为：`_mm_movemask_pi8`

- 将 A 的字节元素有条件地存储到地址 p。选择器 B 中每个字节的最高位决定 A 中相应字节是否会被存储：

```cpp
void mask_move(I8vec8 A, I8vec8 B, signed char *p);
```

对应内建函数为：`_mm_maskmove_si64`

<!-- ==== PAGE 506 ==== -->


- 将 A 中的数据存储到地址 p，而不污染缓存。A 可以是任意 Ivec 类型：

```cpp
void store_nta(__m64 *p, M64 A);
```

对应内建函数为：`_mm_stream_pi`

- 计算 A 和 B 中相应无符号 8 位整数的逐元素平均值：

```cpp
Iu8vec8 simd_avg(Iu8vec8 A, Iu8vec8 B);
```

对应内建函数为：`_mm_avg_pu8`

- 计算 A 和 B 中相应无符号 16 位整数的逐元素平均值：

```cpp
Iu16vec4 simd_avg(Iu16vec4 A, Iu16vec4 B)
```

对应内建函数为：`_mm_avg_pu16`

## Fvec 与 Ivec 之间的转换（Conversions between Fvec and Ivec）

- 将 A 的低位双精度浮点值截断转换为 32 位整数：

```cpp
int F64vec2ToInt(F64vec42 A);
r := (int)A0;
```

- 将 A 的四个浮点值转换为两个最低有效双精度浮点值：

```cpp
F64vec2 F32vec4ToF64vec2(F32vec4 A);
r0 := (double)A0;
r1 := (double)A1;
```

- 将 A 的两个双精度浮点值转换为两个单精度浮点值：

```cpp
F32vec4 F64vec2ToF32vec4(F64vec2 A);
r0 := (float)A0;
r1 := (float)A1;
```

- 将 B 中的有符号整数转换为双精度浮点值，并将 A 的上部双精度值透传到结果中：

```cpp
F64vec2 InttoF64vec2(F64vec2 A, int B);
r0 := (double)B;
r1 := A1;
```

- 将 A 的低位浮点值截断转换为 32 位整数：

```cpp
int F32vec4ToInt(F32vec4 A);
r := (int)A0;
```

- 将 A 的两个低位浮点值截断转换为两个 32 位整数，并以打包形式返回这些整数：

```cpp
Is32vec2 F32vec4ToIs32vec2 (F32vec4 A);
r0 := (int)A0;
r1 := (int)A1;
```

- 将 32 位整数值 B 转换为浮点值；上部三个浮点值从 A 透传：

```cpp
F32vec4 IntToF32vec4(F32vec4 A, int B);
r0 := (float)B;
```

<!-- ==== PAGE 507 ==== -->


```cpp
r1 := A1;
r2 := A2;
r3 := A3;
```

- 将 B 中打包形式的两个 32 位整数值转换为两个浮点值；上部两个浮点值从 A 透传：

```cpp
F32vec4 Is32vec2ToF32vec4(F32vec4 A, Is32vec2 B);
r0 := (float)B0;
r1 := (float)B1;
r2 := A2;
r3 := A3;
```

## 浮点向量类（Floating-Point Vector Classes）

浮点向量类 F64vec2、F32vec4 和 F32vec1 提供了对 SIMD 运算的接口。类规范如下：

- `F64vec2 A(double x, double y);`
- `F32vec4 A(float z, float y, float x, float w);`
- `F32vec1 B(float w);`

打包的浮点输入值按如下表所示，最右侧的值最低。

### 单精度浮点元素

### Fvec 语法与记法（Fvec Syntax and Notation）

本参考对语法和返回值使用以下约定。

#### Fvec 类语法记法（Fvec Classes Syntax Notation）

Fvec 类使用以下语法约定之一，其中：

- `[operator]` 是一个运算符（例如 &、| 或 ^）
- `[Fvec_Class]` 是任意 Fvec 类（F64vec2、F32vec4 或 F32vec1）
- R、A、B 是指示类型的已声明 Fvec 变量

##### 语法约定一（Syntax Convention One）

<!-- ==== PAGE 508 ==== -->


语法：

```cpp
[Fvec_Class] R = [Fvec_Class] A [operator][Ivec_Class] B;
```

示例：

```cpp
F64vec2 R = F64vec2 A & F64vec2 B;
```

##### 语法约定二（Syntax Convention Two）

语法：

```cpp
[Fvec_Class] R = [operator]([Fvec_Class] A,[Fvec_Class] B);
```

示例：

```cpp
F64vec2 R = andnot(F64vec2 A, F64vec2 B);
```

##### 语法约定三（Syntax Convention Three）

语法：

```cpp
[Fvec_Class] R [operator]= [Fvec_Class] A;
```

示例：

```cpp
F64vec2 R &= F64vec2 A;
```

#### 返回值记法（Return Value Notation）

由于 Fvec 类具有打包元素，返回值通常遵循下表所列的约定。F32vec4 返回四个单精度浮点值（R0、R1、R2 和 R3）；F64vec2 返回两个双精度浮点值，F32vec1 返回最低的单精度浮点值（R0）。

| 语法约定一示例 | 语法约定二示例 | 语法约定三示例 | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- |
| `R0 := A0 & B0;` | `R0 := A0 andnot B0;` | `R0 &= A0;` | x | x | x |
| `R1 := A1 & B1;` | `R1 := A1 andnot B1;` | `R1 &= A1;` | x | x | N/A |
| `R2 := A2 & B2;` | `R2 := A2 andnot B2;` | `R2 &= A2;` | x | N/A | N/A |
| `R3 := A3 & B3` | `R3 := A3 andnot B3;` | `R3 &= A3;` | x | N/A | N/A |

### 数据对齐（Data Alignment）

使用 Intel® 流式 SIMD 扩展的内存运算应尽可能在 16 字节对齐的数据上执行。使用 Intel® 高级矢量扩展的内存运算应尽可能在 32 字节对齐的数据上执行。

F32vec4 和 F64vec2 对象变量默认正确对齐。请注意，浮点数组不会自动对齐。要获得 16 字节对齐，可以使用 alignment __declspec：

```cpp
__declspec( align(16) ) float A[4];
```

<!-- ==== PAGE 509 ==== -->


### 转换（Conversions）

所有 Fvec 对象变量都可以隐式转换为 __m128 数据类型。例如，对 F32vec4 或 F32vec1 对象变量执行的计算结果可以赋值给 __m128 数据类型：

```cpp
__m128d mm = A & B; /* 其中 A,B 是 F64vec2 对象变量 */
__m128 mm = A & B; /* 其中 A,B 是 F32vec4 对象变量 */
__m128 mm = A & B; /* 其中 A,B 是 F32vec1 对象变量 */
```

### 构造函数与初始化（Constructors and Initialization）

下表显示了如何使用 Fvec 类创建和初始化 F32vec 对象。

#### 构造函数声明（Constructor Declaration）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `F64vec2 A;` | N/A | N/A |
| `F32vec4 B;` | N/A | N/A |
| `F32vec1 C;` | N/A | N/A |

#### __m128 对象初始化（__m128 Object Initialization）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `F64vec2 A(__m128d mm);` | N/A | N/A |
| `F32vec4 B(__m128 mm);` | N/A | N/A |
| `F32vec1 C(__m128 mm);` | N/A | N/A |

#### 双精度初始化（Double Initialization）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `/* 初始化两个双精度值。 */` | `_mm_set_pd` | `A0 := d0;` |
| `F64vec2 A(double d0, double d1);` |  | `A1 := d1;` |
| `F64vec2 A = F64vec2(double d0, double d1);` |  |  |
| `F64vec2 A(double d0);` | `_mm_set1_pd` | `A0 := d0;` |
| `/* 用同一个双精度值初始化两个返回值。 */` |  | `A1 := d0;` |

#### 浮点初始化（Float Initialization）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `F32vec4 A(float f3, float f2, float f1, float f0);` | `_mm_set_ps` | `A0 := f0;` |
| `F32vec4 A = F32vec4(float f3, float f2, float f1, float f0);` |  | `A1 := f1;` |
|  |  | `A2 := f2;` |
|  |  | `A3 := f3;` |
| `F32vec4 A(float f0);` | `_mm_set1_ps` | `A0 := f0;` |
|  |  | `A1 := f0;` |

<!-- ==== PAGE 510 ==== -->


| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `/* 用同一个浮点值初始化所有返回值。 */` |  | `A2 := f0;` |
|  |  | `A3 := f0;` |
| `F32vec4 A(double d0);` | `_mm_set1_ps(d)` | `A0 := d0;` |
| `/* 用同一个双精度值初始化所有返回值。 */` |  | `A1 := d0;` |
|  |  | `A2 := d0;` |
|  |  | `A3 := d0;` |
| `F32vec1 A(double d0);` | `_mm_set_ss(d)` | `A0 := d0;` |
| `/* 用 d0 初始化 A 的最低值，其他值初始化为 0。 */` |  | `A1 := 0;` |
|  |  | `A2 := 0;` |
|  |  | `A3 := 0;` |
| `F32vec1 B(float f0);` | `_mm_set_ss` | `B0 := f0;` |
| `/* 用 f0 初始化 B 的最低值，其他值初始化为 0。 */` |  | `B1 := 0;` |
|  |  | `B2 := 0;` |
|  |  | `B3 := 0;` |
| `F32vec1 B(int I);` | `_mm_cvtsi32_ss` | `B0 := f0;` |
| `/* 用 f0 初始化 B 的最低值，其他值未定义。 */` |  | `B1 := {}` |
|  |  | `B2 := {}` |
|  |  | `B3 := {}` |

### 算术运算符（Arithmetic Operators）

下表列出了 Fvec 类的算术运算符及通用语法。这些运算符分为标准运算和高级运算，将在本节后面更详细地介绍。

#### 标准算术运算符（Standard Arithmetic Operators）

| 运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| 加法（Addition） | + | `R = A + B;` |
|  | += | `R += A;` |
| 减法（Subtraction） | - | `R = A - B;` |
|  | -= | `R -= A;` |
| 乘法（Multiplication） | * | `R = A * B;` |
|  | *= | `R *= A;` |
| 除法（Division） | / | `R = A / B;` |
|  | /= | `R /= A;` |

#### 高级算术运算符（Advanced Arithmetic Operators）

| 运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| 平方根（Square Root） | sqrt | `R = sqrt(A);` |
| 倒数（牛顿-拉弗森法）（Reciprocal (Newton-Raphson)） | rcp | `R = rcp(A);` |
|  | rcp_nr | `R = rcp_nr(A);` |

<!-- ==== PAGE 511 ==== -->


| 运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| 平方根倒数（牛顿-拉弗森法）（Reciprocal Square Root (Newton-Raphson)） | rsqrt | `R = rsqrt(A);` |
|  | rsqrt_nr | `R = rsqrt_nr(A);` |

### 标准算术运算符用法（Standard Arithmetic Operator Usage）

以下两个表显示每个类别的标准算术运算符的返回值，这些运算符使用前面「返回值记法」一节中描述的语法风格。

#### 标准算术返回值映射（Standard Arithmetic Return Value Mapping）

| R | A | 运算符 | B | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- |
| R0:= | A0 | + - * / | B0 | X | X | X |
| R1:= | A1 | + - * / | B1 | X | X | N/A |
| R2:= | A2 | + - * / | B2 | X | N/A | N/A |
| R3:= | A3 | + - * / | B3 | X | N/A | N/A |

#### 带赋值的算术返回值映射（Arithmetic with Assignment Return Value Mapping）

| R | 运算符 | A | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- |
| R0:= | += -= *= /= | A0 | X | X | X |
| R1:= | += -= *= /= | A1 | X | X | N/A |
| R2:= | += -= *= /= | A2 | X | N/A | N/A |
| R3:= | += -= *= /= | A3 | X | N/A | N/A |

#### Fvec 类的标准算术运算（Standard Arithmetic Operations for Fvec Classes）

此表列出了标准算术运算符的语法和内建函数。

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 加法 | 4 个浮点值 | `F32vec4 R = F32vec4 A + F32vec4 B;` | `_mm_add_ps` |
|  |  | `F32vec4 R += F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A + F32vec2 B;` | `_mm_add_pd` |
|  |  | `F64vec2 R += F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A + F32vec1 B;` | `_mm_add_ss` |
|  |  | `F32vec1 R += F32vec1 A;` |  |

<!-- ==== PAGE 512 ==== -->


| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 减法 | 4 个浮点值 | `F32vec4 R = F32vec4 A - F32vec4 B;` | `_mm_sub_ps` |
|  |  | `F32vec4 R -= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R - F64vec2 A + F32vec2 B;` | `_mm_sub_pd` |
|  |  | `F64vec2 R -= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A - F32vec1 B;` | `_mm_sub_ss` |
|  |  | `F32vec1 R -= F32vec1 A;` |  |
| 乘法 | 4 个浮点值 | `F32vec4 R = F32vec4 A * F32vec4 B;` | `_mm_mul_ps` |
|  |  | `F32vec4 R *= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A * F364vec2 B;` | `_mm_mul_pd` |
|  |  | `F64vec2 R *= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A * F32vec1 B;` | `_mm_mul_ss` |
|  |  | `F32vec1 R *= F32vec1 A;` |  |
| 除法 | 4 个浮点值 | `F32vec4 R = F32vec4 A / F32vec4 B;` | `_mm_div_ps` |
|  |  | `F32vec4 R /= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A / F64vec2 B;` | `_mm_div_pd` |
|  |  | `F64vec2 R /= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A / F32vec1 B;` | `_mm_div_ss` |
|  |  | `F32vec1 R /= F32vec1 A;` |  |

### 高级算术运算符用法（Advanced Arithmetic Operator Usage）

#### 高级算术返回值映射（Advanced Arithmetic Return Value Mapping）

下表显示了高级算术运算符的返回值类别，这些运算符使用前面「返回值记法」一节中描述的语法风格。

<!-- ==== PAGE 513 ==== -->


| R | 运算符 | A | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- |
| R0:= | sqrt | A0 | X | X | X |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| R1:= | sqrt | A1 | X | X | N/A |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| R2:= | sqrt | A2 | X | N/A | N/A |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| R3:= | sqrt | A3 | X | N/A | N/A |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| f := | add_horizontal (A0 + A1 + A2 + A3) |  | X | N/A | N/A |
| d := | add_horizontal (A0 + A1) |  | N/A | X | N/A |

#### Fvec 类的高级算术运算（Advanced Arithmetic Operations for Fvec Classes）

下表展示了高级算术运算符的示例。

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 平方根 | 4 个浮点值 | `F32vec4 R = sqrt(F32vec4 A);` | `_mm_sqrt_ps` |
|  | 2 个双精度值 | `F64vec2 R = sqrt(F64vec2 A);` | `_mm_sqrt_pd` |
|  | 1 个浮点值 | `F32vec1 R = sqrt(F32vec1 A);` | `_mm_sqrt_ss` |
| 倒数 | 4 个浮点值 | `F32vec4 R = rcp(F32vec4 A);` | `_mm_rcp_ps` |
|  | 2 个双精度值 | `F64vec2 R = rcp(F64vec2 A);` | `_mm_rcp_pd` |
|  | 1 个浮点值 | `F32vec1 R = rcp(F32vec1 A);` | `_mm_rcp_ss` |
| 平方根倒数 | 4 个浮点值 | `F32vec4 R = rsqrt(F32vec4 A);` | `_mm_rsqrt_ps` |
|  | 2 个双精度值 | `F64vec2 R = rsqrt(F64vec2 A);` | `_mm_rsqrt_pd` |
|  | 1 个浮点值 | `F32vec1 R = rsqrt(F32vec1 A);` | `_mm_rsqrt_ss` |

<!-- ==== PAGE 514 ==== -->


| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 倒数牛顿-拉弗森法 | 4 个浮点值 | `F32vec4 R = rcp_nr(F32vec4 A);` | `_mm_sub_ps` |
|  |  |  | `_mm_add_ps` |
|  |  |  | `_mm_mul_ps` |
|  |  |  | `_mm_rcp_ps` |
|  | 2 个双精度值 | `F64vec2 R = rcp_nr(F64vec2 A);` | `_mm_sub_pd` |
|  |  |  | `_mm_add_pd` |
|  |  |  | `_mm_mul_pd` |
|  |  |  | `_mm_rcp_pd` |
|  | 1 个浮点值 | `F32vec1 R = rcp_nr(F32vec1 A);` | `_mm_sub_ss` |
|  |  |  | `_mm_add_ss` |
|  |  |  | `_mm_mul_ss` |
|  |  |  | `_mm_rcp_ss` |
| 平方根倒数牛顿-拉弗森法 | 4 个浮点值 | `F32vec4 R = rsqrt_nr(F32vec4 A);` | `_mm_sub_pd` |
|  |  |  | `_mm_mul_pd` |
|  |  |  | `_mm_rsqrt_ps` |
|  | 2 个双精度值 | `F64vec2 R = rsqrt_nr(F64vec2 A);` | `_mm_sub_pd` |
|  |  |  | `_mm_mul_pd` |
|  |  |  | `_mm_rsqrt_pd` |
|  | 1 个浮点值 | `F32vec1 R = rsqrt_nr(F32vec1 A);` | `_mm_sub_ss` |
|  |  |  | `_mm_mul_ss` |
|  |  |  | `_mm_rsqrt_ss` |
| 水平相加 | 1 个浮点值 | `float f = add_horizontal(F32vec4 A);` | `_mm_add_ss` |
|  |  |  | `_mm_shuffle_ss` |
|  | 1 个双精度值 | `double d = add_horizontal(F64vec2 A);` | `_mm_add_sd` |
|  |  |  | `_mm_shuffle_sd` |

### 最小值和最大值运算符（Minimum and Maximum Operators）

- 计算 A 和 B 的两个双精度浮点值的最小值。

```cpp
F64vec2 R = simd_min(F64vec2 A, F64vec2 B)
R0 := min(A0,B0);
R1 := min(A1,B1);
```

对应内建函数：`_mm_min_pd`

- 计算 A 和 B 的四个单精度浮点值的最小值。

```cpp
F32vec4 R = simd_min(F32vec4 A, F32vec4 B)
R0 := min(A0,B0);
R1 := min(A1,B1);
R2 := min(A2,B2);
R3 := min(A3,B3);
```

对应内建函数：`_mm_min_ps`

<!-- ==== PAGE 515 ==== -->


- 计算 A 和 B 的最低单精度浮点值的最小值。

```cpp
F32vec1 R = simd_min(F32vec1 A, F32vec1 B)
R0 := min(A0,B0);
```

对应内建函数：`_mm_min_ss`

- 计算 A 和 B 的两个双精度浮点值的最大值。

```cpp
F64vec2 simd_max(F64vec2 A, F64vec2 B)
R0 := max(A0,B0);
R1 := max(A1,B1);
```

对应内建函数：`_mm_max_pd`

- 计算 A 和 B 的四个单精度浮点值的最大值。

```cpp
F32vec4 R = simd_man(F32vec4 A, F32vec4 B)
R0 := max(A0,B0);
R1 := max(A1,B1);
R2 := max(A2,B2);
R3 := max(A3,B3);
```

对应内建函数：`_mm_max_ps`

- 计算 A 和 B 的最低单精度浮点值的最大值。

```cpp
F32vec1 simd_max(F32vec1 A, F32vec1 B)
R0 := max(A0,B0);
```

对应内建函数：`_mm_max_ss`

### 逻辑运算符（Logical Operators）

下表列出了 Fvec 类的逻辑运算符及通用语法。F32vec1 类的逻辑运算符仅使用较低的 32 位。

| 位运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| AND | & | `R = A & B;` |
|  | &= | `R &= A;` |
| OR | \| | `R = A \| B;` |
|  | \|= | `R \|= A;` |
| XOR | ^ | `R = A ^ B;` |
|  | ^= | `R ^= A;` |
| andnot | andnot | `R = andnot(A);` |

下表列出了标准逻辑运算符的语法及相应内建函数。请注意，F32vec1 类没有对应的标量内建函数，该类访问打包向量内建函数的较低 32 位。

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| AND | 4 个浮点值 | `F32vec4 & = F32vec4 A & F32vec4 B;` | `_mm_and_ps` |
|  |  | `F32vec4 & &= F32vec4 A;` |  |

<!-- ==== PAGE 516 ==== -->


| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A & F64vec2 B;` | `_mm_and_pd` |
|  |  | `F64vec2 R &= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A & F32vec1 B;` | `_mm_and_ps` |
|  |  | `F32vec1 R &= F32vec1 A;` |  |
| OR | 4 个浮点值 | `F32vec4 R = F32vec4 A \| F32vec4 B;` | `_mm_or_ps` |
|  |  | `F32vec4 R \|= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A \| F64vec2 B;` | `_mm_or_pd` |
|  |  | `F64vec2 R \|= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A \| F32vec1 B;` | `_mm_or_ps` |
|  |  | `F32vec1 R \|= F32vec1 A;` |  |
| XOR | 4 个浮点值 | `F32vec4 R = F32vec4 A ^ F32vec4 B;` | `_mm_xor_ps` |
|  |  | `F32vec4 R ^= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A ^ F64vec2 B;` | `_mm_xor_pd` |
|  |  | `F64vec2 R ^= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A ^ F32vec1 B;` | `_mm_xor_ps` |
|  |  | `F32vec1 R ^= F32vec1 A;` |  |
| ANDNOT | 2 个双精度值 | `F64vec2 R = andnot(F64vec2 A, F64vec2 B);` | `_mm_andnot_pd` |

### 比较运算符（Compare Operators）

本节中描述的运算符比较 A 和 B 的单精度浮点值。任意 Fvec 类的对象之间的比较返回被比较的相同类。

下表列出了 Fvec 类的比较运算符：

| 比较运算符 | 语法 |
| --- | --- |
| 相等（Equality） | cmpeq | `R = cmpeq(A, B)` |
| 不相等（Inequality） | cmpneq | `R = cmpneq(A, B)` |

<!-- ==== PAGE 517 ==== -->


| 比较运算符 | 语法 |
| --- | --- |
| 大于（Greater Than） | cmpgt | `R = cmpgt(A, B)` |
| 大于或等于（Greater Than or Equal To） | cmpge | `R = cmpge(A, B)` |
| 不大于（Not Greater Than） | cmpngt | `R = cmpngt(A, B)` |
| 不大于或等于（Not Greater Than or Equal To） | cmpnge | `R = cmpnge(A, B)` |
| 小于（Less Than） | cmplt | `R = cmplt(A, B)` |
| 小于或等于（Less Than or Equal To） | cmple | `R = cmple(A, B)` |
| 不小于（Not Less Than） | cmpnlt | `R = cmpnlt(A, B)` |
| 不小于或等于（Not Less Than or Equal To） | cmpnle | `R = cmpnle(A, B)` |

对于每个比较为真（true）的浮点值，掩码设置为 0xffffffff；比较为假（false）时设置为 0x00000000。下表显示了每个类别的比较运算符的返回值，这些运算符使用前面「返回值记法」一节中描述的语法：

| R | A | 运算符 | B | 若为真 | 若为假 | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0:= | A1 | cmp[eq \| lt \| le \| gt \| ge] | B1 | 0xffffffff | 0x000000 | X | X | X |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R1:= | A1 | cmp[eq \| lt \| le \| gt \| ge] | B2 | 0xffffffff | 0x000000 | X | X | N/A |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R2:= | A1 | cmp[eq \| lt \| le \| gt \| ge] | B3 | 0xffffffff | 0x000000 | X | N/A | N/A |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R3:= | A3 | cmp[eq \| lt \| le \| gt \| ge] | B3 | 0xffffffff | 0x000000 | X | N/A | N/A |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |

下表显示了比较运算符和内建函数的示例：

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 相等 | 4 个浮点值 | `F32vec4 R = cmpeq(F32vec4 A);` | `_mm_cmpeq_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpeq(F64vec2 A);` | `_mm_cmpeq_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpeq(F32vec1 A);` | `_mm_cmpeq_ss` |

<!-- ==== PAGE 518 ==== -->


| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 不相等 | 4 个浮点值 | `F32vec4 R = cmpneq(F32vec4 A);` | `_mm_cmpneq_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpneq(F64vec2 A);` | `_mm_cmpneq_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpneq(F32vec1 A);` | `_mm_cmpneq_ss` |
| 大于 | 4 个浮点值 | `F32vec4 R = cmpgt(F32vec4 A);` | `_mm_cmpgt_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpgt(F64vec42 A);` | `_mm_cmpgt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpgt(F32vec1 A);` | `_mm_cmpgt_ss` |
| 大于或等于 | 4 个浮点值 | `F32vec4 R = cmpge(F32vec4 A);` | `_mm_cmpge_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpge(F64vec2 A);` | `_mm_cmpge_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpge(F32vec1 A);` | `_mm_cmpge_ss` |
| 不大于 | 4 个浮点值 | `F32vec4 R = cmpngt(F32vec4 A);` | `_mm_cmpngt_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpngt(F64vec2 A);` | `_mm_cmpngt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpngt(F32vec1 A);` | `_mm_cmpngt_ss` |
| 不大于或等于 | 4 个浮点值 | `F32vec4 R = cmpnge(F32vec4 A);` | `_mm_cmpnge_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpnge(F64vec2 A);` | `_mm_cmpnge_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpnge(F32vec1 A);` | `_mm_cmpnge_ss` |
| 小于 | 4 个浮点值 | `F32vec4 R = cmplt(F32vec4 A);` | `_mm_cmplt_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmplt(F64vec2 A);` | `_mm_cmplt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmplt(F32vec1 A);` | `_mm_cmplt_ss` |
| 小于或等于 | 4 个浮点值 | `F32vec4 R = cmple(F32vec4 A);` | `_mm_cmple_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmple(F64vec2 A);` | `_mm_cmple_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmple(F32vec1 A);` | `_mm_cmple_pd` |
| 不小于 | 4 个浮点值 | `F32vec4 R = cmpnlt(F32vec4 A);` | `_mm_cmpnlt_ps` |

<!-- ==== PAGE 519 ==== -->


| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 2 个双精度值 | `F64vec2 R = cmpnlt(F64vec2 A);` | `_mm_cmpnlt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpnlt(F32vec1 A);` | `_mm_cmpnlt_ss` |
| 不小于或等于 | 4 个浮点值 | `F32vec4 R = cmpnle(F32vec4 A);` | `_mm_cmpnle_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpnle(F64vec2 A);` | `_mm_cmpnle_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpnle(F32vec1 A);` | `_mm_cmpnle_ss` |

### Fvec 类的条件选择运算符（Conditional Select Operators for Fvec Classes）

每个条件函数都比较 A 和 B 的单精度浮点值。C 和 D 参数用于返回值。任意 Fvec 类的对象之间的比较返回相同的类。

| 条件选择运算符 | 语法 |
| --- | --- |
| 相等（Equality） | select_eq | `R = select_eq(A, B)` |
| 不相等（Inequality） | select_neq | `R = select_neq(A, B)` |
| 大于（Greater Than） | select_gt | `R = select_gt(A, B)` |
| 大于或等于（Greater Than or Equal To） | select_ge | `R = select_ge(A, B)` |
| 不大于（Not Greater Than） | select_gt | `R = select_gt(A, B)` |
| 不大于或等于（Not Greater Than or Equal To） | select_ge | `R = select_ge(A, B)` |
| 小于（Less Than） | select_lt | `R = select_lt(A, B)` |
| 小于或等于（Less Than or Equal To） | select_le | `R = select_le(A, B)` |
| 不小于（Not Less Than） | select_nlt | `R = select_nlt(A, B)` |
| 不小于或等于（Not Less Than or Equal To） | select_nle | `R = select_nle(A, B)` |

#### 条件选择运算符用法（Conditional Select Operator Usage）

对于条件选择运算符，如果比较为真，返回值存储在 C 中；如果为假，则存储在 D 中。下表使用「返回值记法」显示了每个类别的条件选择运算符的返回值映射。

| R | A | 运算符 | B | C | D | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0:= | A1 | select_[eq \| lt \| le \| gt \| ge] | B0 | C0 | D0 | X | X | X |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |

<!-- ==== PAGE 520 ==== -->


| R | A | 运算符 | B | C | D | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1:= | A2 | select_[eq \| lt \| le \| gt \| ge] | B1 | C1 | D1 | X | X | N/A |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R2:= | A2 | select_[eq \| lt \| le \| gt \| ge] | B2 | C2 | D2 | X | N/A | N/A |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R3:= | A3 | select_[eq \| lt \| le \| gt \| ge] | B3 | C3 | D3 | X | N/A | N/A |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |

下表显示了条件选择运算及相应内建函数的示例：

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 相等 | 4 个浮点值 | `F32vec4 R = select_eq(F32vec4 A);` | `_mm_cmpeq_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_eq(F64vec2 A);` | `_mm_cmpeq_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_eq(F32vec1 A);` | `_mm_cmpeq_ss` |
| 不相等 | 4 个浮点值 | `F32vec4 R = select_neq(F32vec4 A);` | `_mm_cmpneq_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_neq(F64vec2 A);` | `_mm_cmpneq_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_neq(F32vec1 A);` | `_mm_cmpneq_ss` |
| 大于 | 4 个浮点值 | `F32vec4 R = select_gt(F32vec4 A);` | `_mm_cmpgt_ps` |

<!-- ==== PAGE 521 ==== -->


| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 2 个双精度值 | `F64vec2 R = select_gt(F64vec2 A);` | `_mm_cmpgt_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_gt(F32vec1 A);` | `_mm_cmpgt_ss` |
| 大于或等于 | 4 个浮点值 | `F32vec1 R = select_ge(F32vec4 A);` | `_mm_cmpge_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_ge(F64vec2 A);` | `_mm_cmpge_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_ge(F32vec1 A);` | `_mm_cmpge_ss` |
| 不大于 | 4 个浮点值 | `F32vec1 R = select_ngt(F32vec4 A);` | `_mm_cmpngt_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_ngt(F64vec2 A);` | `_mm_cmpngt_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_ngt(F32vec1 A);` | `_mm_cmpngt_ss` |
| 不大于或等于 | 4 个浮点值 | `F32vec1 R = select_nge(F32vec4 A);` | `_mm_cmpnge_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_nge(F64vec2 A);` | `_mm_cmpnge_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_nge(F32vec1 A);` | `_mm_cmpnge_ss` |
| 小于 | 4 个浮点值 | `F32vec4 R = select_lt(F32vec4 A);` | `_mm_cmplt_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_lt(F64vec2 A);` | `_mm_cmplt_pd` |

<!-- ==== PAGE 522 ==== -->


| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 1 个浮点值 | `F32vec1 R = select_lt(F32vec1 A);` | `_mm_cmplt_ss` |
| 小于或等于 | 4 个浮点值 | `F32vec4 R = select_le(F32vec4 A);` | `_mm_cmple_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_le(F64vec2 A);` | `_mm_cmple_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_le(F32vec1 A);` | `_mm_cmple_ps` |
| 不小于 | 4 个浮点值 | `F32vec1 R = select_nlt(F32vec4 A);` | `_mm_cmpnlt_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_nlt(F64vec2 A);` | `_mm_cmpnlt_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_nlt(F32vec1 A);` | `_mm_cmpnlt_ss` |
| 不小于或等于 | 4 个浮点值 | `F32vec1 R = select_nle(F32vec4 A);` | `_mm_cmpnle_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_nle(F64vec2 A);` | `_mm_cmpnle_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_nle(F32vec1 A);` | `_mm_cmpnle_ss` |

### 缓存性支持运算符（Cacheability Support Operators）

- （非临时）存储 A 的两个双精度浮点值。需要 16 字节对齐的地址。

```cpp
void store_nta(double *p, F64vec2 A);
```

对应内建函数：`_mm_stream_pd`

- （非临时）存储 A 的四个单精度浮点值。需要 16 字节对齐的地址。

```cpp
void store_nta(float *p, F32vec4 A);
```

对应内建函数：`_mm_stream_ps`

<!-- ==== PAGE 523 ==== -->


### 调试运算（Debug Operations）

调试运算不映射到 MMX™ 技术或 Intel® 流式 SIMD 扩展的任何编译器内建函数。它们仅用于调试程序。使用这些运算可能导致性能损失，因此除调试外不应使用。

#### 输出运算（Output Operations）

- A 的两个单/双精度浮点值被放入输出缓冲区，并按以下十进制格式打印：

```cpp
cout << F64vec2 A;
"[1]:A1 [0]:A0"
```

对应内建函数：无

- A 的四个单精度浮点值被放入输出缓冲区，并按以下十进制格式打印：

```cpp
cout << F32vec4 A;
"[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的最低单精度浮点值被放入输出缓冲区并打印。

```cpp
cout << F32vec1 A;
```

对应内建函数：无

#### 元素访问运算（Element Access Operations）

- `double d = F64vec2 A[int i]`

在不修改相应浮点值的情况下读取 A 的两个双精度浮点值之一。i 的允许值为 0 和 1。例如：

```cpp
double d = F64vec2 A[1];
```

如果启用了 DEBUG 且 i 不是允许值（0 或 1）之一，将打印一条诊断信息并中止程序。对应内建函数：无

- `float f = F32vec4 A[int i]`

在不修改相应浮点值的情况下读取 A 的四个单精度浮点值之一。i 的允许值为 0、1、2 和 3。例如：

```cpp
float f = F32vec4 A[2];
```

如果启用了 DEBUG 且 i 不是允许值（0-3）之一，将打印一条诊断信息并中止程序。

对应内建函数：无

#### 元素赋值运算（Element Assignment Operations）

- `F64vec4 A[int i] = double d;`

修改 A 的两个双精度浮点值之一。int i 的允许值为 0 和 1。例如：

```cpp
F32vec4 A[1] = double d;
F32vec4 A[int i] = float f;
```

<!-- ==== PAGE 524 ==== -->


- 修改 A 的四个单精度浮点值之一。int i 的允许值为 0、1、2 和 3。例如：

```cpp
F32vec4 A[3] = float f;
```

如果启用了 DEBUG 且 int i 不是允许值（0-3）之一，将打印一条诊断信息并中止程序。

对应内建函数：无。

#### 加载和存储运算符（Load and Store Operators）

- 加载两个双精度浮点值，将其复制到 A 的两个浮点值中。不假定对齐。

```cpp
void loadu(F64vec2 A, double *p)
```

对应内建函数：`_mm_loadu_pd`

- 存储 A 的两个双精度浮点值。不假定对齐。

```cpp
void storeu(float *p, F64vec2 A);
```

对应内建函数：`_mm_storeu_pd`

- 加载四个单精度浮点值，将其复制到 A 的四个浮点值中。不假定对齐。

```cpp
void loadu(F32vec4 A, double *p)
```

对应内建函数：`_mm_loadu_ps`

- 存储 A 的四个单精度浮点值。不假定对齐。

```cpp
void storeu(float *p, F32vec4 A);
```

对应内建函数：`_mm_storeu_ps`

#### 解包运算符（Unpack Operators）

- 选择并交错 A 和 B 中较低的双精度浮点值。

```cpp
F64vec2 R = unpack_low(F64vec2 A, F64vec2 B);
```

对应内建函数：`_mm_unpacklo_pd(a, b)`

- 选择并交错 A 和 B 中较高的双精度浮点值。

```cpp
F64vec2 R = unpack_high(F64vec2 A, F64vec2 B);
```

对应内建函数：`_mm_unpackhi_pd(a, b)`

- 选择并交错 A 和 B 中较低的两个单精度浮点值。

```cpp
F32vec4 R = unpack_low(F32vec4 A, F32vec4 B);
```

对应内建函数：`_mm_unpacklo_ps(a, b)`

- 选择并交错 A 和 B 中较高的两个单精度浮点值。

```cpp
F32vec4 R = unpack_high(F32vec4 A F32vec4 B);
```

对应内建函数：`_mm_unpackhi_ps(a, b)`

<!-- ==== PAGE 525 ==== -->


#### 移动掩码运算符（Move Mask Operators）

- 从 A 的两个双精度浮点值的最高有效位创建一个 2 位掩码，如下所示：

```cpp
int i = move_mask(F64vec2 A)
i := sign(a1)<<1 | sign(a0)<<0
```

对应内建函数：`_mm_movemask_pd`

- 从 A 的四个单精度浮点值的最高有效位创建一个 4 位掩码，如下所示：

```cpp
int i = move_mask(F32vec4 A)
i := sign(a3)<<3 | sign(a2)<<2 | sign(a1)<<1 | sign(a0)<<0
```

对应内建函数：`_mm_movemask_ps`

## 类快速参考（Classes Quick Reference）

本附录包含列出执行各种 SIMD 运算的运算符、执行这些运算的相应内建函数以及实现这些运算的类的表格。此处列出的类属于 Intel® C++ 类库的 SIMD 运算部分。

在下表中：

- N/A 表示该运算符未在特定类中实现。例如，在「逻辑运算」表中，Andnot 运算符未在 F32vec4 和 F32vec1 类中实现。
- Classes（类）列下的所有其他条目表示这些运算符已在那些特定类中实现，且 Classes 列下的条目提供了相应内建函数的后缀。例如，考虑「算术运算：第 1 部分」表，其中相应的内建函数为 `_mm_add_[x]`，条目 epi16 位于 I16vec8 列下。这意味着 I16vec8 类实现了加法运算符，且相应内建函数为 `_mm_add_epi16`。

### 逻辑运算（Logical Operations）

| 运算符 | 对应内建函数 | I128vec1, I64vec2, I32vec4, I16vec8, I8vec16 | I64vec1, I32vec2, I16vec4, I8vec8 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- |
| &, &= | `_mm_and_[x]` | si128 | si64 | pd | ps | ps |
| \|, \|= | `_mm_or_[x]` | si128 | si64 | pd | ps | ps |
| ^, ^= | `_mm_xor_[x]` | si128 | si64 | pd | ps | ps |
| Andnot | `_mm_andnot_[x]` | si128 | si64 | pd | N/A | N/A |

### 算术运算：第 1 部分（Arithmetic Operations Part 1）

<!-- ==== PAGE 526 ==== -->


| 运算符 | 对应内建函数 | I64vec2 | I32vec4 | I16vec8 | I8vec16 |
| --- | --- | --- | --- | --- | --- |
| +, += | `_mm_add_[x]` | epi64 | epi32 | epi16 | epi8 |
| -, -= | `_mm_sub_[x]` | epi64 | epi32 | epi16 | epi8 |
| *, *= | `_mm_mullo_[x]` | N/A | N/A | epi16 | N/A |
| /, /= | `_mm_div_[x]` | N/A | N/A | N/A | N/A |
| mul_high | `_mm_mulhi_[x]` | N/A | N/A | epi16 | N/A |
| mul_add | `_mm_madd_[x]` | N/A | N/A | epi16 | N/A |
| sqrt | `_mm_sqrt_[x]` | N/A | N/A | N/A | N/A |
| rcp | `_mm_rcp_[x]` | N/A | N/A | N/A | N/A |
| rcp_nr | `_mm_rcp_[x]` `_mm_add_[x]` `_mm_sub_[x]` `_mm_mul_[x]` | N/A | N/A | N/A | N/A |
| rsqrt | `_mm_rsqrt_[x]` | N/A | N/A | N/A | N/A |
| rsqrt_nr | `_mm_rsqrt_[x]` `_mm_sub_[x]` `_mm_mul_[x]` | N/A | N/A | N/A | N/A |

### 第 2 部分（Part 2）

| 运算符 | 对应内建函数 | I32vec2 | I16vec4 | I8vec8 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| +, += | `_mm_add_[x]` | pi32 | pi16 | pi8 | pd | ps | ss |
| -, -= | `_mm_sub_[x]` | pi32 | pi16 | pi8 | pd | ps | ss |
| *, *= | `_mm_mullo_[x]` | N/A | pi16 | N/A | pd | ps | ss |
| /, /= | `_mm_div_[x]` | N/A | N/A | N/A | pd | ps | ss |
| mul_high | `_mm_mulhi_[x]` | N/A | pi16 | N/A | N/A | N/A | N/A |
| mul_add | `_mm_madd_[x]` | N/A | pi16 | N/A | N/A | N/A | N/A |
| sqrt | `_mm_sqrt_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rcp | `_mm_rcp_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rcp_nr | `_mm_rcp_[x]` `_mm_add_[x]` `_mm_sub_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rsqrt | `_mm_rsqrt_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rsqrt_nr | `_mm_rsqrt_[x]` `_mm_sub_[x]` `_mm_mul_[x]` | N/A | N/A | N/A | pd | ps | ss |
<!-- ==== PAGE 527 ==== -->


## 移位运算（Shift Operations）

**Part 1**

| 运算符 | 对应内建函数 | I128vec1 | I64vec 2 | I32vec 4 | I16vec 8 | I8vec16 |
| --- | --- | --- | --- | --- | --- | --- |
| >>, >>= | `_mm_srl_[x]`<br>`_mm_srli_[x]`<br>`_mm_sra__[x]`<br>`_mm_srai_[x]` | N/A<br>N/A<br>N/A<br>N/A | epi64<br>epi64<br>N/A<br>N/A | epi32<br>epi32<br>epi32<br>epi32 | epi16<br>epi16<br>epi16<br>epi16 | N/A<br>N/A<br>N/A<br>N/A |
| <<, <<= | `_mm_sll_[x]`<br>`_mm_slli_[x]` | N/A<br>N/A | epi64<br>epi64 | epi32<br>epi32 | epi16<br>epi16 | N/A<br>N/A |

**Part 2**

| 运算符 | 对应内建函数 | I64vec 1 | I32vec 2 | I16vec 4 | I8vec8 |
| --- | --- | --- | --- | --- | --- |
| >>, >>= | `_mm_srl_[x]`<br>`_mm_srli_[x]`<br>`_mm_sra__[x]`<br>`_mm_srai_[x]` | si64<br>si64<br>N/A<br>N/A | pi32<br>pi32<br>pi32<br>pi32 | pi16<br>pi16<br>pi16<br>pi16 | N/A<br>N/A<br>N/A<br>N/A |
| <<, <<= | `_mm_sll_[x]`<br>`_mm_slli_[x]` | si64<br>si64 | pi32<br>pi32 | pi16<br>pi16 | N/A<br>N/A |

<!-- ==== PAGE 528 ==== -->


## 比较运算（Comparison Operations）

**Part 1**

| 运算符 | 对应内建函数 | I32vec 4 | I16vec 8 | I8vec16 | I32vec 2 | I16vec 4 | I8vec8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cmpeq | `_mm_cmpeq_[x]` | epi32 | epi16 | epi8 | pi32 | pi16 | pi8 |
| cmpneq | `_mm_cmpeq_[x]`<br>`_mm_andnot_[y]*` | epi32<br>si128 | epi16<br>si128 | epi8<br>si128 | pi32<br>si64 | pi16<br>si64 | pi8<br>si64 |
| cmpgt | `_mm_cmpgt_[x]` | epi32 | epi16 | epi8 | pi32 | pi16 | pi8 |
| cmpge | `_mm_cmpge_[x]`<br>`_mm_andnot_[y]*` | epi32<br>si128 | epi16<br>si128 | epi8<br>si128 | pi32<br>si64 | pi16<br>si64 | pi8<br>si64 |
| cmplt | `_mm_cmplt_[x]` | epi32 | epi16 | epi8 | pi32 | pi16 | pi8 |
| cmple | `_mm_cmple_[x]`<br>`_mm_andnot_[y]*` | epi32<br>si128 | epi16<br>si128 | epi8<br>si128 | pi32<br>si64 | pi16<br>si64 | pi8<br>si64 |
| cmpngt | `_mm_cmpngt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| cmpnge | `_mm_cmpnge_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| cmpnlt | `_mm_cmpnlt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| cmpnle | `_mm_cmpnle_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

**Part 2**

| 运算符 | 对应内建函数 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- |
| cmpeq | `_mm_cmpeq_[x]` | pd | ps | ss |
| cmpneq | `_mm_cmpeq_[x]`<br>`_mm_andnot_[y]*` | pd | ps | ss |
| cmpgt | `_mm_cmpgt_[x]` | pd | ps | ss |
| cmpge | `_mm_cmpge_[x]`<br>`_mm_andnot_[y]*` | pd | ps | ss |
| cmplt | `_mm_cmplt_[x]` | pd | ps | ss |
| cmple | `_mm_cmple_[x]`<br>`_mm_andnot_[y]*` | pd | ps | ss |
| cmpngt | `_mm_cmpngt_[x]` | pd | ps | ss |
| cmpnge | `_mm_cmpnge_[x]` | pd | ps | ss |
| cmpnlt | `_mm_cmpnlt_[x]` | pd | ps | ss |
| cmpnle | `_mm_cmpnle_[x]` | pd | ps | ss |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

<!-- ==== PAGE 529 ==== -->


## 条件选择运算（Conditional Select Operations）

**Part 1**

| 运算符 | 对应内建函数 | I32vec 4 | I16vec 8 | I8vec16 | I32vec 2 | I16vec 4 | I8vec8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| select_eq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_neq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_gt | `_mm_cmpgt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_ge | `_mm_cmpge_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_lt | `_mm_cmplt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_le | `_mm_cmple_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_ngt | `_mm_cmpgt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| select_nge | `_mm_cmpge_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| select_nlt | `_mm_cmplt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| select_nle | `_mm_cmple_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

**Part 2**

| 运算符 | 对应内建函数 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- |
| select_eq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_neq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_gt | `_mm_cmpgt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_ge | `_mm_cmpge_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_lt | `_mm_cmplt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_le | `_mm_cmple_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_ngt | `_mm_cmpgt_[x]` | pd | ps | ss |
| select_nge | `_mm_cmpge_[x]` | pd | ps | ss |
| select_nlt | `_mm_cmplt_[x]` | pd | ps | ss |
| select_nle | `_mm_cmple_[x]` | pd | ps | ss |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

<!-- ==== PAGE 530 ==== -->


## 打包与解包运算（Packing and Unpacking Operations）

**Part 1**

| 运算符 | 对应内建函数 | I64vec 2 | I32vec 4 | I16vec 8 | I8vec16 | I32vec 2 |
| --- | --- | --- | --- | --- | --- | --- |
| unpack_high | `_mm_unpackhi_[x]` | epi64 | epi32 | epi16 | epi8 | pi32 |
| unpack_low | `_mm_unpacklo_[x]` | epi64 | epi32 | epi16 | epi8 | pi32 |
| pack_sat | `_mm_packs_[x]` | N/A | epi32 | epi16 | N/A | pi32 |
| packu_sat | `_mm_packus_[x]` | N/A | N/A | epi16 | N/A | N/A |
| sat_add | `_mm_adds_[x]` | N/A | N/A | epi16 | epi8 | N/A |
| sat_sub | `_mm_subs_[x]` | N/A | N/A | epi16 | epi8 | N/A |

<!-- ==== PAGE 531 ==== -->


**Part 2**

| 运算符 | 对应内建函数 | I16vec 4 | I8vec8 | F64vec 2 | F32vec 4 | F32vec 1 |
| --- | --- | --- | --- | --- | --- | --- |
| unpack_high | `_mm_unpackhi_[x]` | pi16 | pi8 | pd | ps | N/A |
| unpack_low | `_mm_unpacklo_[x]` | pi16 | pi8 | pd | ps | N/A |
| pack_sat | `_mm_packs_[x]` | pi16 | N/A | N/A | N/A | N/A |
| packu_sat | `_mm_packus_[x]` | pu16 | N/A | N/A | N/A | N/A |
| sat_add | `_mm_adds_[x]` | pi16 | pi8 | pd | ps | ss |
| sat_sub | `_mm_subs_[x]` | pi16 | pi8 | pi16 | pi8 | pd |

## 转换运算（Conversions Operations）

转换操作只能使用内建函数来执行。没有为实现这些内建函数对应实现任何类。

| 运算符 | 对应内建函数 |
| --- | --- |
| F64vec2ToInt | `_mm_cvttsd_si32` |
| F32vec4ToF64vec2 | `_mm_cvtps_pd` |
| F64vec2ToF32vec4 | `_mm_cvtpd_ps` |
| IntToF64vec2 | `_mm_cvtsi32_sd` |
| F32vec4ToInt | `_mm_cvtt_ss2si` |
| F32vec4ToIs32vec2 | `_mm_cvttps_pi32` |
| IntToF32vec4 | `_mm_cvtsi32_ss` |
| Is32vec2ToF32vec4 | `_mm_cvtpi32_ps` |

<!-- ==== PAGE 532 ==== -->


## 编程示例（Programming Example）

此示例程序使用 F32vec4 类对二十个元素的浮点数组的元素求平均值。

```
//Include Intel® Streaming SIMD Extension (Intel® SSE) Class Definitions
 #include <fvec.h>
//Shuffle any two single precision floating point from a 
//into low two SP FP and shuffle any two SP FP from b 
//into high two SP FP of destination
 
#define SHUFFLE(a,b,i) (F32vec4)_mm_shuffle_ps(a,b,i) 
#include <stdio.h> 
#define SIZE 20
//Global variables
 float result; 
_MM_ALIGN16 float array[SIZE];
//***************************************************** 
// Function: Add20ArrayElements 
// Add all the elements of a twenty element array 
//*****************************************************
void Add20ArrayElements (F32vec4 *array, float *result) {
   F32vec4 vec0, vec1;
   vec0 = _mm_load_ps ((float *) array); // Load array's first four floats
   //*****************************************************
   // Add all elements of the array, four elements at a time
   //******************************************************
   vec0 += array[1]; // Add elements 5-8
   vec0 += array[2]; // Add elements 9-12
   vec0 += array[3]; // Add elements 13-16
   vec0 += array[4]; // Add elements 17-20
   //*****************************************************
   // There are now four partial sums.
   // Add the two lowers to the two raises,
   // then add those two results together
   //*****************************************************
   vec1 = SHUFFLE(vec1, vec0, 0x40);
   vec0 += vec1;
   vec1 = SHUFFLE(vec1, vec0, 0x30);
   vec0 += vec1;
   vec0 = SHUFFLE(vec0, vec0, 2);
   _mm_store_ss (result, vec0); // Store the final sum 
} 
int main(int argc, char *argv[]) {
   int i;
 
//Initialize the array
   for (i=0; i < SIZE; i++) { array[i] = (float) i; }
//Call function to add all array elements
   Add20ArrayElements ((F32vec4 *)array, &result);
//Print average array element value
```

<!-- ==== PAGE 533 ==== -->


```
   printf ("Average of all array values = %f\n", result/20.);
   printf ("The correct answer is %f\n\n\n", 9.5);
   return 0; 
}
```

## Intel 的 valarray 实现（Intel's valarray Implementation）

Intel® oneAPI DPC++/C++ 编译器为 C++ 标准 STL 的 valarray 容器提供了专用的一维 valarray 操作的高性能实现。

标准 C++ valarray 模板包含用于高性能计算的数组/向量操作。这些操作旨在利用并行性等高性能硬件特性，从而获得性能优势。

Intel 的 valarray 实现使用 Intel® 集成性能基元（Intel® Integrated Performance Primitives，Intel® IPP），它是产品的一部分。安装产品时请选择 Intel® IPP。

valarray 实现包含一个替换头文件 `<valarray>`，它为以下运算符和类型提供专用、高性能的实现：

| 运算符 | 类型 |
| --- | --- |
| abs、acos、acosh、asin、asinh、atan、atan2、atanh、cbrt、cdfnorm、ceil、cos、cosh、erf、erfc、erfinv、exp、expm1、floor、hypot、inv、invcbrt、invsqrt、ln、log、log10、log1p、nearbyint、pow、pow2o3、pow3o2、powx、rint、round、sin、sinh、sqrt、tan、tanh、trunk | float、double |
| add、conj、div、mul、mulbyconj、mul、sub | Ipp32fc、Ipp64fc |
| 加法、减法、除法、乘法 | float、double |
| 按位或、按位与、按位异或 | （全部无符号）char、short、int |
| min、max、sum | signed 或 short/signed int、float、double |

### 在源代码中使用 valarray（Use valarray in Source Code）

valarray 不适用于 SYCL。

Intel 的 valarray 实现允许您声明大型数组以进行并行处理。改进的 valarray 实现与调用 Intel® IPP 库（属于 Intel® IPP 的一部分）相关联。

要在源代码中使用 valarray，请包含 valarray 头文件 `<valarray>`。`<valarray>` 头文件位于路径 `<installdir>/perf_header` 下。

以下示例展示了通过 Intel 的 valarray 实现特化的 valarray 加法运算（+）：

```
#include <valarray>
void test( )
{
    std::valarray<float> vi(N), va(N);
    …
    vi = vi + va;  //array addition
    …
}
```

<!-- ==== PAGE 534 ==== -->


**注意：** 要使用包含所有 CPU 特定优化版本的库代码的静态合并库，您需要在任何 Intel® IPP 调用之前先调用 ippStaticInit 函数。这可以确保在运行时自动分派到适用于 Intel® 处理器的库代码版本，以及适用于非 Intel 处理器的通用版本库代码。如果您不先调用 ippStaticInit，合并库将使用代码的通用实例。如果您使用的是库的动态版本，则无需调用 ippStaticInit。

### 编译 valarray 源代码（Compiling valarray Source Code）

要编译您的 valarray 源代码，需要使用编译器选项 `/Quse-intel-optimized-headers`（Windows）或 `-use-intel-optimized-headers`（Linux），以包含所需的 valarray 头文件和所有必要的 Intel® IPP 库文件。

以下示例说明了如何编译和链接程序，以包含 Intel valarray 替换头文件并与 Intel® IPP 库链接。有关详细信息，请参阅 Intel® IPP 文档。

在以下示例中，合并库使用包含所有 CPU 特定变体库代码的静态库。

#### Linux 示例（Linux Examples）

以下命令行在基于 Intel® 64 架构、运行 Linux 的系统上执行一步编译：

```bash
icpx -use-intel-optimized-headers source.cpp
```

以下命令行在基于 Intel® 64 架构、运行 Linux 的系统上执行分离的编译和链接步骤：

so（动态）：

```bash
icpx -use-intel-optimized-headers -c source.cpp
icpx source.o -use-intel-optimized-headers -shared-intel
```

合并（静态）：

```bash
icpx -use-intel-optimized-headers -c source.cpp
icpx source.o -use-intel-optimized-headers
```

#### Windows 示例（Windows Examples）

以下命令示例在运行 Windows 的系统上执行一步编译：

```bash
icx /Quse-intel-optimized-headers source.cpp
```

以下命令示例在运行 Windows 的系统上执行分离的编译和链接步骤：

DLL（动态）：

```bash
icx /Quse-intel-optimized-headers /c source.cpp
icx source.obj /Quse-intel-optimized-headers
```

合并（静态）：

```bash
icx /Quse-intel-optimized-headers /Qipp-link:static /c source.cpp
icx source.obj /Quse-intel-optimized-headers /Qipp-link:static
```

<!-- ==== PAGE 535 ==== -->


## 产品与性能信息（Product and Performance Information）

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

## Intel 面向 Windows 的 C++ 异步 I/O 扩展（Intel's C++ Asynchronous I/O Extensions for Windows）

Intel 的 C/C++ 异步输入/输出（Intel's C/C++ AIO）扩展与库函数或类类似，可以通过以异步模式执行 I/O 操作来提高 C/C++ 应用程序的性能。这些扩展发起 I/O 操作后立即恢复正常任务，而 I/O 操作则并行执行。

Intel 的 C/C++ AIO 库函数和模板类在 libicaio.lib 库中实现。该库随 Intel® oneAPI DPC++/C++ 编译器包一起提供，并安装到公共目录：`<install-dir>/lib`。

### Intel 的 C/C++ 异步 I/O 扩展的类型（Types of Intel's C/C++ Asynchronous I/O Extensions）

Intel 的 C/C++ 异步 I/O 扩展包括以下内容：

- 异步 I/O 库：一组基于 POSIX 的异步 I/O 库函数，支持 Windows 操作系统，适用于以 C/C++ 语言编写的应用程序。接口文件为 aio.h。
- 异步 I/O 模板类：一个 asych_class 模板类，支持 Windows 操作系统，适用于以 C++ 语言编写的应用程序。该模板类可用于在标准模板库（STL）的流类中引入 I/O 操作的异步执行。接口文件为 aiostream.h。

### Intel 面向 Windows 的 C++ 异步 I/O 库（Intel's C++ Asynchronous I/O Library for Windows）

Intel 的 C/C++ 异步 I/O（AIO）库在 Windows 上的实现与 POSIX AIO 库在 Linux 上的实现类似。

Intel 的 C/C++ AIO Windows 实现与标准 POSIX AIO 实现之间的差异如下所列：

- 对于 struct aiocb：
  - Windows 兼容类型 HANDLE 取代了用于文件描述符 aio_fildes 的 POSIX AIO 类型 unsigned int。
  - 类型 intptr_t 取代了 POSIX AIO 类型 ssize_t 和 __off_t。
  - 指定信号事件描述符的结构 struct sigevent 与 POSIX AIO 库的 Linux 实现类似。它与 Linux 实现的不同之处在于：
    - 支持信号通知和线程回调的非通知。
    - 不支持 AIO 操作完成时的信号通知。
- 对于已为 Linux/Unix 编写并移植到 Windows 的程序来说，这一点成立——这些程序在未于 aiocb 结构中设置处理器名称的情况下设置 AIO 完成处理器。由于 Windows 中支持信号的方式，这一点无法实现。对于新应用程序或移植现有应用程序，您应在调用 aio_read 或 aio_write 例程之前设置处理器的名称。例如：

```
static void aio_CompletionRoutine(sigval_t sigval)
{
    // … code …
}
… code …
```

<!-- ==== PAGE 536 ==== -->


```
my_aio.aio_sigevent.sigev_notify          = SIGEV_THREAD;
my_aio.aio_sigevent.sigev_notify_function = aio_CompletionRoutine;
```

**注意：** POSIX AIO 库和 Microsoft SDK 提供相似的 AIO 函数。POSIX AIO 函数与基于 Windows 的 AIO 函数之间的主要区别在于，POSIX 允许您对任何文件执行 AIO 操作，而 Windows 仅对标记了 FILE_FLAG_OVERLAPPED 的文件执行 AIO 操作。

下面列出的 Intel 异步 I/O 库函数均基于 POSIX AIO 函数。它们在 aio.h 文件中定义。

### aio_read

执行异步读操作。

**语法：**

```c
int aio_read(struct aiocb *aiocbp);
```

**说明：**

aio_read() 函数请求执行异步读操作，调用函数 `"ReadFile(hFile, lpBuffer, nNumberOfBytesToRead, lpNumberOfBytesRead, NULL);"` 其中，

- hFile 由 aiocbp->aio_fildes 给出
- lpBuffer 由 aiocbp->aio_buf 给出
- nNumberOfBytesToRead 由 aiocbp->aio_nbytes 给出

使用函数 aio_return() 检索 lpNumberOfBytesRead 中实际读取的字节数。

使用扩展 `aiocb->aio_offset == (intptr_t)-1` 可在最后一条读取记录之后开始读操作。此扩展避免了额外的文件定位并提高了性能。

**返回值：**

- 0：成功
- -1：出错

要获得正确的错误代码，请使用 errno。要获得异步读操作期间发生的错误，请使用 aio_error() 函数。

**另请参阅：**

- aio_read() 的示例代码（Example Code for aio_read()）

### aio_write

执行异步写操作。

**语法：**

```c
int aio_write(struct aiocb *aiocbp);
```

**说明：**

aio_write() 函数请求执行异步写操作，调用函数 `"WriteFile(hFile, lpBuffer, nNumberOfBytesToWrite, lpNumberOfBytesWritten, NULL);"` 其中，

<!-- ==== PAGE 537 ==== -->


- hFile 由 aiocbp->aio_fildes 给出
- lpBuffer 由 aiocbp->aio_buf 给出
- nNumberOfBytesToWrite 由 aiocbp->aio_nbytes 给出

使用函数 aio_return() 检索 lpNumberOfBytesWritten 中实际写入的字节数。

使用扩展 `aiocb->aio_offset == (intptr_t)-1` 可在最后一条写入记录之后开始写操作。此扩展避免了额外的文件定位并提高了性能。

**返回值：**

- 0：成功
- -1：出错

要获得正确的错误代码，请使用 errno。要获得异步写操作期间发生的错误，请使用 aio_error() 函数。

**另请参阅：**

- aio_write() 的示例代码（Example Code for aio_write()）

### aio_read 与 aio_write 函数示例（Example for aio_read and aio_write Functions）

该示例说明了与同步 I/O 使用相比，异步 I/O 使用带来的性能提升。在示例中，5.6 MB 的数据与主程序计算（两个向量的标量乘法并进行一些归一化）异步写入。

#### 执行标量乘法的 C 源文件（C-source File Executing a Scalar Multiplication）

```
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
 
double do_compute(double A, double B, int arr_len)
{
  int i;
  double   res = 0;
  double  *xA = malloc(arr_len * sizeof(double));
  double  *xB = malloc(arr_len * sizeof(double));
  if ( !xA || !xB )
   abort();
   for (i = 0; i < arr_len; i++) {
    xA[i] = sin(A);
    xB[i] = cos(B);
    res = res + xA[i]*xA[i];
   }
  free(xA);
  free(xB);
 return res;
}
```

#### 使用异步 I/O 实现的 C 主源文件（示例一）（C-main-source File Using Asynchronous I/O Implementation (Example One)）

```
#define DIM_X   123/*123*/
#define DIM_Y   70000
double  aio_dat[DIM_Y /*12MB*/] = {0};
double  aio_dat_tmp[DIM_Y /*12MB*/];
#include <stdio.h>
#include <aio.h>
typedef struct aiocb  aiocb_t;
   aiocb_t   my_aio;
```

<!-- ==== PAGE 538 ==== -->


```
   aiocb_t  *my_aio_list[1] = {&my_aio};
   
int main()
{
  double do_compute(double A, double B, int arr_len);
  int i, j;
  HANDLE fd = CreateFile("aio.dat",
  GENERIC_READ | GENERIC_WRITE,
  FILE_SHARE_READ,
  NULL,
  OPEN_ALWAYS,
  FILE_ATTRIBUTE_NORMAL,
  NULL);
/* Do some complex computation */
for (i = 0; i < DIM_X; i++) {
 for ( j = 0; j < DIM_Y; j++ )
 aio_dat[j] = do_compute(i, j, DIM_X);
 
  if (i) aio_suspend(my_aio_list, 1, 0);
  my_aio.aio_fildes = fd;
  my_aio.aio_buf    = memcpy(aio_dat_tmp, aio_dat, sizeof(aio_dat_tmp));
  my_aio.aio_nbytes = sizeof(aio_dat_tmp);
  my_aio.aio_offset = (intptr_t)-1;
  my_aio.aio_sigevent.sigev_notify = SIGEV_NONE;
  
  if ( aio_write((void*)&my_aio) == -1 ) {
  printf("ERROR!!! %s\n", "aio_write()==-1");
  abort();}
  }
 aio_suspend(my_aio_list, 1, 0);
 return 0;
}
```

#### 使用异步 I/O 实现的 C 主源文件（示例二）（C-main-source File Using Asynchronous I/O Implementation (Example Two)）

```
// icx -c do_compute.c
// icx aio_sample2.c do_compute.obj
// aio_sample2.exe
#define DIM_X   123
#define DIM_Y    70
double  aio_dat[DIM_Y] = {0};
double  aio_dat_tmp[DIM_Y];
static volatile int aio_flg = 1;
#include <aio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define WAIT { while (!aio_flg); aio_flg = 0; }
#define aio_OPEN(_fname )\
CreateFile(_fname,                       \
           GENERIC_READ | GENERIC_WRITE, \
           FILE_SHARE_READ,              \
           NULL,                         \
           OPEN_ALWAYS,                  \
           FILE_ATTRIBUTE_NORMAL,        \
           NULL)
static void aio_CompletionRoutine(sigval_t sigval)
```

<!-- ==== PAGE 539 ==== -->


```
{
    aio_flg = 1;
}
int main()
{
    double do_compute(double A, double B, int arr_len);
    int      i, j, res;
    char    *fname = "aio_sample2.dat";
    HANDLE   aio_fildes = aio_OPEN(fname);
    my_aio.aio_fildes = aio_fildes;
    my_aio.aio_nbytes = sizeof(aio_dat_tmp);
    my_aio.aio_sigevent.sigev_notify          = SIGEV_THREAD;
    my_aio.aio_sigevent.sigev_notify_function = aio_CompletionRoutine;
    /*
    ** writing
    */
    my_aio.aio_offset = -1;
    printf("Writing\n");
    for (i = 0; i < DIM_X; i++) {
        for (j = 0; j < DIM_Y; j++)
            aio_dat[j] = do_compute(i, j, DIM_X);
        WAIT;
        my_aio.aio_buf = memcpy(aio_dat_tmp, aio_dat, sizeof(aio_dat_tmp));
        res = aio_write(&my_aio);
        if (res) {printf("res!=0\n");abort();}
    }
    //
    // flushing
    //
    printf("Flushing\n");
    WAIT;
    res = aio_fsync(O_SYNC, &my_aio);
    if (res) {printf("res!=0\n");abort();}
    WAIT;
    //
    // reading
    //
    printf("Reading\n");
    my_aio.aio_offset = 0;
    my_aio.aio_buf    = (volatile char*)aio_dat_tmp;
    for (i = 0; i < DIM_X; i++) {
        aio_read(&my_aio);
        for (j = 0; j < DIM_Y; j++)
            aio_dat[j] = do_compute(i, j, DIM_X);
        WAIT;
        res = aio_return(&my_aio);
        if (res != sizeof(aio_dat)) {
            printf("aio_read() did read %d bytes, expecting %d bytes\n", res, sizeof(aio_dat));
        }
        for (j = 0; j < DIM_Y; j++)
            if ( aio_dat[j] != aio_dat_tmp[j] )
                {printf("ERROR: aio_dat[j] != aio_dat_tmp[j]\n I=%d J=%d\n", i, j); abort();}
```

<!-- ==== PAGE 540 ==== -->


```
        my_aio.aio_offset += my_aio.aio_nbytes;
    }
    CloseHandle(aio_fildes);
    printf("\nDone\n");
return 0;
}
```

**另请参阅：**

- aio_read()
- aio_write()

### aio_suspend

挂起调用进程，直到某个异步 I/O 操作完成。

**语法：**

```c
int aio_suspend(const struct aiocb * const cblist[], int n, const struct timespec *timeout);
```

**参数：**

- cblist[]：指向发起 I/O 的控制块的指针
- n：cblist 列表的长度
- *timeout：挂起调用进程的时间间隔

**说明：**

aio_suspend() 函数类似于等待操作。它挂起调用进程，直到：

- 列表 cblist（长度为 n）中至少有一个异步 I/O 请求已完成
- 有信号被投递
- timeout 中指示的时间间隔不为 NULL 且已经过

cblist 列表中的每一项必须为 NULL（此时被忽略），或者是指向使用 aio_read()、aio_write() 或 lio_listio() 函数发起 I/O 的控制块的指针。

**返回值：**

- 0：成功
- -1：出错

要获得正确的错误代码，请使用 errno。

**另请参阅：**

- aio_suspend() 的示例代码（Example Code for aio_suspend()）

<!-- ==== PAGE 541 ==== -->


### aio_suspend 函数示例（Example for aio_suspend Function）

以下示例说明了如何使用 aio_suspend() 函数执行等待操作。do_compute 函数的定义请参阅 aio_read 与 aio_write 函数示例（Example for aio_read and aio_write Functions）。

```
// icx -c do_compute.c
// icx aio_sample3.c do_compute.obj
// aio_sample3.exe
#define DIM_X   123
#define DIM_Y    70
double  aio_dat[DIM_Y] = {0};
static volatile int aio_flg = 1;
#include <aio.h>
#include <stdio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
  {memset(&_aio, 0, sizeof(_aio)); \
  _aio.aio_fildes = _fd;          \
  _aio.aio_buf    = _dat;         \
  _aio.aio_nbytes = _len;         \
  _aio.aio_offset = _off;}
int main()
{
    double do_compute(double A, double B, int arr_len);
    char    *fname = "aio_sample2.dat";
        
    HANDLE fd = CreateFile("dat",
      GENERIC_READ | GENERIC_WRITE,
      FILE_SHARE_READ,
      NULL,
      OPEN_ALWAYS,
      FILE_ATTRIBUTE_NORMAL,
      NULL);
    static struct aiocb   aio[2]; 
    static struct aiocb  *aio_list[2] = {&aio[0], &aio[1]}; 
    int i, j, ret; 
    my_aio.aio_fildes = fd;
 
    /* Data initialization */ 
    IC_AIO_DATA_INIT(aio[0], fd, "rec#1\n", strlen("rec#1\n"), 0)
    IC_AIO_DATA_INIT(aio[1], fd, "rec#2\n", strlen("rec#2\n"), aio[0].aio_nbytes)
    /* Asynch-write */
    if (aio_write(&aio[0]) == -1) return errno;
    if (aio_write(&aio[1]) == -1) return errno;
    /* Do some complex computation */ 
   for (i = 0; i < DIM_X; i++) {
       for (j = 0; j < DIM_Y; j++)
           aio_dat[j] = do_compute(i, j, DIM_X);
   }
    /* do the wait operation using sleep() */ 
```

<!-- ==== PAGE 542 ==== -->


```
    ret = aio_suspend(aio_list, 2, 0); 
    if (ret == -1) return errno; 
    CloseHandle(fd);
    printf("\nDone\n");
    return 0;
}
```

**执行结果（Execution Result）：**

```
> aio_sample3.exe
Done
> type dat
rec#1 rec#2_
```

**另请参阅：**

- aio_suspend()

### aio_error

返回异步 I/O 请求的错误状态。

**语法：**

```c
int aio_error(const struct aiocb *aiocbp);
```

**参数：**

- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_error() 函数返回 aiocbp 所指向的控制块中的异步 I/O 请求的错误状态。

**返回值：**

- EINPROGRESS：异步 I/O 请求未完成时
- ECANCELED：异步 I/O 请求被取消时
- 0：成功
- 错误值：出错时

要获得正确的错误值/代码，请使用 errno。这与 ReadFile()、WriteFile() 或 FlushFileBuffers() 操作期间发生错误时返回的错误值相同。

**另请参阅：**

- aio_error() 的示例代码（Example Code for aio_error()）

### aio_return

返回异步 I/O 请求的最终返回状态。

**语法：**

```c
ssize_t aio_return(struct aiocb *aiocbp);
```

<!-- ==== PAGE 543 ==== -->


**参数：**

- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_return 函数返回由 aiocbp 指向的控制块的异步 I/O 请求的最终返回状态。

对于任何给定请求，请在 aio_error() 返回 EINPROGRESS 以外的值之后，仅调用此函数一次。

**返回值：**

- 同步 ReadFile()/WriteFile()/FlushFileBuffer() 请求的返回值：异步 I/O 操作完成时
- 未定义的返回值：异步 I/O 操作未完成时
- 错误值：发生错误时

要获得正确的错误代码/值，请使用 errno。

**另请参阅：**

- aio_return() 的示例代码（Example Code for aio_return()）

### aio_error 与 aio_return 函数示例（Example for aio_error and aio_return Functions）

以下示例说明了如何使用 aio_error() 和 aio_return() 函数。

```
// icx aio_sample4.c 
// aio_sample4.exe
#include <aio.h>
#include <stdio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
 {memset(&_aio, 0, sizeof(_aio)); \
 _aio.aio_fildes = _fd;  \
 _aio.aio_buf    = _dat;  \
 _aio.aio_nbytes = _len;  \
 _aio.aio_offset = _off;}
int main()
{
    static struct aiocb aio;
    static struct aiocb *aio_list[] = {&aio};
    int    ret;
    char  *dat = "Hello from Ex-3\n";
     
    
    HANDLE fd  = CreateFile("dat",
      GENERIC_READ | GENERIC_WRITE,
      FILE_SHARE_READ,
      NULL,
      OPEN_ALWAYS,
      FILE_ATTRIBUTE_NORMAL,
      NULL);
```

<!-- ==== PAGE 544 ==== -->


```
      
    /* Data initialization and asynchronously writing */
    IC_AIO_DATA_INIT(aio, fd, dat, strlen(dat), 0);
     aio_write(&aio) ;
    ret = aio_error(&aio);
    if ( ret == EINPROGRESS ) {
        fprintf(stderr, "ERRNO=%d STR=%s\n", ret, strerror(ret));
        ret = aio_suspend(aio_list, 1, NULL);
        if (ret == -1) return errno;
    }
    else if (ret) return ret;
    ret = aio_error(&aio);
    if (ret) return ret;
    ret = aio_return(&aio);
    printf("ret=%d\n", ret);
    return 0;
}
```

**执行结果（Execution Result）：**

```
> ./a.out
ERRNO=996 STR=Unknown error
>  type dat
Hello from Ex-3
```

**另请参阅：**

- aio_error()
- aio_return()

### aio_fsync

同步所有未完成的异步 I/O 操作。

**语法：**

```c
int aio_fsync(int op, struct aiocb *aiocbp);
```

**参数：**

- op：同步请求操作的类型
- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_fsync() 函数对与 aiocbp->aio_fildes 相关联的所有未完成异步 I/O 操作执行同步请求操作。

**返回值：**

- 0：成功执行同步请求
- -1：出错；要获得正确的错误代码，请使用 errno

<!-- ==== PAGE 545 ==== -->


### aio_cancel

取消文件描述符 fd 的未完成异步 I/O 请求。

**语法：**

```c
int aio_cancel(HANDLE fd, struct aiocb *aiocbp);
```

**参数：**

- fd：文件描述符
- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_cancel() 函数取消文件描述符 fd 的未完成异步 I/O 请求。如果 aiocbp 为 NULL，则取消所有未完成的异步 I/O 请求。如果 aiocbp 不为 NULL，则仅取消由 aiocbp 指向的控制块所描述的请求。

被取消的请求会发生正常的异步通知。请求的返回状态设置为 -1，请求的错误状态设置为 ECANCELED。无法取消的请求的控制块不会更改。

如果 aiocbp 不为 NULL，且 fd 与发起异步操作的文件描述符不同，则结果未指定。

**返回值：**

- AIO_CANCELLED：所有指定请求均成功取消
- AIO_NOTCANCELLED：至少有一个指定请求仍在取消过程中；使用 aio_error 检查请求的状态
- AIO_ALLDONE：所有指定请求在放置取消调用之前已完成
- -1：发生某些错误。要获得正确的错误代码，请使用 errno

**另请参阅：**

- aio_cancel() 的示例代码（Example Code for aio_cancel()）

### aio_cancel 函数示例（Example for aio_cancel Function）

以下示例说明了如何使用 aio_cancel() 函数。

```
// icx aio_sample5.c
// aio_sample5.exe
#include <aio.h>
#include <stdio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
 {memset(&_aio, 0, sizeof(_aio)); \
 _aio.aio_fildes = _fd;          \
 _aio.aio_buf    = _dat;         \
 _aio.aio_nbytes = _len;         \
 _aio.aio_offset = _off;}
int main()
{
```

<!-- ==== PAGE 546 ==== -->


```
    static struct aiocb   aio;
    static struct aiocb  *aio_list[] = {&aio};
    int    ret;
    char  *dat = "Hello from Ex-4\n";
    
    HANDLE fd = CreateFile("dat",
      GENERIC_READ | GENERIC_WRITE,
      FILE_SHARE_READ,
      NULL,
      OPEN_ALWAYS,
      FILE_ATTRIBUTE_NORMAL,
      NULL);
    printf("AIO_CANCELED=%d AIO_NOTCANCELED=%d\n", AIO_CANCELED,   AIO_NOTCANCELED);
     
    /* Data initialization and asynchronously writing */
     
    IC_AIO_DATA_INIT(aio, fd, dat, strlen(dat), 0);
    if (aio_write(&aio) == -1) return errno;
     
    ret = aio_cancel(fd, &aio);
    if ( ret == AIO_CANCELED ) fprintf(stderr, "1 ERRNO=%d STR=%s\n", ret, strerror(ret));
    else if (ret) return ret;
    ret = aio_cancel(fd, &aio);
    if ( ret == AIO_NOTCANCELED ) {
        fprintf(stderr, "2 ERRNO=%d STR=%s\n", ret, strerror(ret));
        ret = aio_suspend(aio_list, 1, NULL);
        if (ret == -1) return errno;
    }
    return 0;
}
```

**执行结果（Execution Result）：**

```
> aio_sample5.exe
AIO_CANCELED=1 AIO_NOTCANCELED=2
1 ERRNO=1 STR=Operation not permitted
> type dat
Hello from Ex-4
```

**另请参阅：**

- aio_cancel()

### lio_listio

执行异步读操作。

**语法：**

```c
int lio_listio(int mode, struct aiocb *list[], int nent, struct sigevent *sig);
```

**参数：**

- mode：取值如下（在 `<aio.h>` 文件中声明）：
  - LIO_WAIT：当您希望函数仅在完成 I/O 操作后才返回时使用（同步 I/O 操作）
  - LIO_NOWAIT：当您希望函数在 I/O 操作排队后立即返回时使用（异步 I/O 请求）
- *list[]：指定提交的 I/O 请求的 aiocb 指针数组；数组中的 NULL 元素被忽略
- nent：数组中的元素数量
- *sig：确定所有 I/O 操作完成后是否发送异步通知；取值如下：
  - 0：发生异步通知；当异步 I/O 请求发生时，将生成带有应用程序定义值的排队信号
  - 1：即使处理了异步 I/O 请求，也不发生异步通知
  - 2：发生异步通知；调用通知函数执行通知

**说明：**

lio_listio() 函数通过一次函数调用发起一组 I/O 请求。

mode 参数决定函数是在所有 I/O 操作完成时返回，还是在操作排队后立即返回。

如果 mode 参数为 LIO_WAIT，函数将等待直到所有 I/O 操作完成。在这种情况下，sig 参数被忽略。

如果 mode 参数为 LIO_NOWAIT，函数立即返回。在所有 I/O 操作完成后，根据 sig 参数进行异步通知。

**返回值：**

当 mode=LIO_NOWAIT 时，lio_listio() 函数返回：

- 0：I/O 操作成功排队
- -1：错误；I/O 操作未排队；要获得正确的错误代码，请使用 errno

当 mode=LIO_WAIT 时，lio_listio() 函数返回：

- 0：指定的 I/O 操作成功完成
- -1：错误；I/O 操作未完成；要获得正确的错误代码，请使用 errno

**另请参阅：**

- lio_listio() 的示例代码（Example Code for lio_listio()）

<!-- ==== PAGE 547 ==== -->


### lio_listio 函数示例（Example for lio_listio Function）

以下示例说明了如何使用 lio_listio() 函数。

```
// icx aio_sample6.c 
// aio_sample6.exe
#include <aio.h>
#include <stdio.h>
```

<!-- ==== PAGE 548 ==== -->


```
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
  {memset(&_aio, 0, sizeof(_aio)); \
   _aio.aio_fildes = _fd;          \
   _aio.aio_buf    = _dat;         \
   _aio.aio_nbytes = _len;         \
   _aio.aio_offset = _off;}
int main()
{
    static struct aiocb   aio[2];
    static struct aiocb  *aio_list[2] = {&aio[0], &aio[1]};
    int               i, ret;
    HANDLE fd = CreateFile("dat",
       GENERIC_READ | GENERIC_WRITE,
       FILE_SHARE_READ,
       NULL,
       OPEN_ALWAYS,
       FILE_ATTRIBUTE_NORMAL,
       NULL);
    /*
    ** Data initialization and Synchronously writing
    */
    IC_AIO_DATA_INIT(aio[0], fd, "rec#1\n", strlen("rec#1\n"), 0)
    IC_AIO_DATA_INIT(aio[1], fd, "rec#2\n", strlen("rec#2\n"),
    aio[0].aio_nbytes)
    aio[0].aio_lio_opcode = aio[1].aio_lio_opcode = LIO_WRITE;
    ret = lio_listio(LIO_WAIT, aio_list, 2, 0);
    if (ret) return ret;
    return 0;
}
```

**执行结果（Execution Result）：**

```
>aio_sample6.exe
>type dat
rec#1
rec#2
```

aio_lio_opcode 指的是每个 aiocb 结构中指定要执行的操作的字段。支持的操作有 LIO_READ（执行读操作）、LIO_WRITE（执行写操作）和 LIO_NOP（不执行任何操作）；这些符号在 `<aio.h>` 中定义。

**另请参阅：**

- lio_listio()

### 异步 I/O 函数错误（Asynchronous I/O Function Errors）

此主题仅适用于 Windows* 操作系统。

errno 宏用于获取异步请求函数（如 aio_read()、aio_write()、aio_fsync() 和 lio_listio()）或异步控制函数（如 aio_cancel()、aio_error()、aio_return() 和 aio_suspend()）期间发生的错误。

<!-- ==== PAGE 549 ==== -->


以下示例说明了如何使用 errno。

```
#include <stdio.h>
#include <stdlib.h>
#include <aio.h>
 
struct aiocb    my_aio;
struct aiocb   *my_aio_list[1] = {&my_aio};
 
int main()
{
  int   res;
  double  arr[123456];
 timespec_t   my_t = {1, 0};
     
/* Data initialization */
 my_aio.aio_fildes = CreateFile("dat",
   GENERIC_READ | GENERIC_WRITE,
   FILE_SHARE_READ,
   NULL,
   OPEN_ALWAYS,
   FILE_ATTRIBUTE_NORMAL,
   NULL);
 my_aio.aio_buf    = (volatile char *)arr;
 my_aio.aio_nbytes = sizeof(arr);
 
/* Do asynchronous writing with computation overlapping */
 aio_write(&my_aio);
 do_compute(arr, 123456);
 
/* Suspend the asynchronous writing for 1 sec */
 res = aio_suspend(my_aio_list, 1, &my_t);
 if ( res ) {
 
/* The call was ended by timeout, before the indicated operations had completed. */
  if ( errno == EAGAIN ) {
  res = aio_suspend(my_aio_list, 1, 0);
  if ( res ) {
  printf("aio_suspend returned non-0\n"); return errno;}
  }
  else
  if ( res ) {
  printf("aio_suspend returned neither 0 nor EAGAIN\n");
  return errno;
  }
 }
 
 CloseHandle(my_aio.aio_fildes);
 printf("\nPass\n");
 
 return 0;
}
```

在示例中，程序使用 aio_write() 执行异步写操作，与某些计算（do_compute() 函数的执行）重叠进行。挂起的写操作使用 aio_suspend() 挂起一秒钟。

异步写操作成功执行后，返回零。如果在指示的操作完成之前调用因超时而结束，则返回 EAGAIN 或任何其他错误值。

<!-- ==== PAGE 550 ==== -->


您可以使用 errno 宏检查 EAGAIN。

## Intel 的 C++ 异步 I/O 类（Windows 版）（Intel's C++ Asynchronous I/O Class for Windows）

async_class 模板类允许用户相对于主程序线程异步执行 I/O 操作。特别是，async_class 模板类可用于在 STL 流类中引入 I/O 操作的异步执行。用户只需对应用程序代码进行最少的更改，即可快速将 STL 流的任何 I/O 操作切换为异步模式。

模板类 async_class 在 aiostream.h 文件中定义。

### 模板类 async_class（Template Class async_class）

此主题仅适用于 Windows* 操作系统。

Intel 的 C++ 异步 I/O 类实现包含 async 命名空间内的两个主要类：async_class 模板类和 thread_control 基类。

头文件/typedef 定义如下：

```
namespace async {
template<class A>
class async_class:
public thread_control, public A
}
```

模板类 async_class 继承了集成在基类 thread_control 中的 I/O 操作异步执行的支持。

控制 STL 流操作队列异步执行的所有功能都封装在基类 thread_control 中，并由模板类 async_class 继承。

在大多数情况下，只需将头文件 aiostream.h 添加到源文件中，并将文件对象声明为新模板类 async:async_class 的实例即可。初始流类必须是模板类的参数。因此，定义的输出运算符 << 和输入运算符 >> 将异步执行。

**注意：** 头文件 aiostream.h 包含 STL 流 I/O 操作的所有必要声明，以添加 thread_control 类的异步功能。它还包含标准 C++ STL 流 I/O 操作扩展的必要声明：输出运算符 >> 和输入运算符 <<。

您可以调用同步方法 wait() 等待文件对象的任何 I/O 操作完成。如果未显式调用 wait() 方法，则会在对象析构函数中隐式调用它。

#### 模板类 async_class 的公共接口（Public Interface of Template Class async_class）

以下方法定义了模板类 async_class 的公共接口：

- `get_last_operation_id()`
- `wait()`
- `get_status()`
- `get_last_error()`
- `get_error_operation_id()`
- `stop_queue()`
- `resume_queue()`
- `clear_queue()`

<!-- ==== PAGE 551 ==== -->


### 库限制（Library Restrictions）

Intel 的 C++ 异步 I/O 模板类不控制异步操作期间对象的完整性或有效性。此类控制应由用户执行。

为了在 Visual Studio 环境中保持应用程序稳定性，请将 libacaio.lib 库的 C++ 部分与多线程 msvcrt 运行时库链接。使用 `/MT` 或 `/MTd` 编译器选项。

**另请参阅：**

- 使用 async_class 模板类的示例（Example of Using async_class Template Class）

### get_last_operation_id

返回最后添加的操作的 ID。

**语法：**

```c
void get_last_operation_id(void)
```

**说明：**

此方法返回最后添加的操作的 ID。使用此 ID 获取操作的状态或等待操作完成。

**返回值：**

无

### wait

停止当前线程的执行。

**语法：**

```c
int wait(void)
int wait(unsigned int operation_id)
```

**说明：**

方法 wait(void) 停止当前线程的执行，直到所有异步操作完成。

方法 wait(operation_id) 停止当前线程的执行，直到由 operation_id 标识的操作完成。

**返回值：**

- -1：队列执行期间出错

调用 get_last_error() 方法检查错误代码。

### get_status

返回指定操作的状态。

**语法：**

```c
void get_status(unsigned int operation_id)
```

**说明：**

此方法返回由 operation_id 指定的操作的状态，而不会停止当前线程的执行。

<!-- ==== PAGE 552 ==== -->


**返回值：**

- STATUS_WAIT：操作正在等待执行
- STATUS_COMPLETED：操作已完成执行
- STATUS_ERROR：操作执行期间发生错误
- STATUS_EXECUTE：操作正在执行
- STATUS_BLOCKED：队列的执行在较早的某些错误之后被阻塞

### get_last_error

返回最后一个失败操作的错误代码。

**语法：**

```c
unsigned int get_last_error()
```

**说明：**

此方法返回最后一个失败操作的错误代码。如果在异步操作执行期间发生错误，异步线程将停止执行异步操作队列，并等待新的用户请求。

要获得错误状态，请使用 wait() 和 get_status() 方法。

**返回值：**

最后一个失败操作的错误代码。

此错误代码等于 Windows* 平台上 GetLastError() 函数返回的值。如果在异步操作执行期间发生错误，异步线程将停止执行异步操作队列，并等待新的用户请求。

### get_error_operation_id

返回最后一个失败操作的 ID。

**语法：**

```c
unsigned int get_error_operation_id()
```

**说明：**

此方法返回最后一个失败操作的 ID。如果在异步操作执行期间发生错误，异步线程将停止执行异步操作队列，并等待新的用户请求。

要获得失败操作的错误状态，请使用 wait() 和 get_status() 方法。

**返回值：**

最后一个失败操作的 ID。

### stop_queue

停止队列执行。

**语法：**

```c
int stop_queue()
```

<!-- ==== PAGE 553 ==== -->


**说明：**

此方法允许您通过停止队列执行来控制异步操作队列。

**返回值：**

- 0：成功
- -1：出错

### resume_queue

恢复队列执行。

**语法：**

```c
int resume_queue()
```

**说明：**

此方法允许您通过恢复队列执行来控制异步操作队列。

**返回值：**

- 0：成功
- -1：出错

### clear_queue

清除已停止或被错误中断的队列。

**语法：**

```c
void push_back_operation(class base_operation*)
```

**说明：**

此方法清除已停止队列或被错误中断的队列的内容。

**返回值：**

- 0：成功
- -1：出错

### 使用 async_class 模板类的示例（Example for Using async_class Template Class）

以下示例说明了如何使用 Intel 的 C++ 异步 I/O 模板类。考虑以下将浮点数组写入外部文件的代码。

```
// Data is array of floats
std::vector<float>  v(10000);
 
// User defines new operator << for std::vector<float> type
std::ofstream& operator << (std::ofstream & str, std::vector<float> & vec)
{
// User output actions
...
 }
...
// Output file declaration – object of standard ofstream STL class
std::ofstream external_file(output.txt);
```

<!-- ==== PAGE 554 ==== -->


```
...
// Output operations
external_file << v;
```

以下代码说明了要对上述代码进行的更改，以异步执行输出操作。

```
// Add new header to support STL asynchronous IO operations
 
#include <aiostream.h>
...
 
std::vector<float>  v(10000); 
 
std::ofstream& operator << (std::ofstream & str, std::vector<float> & vec)
{... }
...
// Declare output file as the instance of new async::async_class template
// class.
// New inherited from STL ofstream type is declared
async::async_class<std::ofstream> external_file(output.txt);
...
external_file << v;
...
// Add stop operation, to wait the completion of all asynchronous IO //operations
external_file.wait();
…
```

### 性能建议（Performance Recommendations）

建议不要对小对象使用异步模式。例如，当循环中输出标准类型值的执行时间比将同一值输出到 STL 流的时间更短时，不要在循环中使用异步模式。

但是，如果您能在循环内找到小数据输出与其先前计算之间的平衡，您仍然可以获得稳定的性能提升。

例如，在以下代码中，程序从外部文件读取两个矩阵，计算第三个矩阵的元素，并在循环内打印元素。

```
#define ARR_LEN 900
{
  std::ifstream fA(A.txt);
  fA >> A;
  std::ifstream fB(B.txt);
  fB >> B;
  std::ofstream fC(f);
 
  for(int i=0; i< ARR_LEN; i++)
   {
    for(int j=0; j< ARR_LEN; j++)
    {
     C[i][j] = 0;
     for(int k=0; k < ARR_LEN; k++)
     C[i][j]+ = A[i][k]*B[k][j]*sin((float)(k))*cos((float)(-k))*sin((float)(k+1)
     )*cos((float)(-k-1));
     fC << C[i][j] << std::endl;
    }
   }
}
```

<!-- ==== PAGE 555 ==== -->


通过增大矩阵尺寸，您还可以在从两个文件并行读取数据时获得性能提升。

## IEEE 754-2008 二进制浮点一致性库（IEEE 754-2008 Binary Floating-Point Conformance Library）

Intel® IEEE 754-2008 二进制浮点一致性库提供了 IEEE 754-2008 标准为 binary32 和 binary64 二进制浮点交换格式要求的所有运算。

libbfp754 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

## 产品与性能信息（Product and Performance Information）

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

### Intel® IEEE 754-2008 二进制浮点一致性库及用法（Intel® IEEE 754-2008 Binary Floating-Point Conformance Library and Usage）

Intel® IEEE 754-2008 二进制浮点一致性库提供了 IEEE 754-2008 标准为 binary32 和 binary64 二进制浮点交换格式要求的所有运算。库正确运行的最低要求是 Intel® Pentium® 4 处理器和支持 Intel® 流式 SIMD 扩展 2（Intel® SSE2）指令的操作系统。

该库支持 IEEE 754-2008 标准为二进制浮点运算要求的全部四种舍入方向属性：roundTiesToEven、roundTowardPositive、roundTowardNegative、roundTowardZero。额外的舍入方向属性 roundTiesToAway 不是标准要求的，因此该库不完全支持。默认舍入方向属性设置为 roundTiesToEven。

该库还支持所有强制异常（无效操作、除以零、上溢、下溢和不精确），并在默认异常处理下相应设置标志。标准中可选的替代异常处理不受支持。

bfp754.h 头文件包含库函数的原型。有关可用函数的完整列表，请参阅函数列表（Function List）。用户还需要指定链接器选项 `-lbfp754` 和浮点语义控制选项 `-fp-model strict` 才能使用该库。

注意：libbfp754 库不适用于 SYCL。

libbfp754 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

### 运算（Operations）

IEEE 标准 754-2008 定义了四种类型的运算。

1. 通用计算运算（General-computational operations）：产生正确舍入的浮点或整数结果。这些运算可能发出浮点异常信号。
2. 静默计算运算（Quiet-computational operations）：产生浮点结果。这些运算不发出任何浮点异常信号。
3. 发信号计算运算（Signaling-computational operations）：不产生浮点结果。这些运算可能发出浮点异常信号。
4. 非计算运算（Non-computational operations）：不产生浮点结果。这些运算不发出浮点异常信号。

|  | 产生结果 | 不产生结果 |
| --- | --- | --- |
| 可能发出 FP 异常信号 | 通用计算运算 | 发信号计算运算 |
| 不发出 FP 异常信号 | 静默计算运算 | 非计算运算 |

<!-- ==== PAGE 556 ==== -->


标准还根据运算的浮点操作数格式和通用计算运算的结果格式来区分运算：

1. 同构通用计算运算（Homogenous general-computational operations）：浮点操作数和浮点结果采用相同格式。
2. formatOf 通用计算运算（formatOf general-computational operations）：浮点操作数和浮点结果采用不同格式。

**注意：** IEEE 754-2008 标准要求所有 formatOf 通用计算运算在转换为目标格式之前，必须在不损失任何精度的情况下进行计算。这可能与大多数硬件和软件上这些运算的实现方式不同。

例如，当所有操作数均为 binary64 格式且目标格式为 binary32 时，大多数硬件和软件实现会首先计算在 binary64 中舍入的中间结果，然后将中间结果转换为 binary32。这种双重舍入过程在某些舍入模式下可能产生与标准定义不同的结果。例如：x = 0x3ff0000010000000 = 1.000000000000000000000001_2，y = 0x3ca0000000000000 = 1.0_2*2^(-53)，x+y = 1.00000000000000000000000100000000000000000000000000001_2

当舍入方向属性设置为 roundTiesToEven 时，使用双重舍入过程，加法结果在 binary64 中舍入为 1.000000000000000000000001_2（0x3ff0000010000000），然后将在 binary32 中舍入为 1（0x3f800000）。另一方面，根据标准，加法结果应在 binary32 中舍入为 1.00000000000000000000001_2（0x3f800001）。

### 数据类型（Data Types）

下表将标准中定义运算时使用的格式名称与该库中使用的 C99 类型相关联。

| 格式名称 | 定义 | C99 类型 |
| --- | --- | --- |
| binary32 | IEEE 754-2008 binary32 交换格式 | float |
| binary64 | IEEE 754-2008 binary64 交换格式 | double |
| int | 整数操作数格式 | int、unsigned int、long long int、unsigned long long int |
| int32 | 有符号 32 位整数 | int |
| uint32 | 无符号 32 位整数 | unsigned int |
| int64 | 有符号 64 位整数 | long long int |
| uint64 | 无符号 64 位整数 | unsigned long long int |
<!-- ==== PAGE 557 ==== -->

| 格式名称 | 定义 | C99 类型 |
| --- | --- | --- |
| boolean | 由通用整数类型表示的布尔值 | int |
| enum | 浮点类别的枚举值 | int |
| enum | 浮点基数（radix）的枚举值 | int |
| logBFormat | logB 操作的目标类型及 scaleB 操作的标度指数（scale exponent）操作数类型 | int |
| decimalCharacterSequence | 十进制字符序列 | char* |
| hexCharacterSequence | 十六进制有效数字符序列 | char* |
| exceptionGroup | 以布尔值集合表示的异常集合 | int |
| flags | 状态标志（status flags）集合 | int |
| binaryRoundingDirection | 二进制舍入方向 | int |
| modeGroup | 动态可指定模式（dynamically-specifiable modes） | int |
| void | 无显式操作数或结果 | void |

## Use the Intel® IEEE 754-2008 Binary Floating-Point Conformance Library（使用 Intel® IEEE 754-2008 二进制浮点一致性库）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

要使用该库，请在程序中包含头文件 bfp754.h。

以下示例程序演示了如何在 Linux* OS 上使用该库。

注意：不能在 SYCL 内核（kernel）中使用这些库。

```c
//binary.c
#include <stdio.h>
#include <bfp754.h>
int main(){
  double a64, b64;
  float c32;
  a64 = 1.000000059604644775390625;
  b64 = 1.1102230246251565404236316680908203125e-16;
  c32 = __binary32_add_binary64_binary64(a64, b64);
  printf("The addition result using the libary: %8.8f\n", c32);
  c32 = a64 + b64;
  printf("The addition result without the libary: %8.8f\n", c32);
  return 0;
}
```

<!-- ==== PAGE 558 ==== -->

要编译 binary.c，请使用以下命令：

```bash
icx -fp-model source -fp-model except binary.c –lbfp754
```

a.out 的输出将类似于以下内容：

```
The addition result using the libary: 1.00000012
The addition result without the libary: 1.00000000
```

## 另请参阅

- 函数列表（Function List）

## Function List（函数列表）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于同类通用计算操作的函数：

**同类通用计算操作函数（Homogeneous General-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| ilogb | logB |
| maxnum | maxNum |
| maxnum_mag | maxNumMag |
| minnum | minNum |
| minnum_mag | minNumMag |
| next_down | nextDown |
| next_up | nextUp |
| rem | remainder |
| round_integral_exact | roundToIntegralExact |
| round_integral_nearest_away | roundToIntegralTiesToAway |
| round_integral_nearest_even | roundToIntegralTiesToEven |
| round_integral_negative | roundToIntegralTowardNegative |
| round_integral_positive | roundToIntegralTowardPositive |
| round_integral_zero | roundToIntegralTowardZero |
| scalbn | scaleB |

**通用计算操作函数（General-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| add | addition |
| binary32_to_binary64、binary64_to_binary32 | convertFormat |
| div | division |
| fma | fusedMultiplyAdd |
| from_int32、from_uint32、from_int64、from_uint64 | convert |
| from_hexstring | convertFromHexCharacter |
| from_string | convertFromDecimalCharacter |
| mul | multiplication |
| sqrt | squareRoot |
| sub | subtraction |
| to_hexstring | convertToHexCharacter |
| to_int32_ceil、to_uint32_ceil、to_int64_ceil、to_uint64_ceil | convertToIntegerTowardPositive |
| to_int32_floor、to_uint32_floor、to_int64_floor、to_uint64_floor | convertToIntegerTowardNegative |
| to_int32_int、to_uint32_int、to_int64_int、to_uint64_int | convertToIntegerTowardZero |
| to_int32_rnint、to_uint32_rnint、to_int64_rnint、to_uint64_rnint | convertToIntegerTiesToEven |
| to_int32_rninta、to_uint32_rninta、to_int64_rninta、to_uint64_rninta | convertToIntegerTiesToAway |
| to_int32_xceil、to_uint32_xceil、to_int64_xceil、to_uint64_xceil | convertToIntegerExactTowardPositive |
| to_int32_xfloor、to_uint32_xfloor、to_int64_xfloor、to_uint64_xfloor | convertToIntegerExactTowardNegative |
| to_int32_xint、to_uint32_xint、to_int64_xint、to_uint64_xint | convertToIntegerExactTowardZero |
| to_int32_xrnint、to_uint32_xrnint、to_int64_xrnint、to_uint64_xrnint | convertToIntegerExactTiesToEven |
| to_int32_xrninta、to_uint32_xrninta、to_int64_xrninta、to_uint64_xrninta | convertToIntegerExactTiesToAway |
| to_string | convertToDecimalCharacter |

<!-- ==== PAGE 559 ==== -->

**静默计算操作函数（Quiet-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| abs | abs |
| copy | copy |
| copysign | copySign |
| negate | negate |

<!-- ==== PAGE 560 ==== -->

**信号计算操作函数（Signaling-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| quiet_equal | compareQuietEqual |
| quiet_greater | compareQuietGreater |
| quiet_greater_equal | compareQuietGreaterEqual |
| quiet_greater_unordered | compareQuietGreaterUnordered |
| quiet_less | compareQuietLess |
| quiet_less_equal | compareQuietLessEqual |
| quiet_less_unordered | compareQuietLessUnordered |
| quiet_not_equal | compareQuietNotEqual |
| quiet_not_greater | compareQuietNotGreater |
| quiet_not_less | compareQuietNotLess |
| quiet_ordered | compareQuietOrdered |
| quiet_unordered | compareQuietUnordered |
| signaling_equal | compareSignalingEqual |
| signaling_greater | compareSignalingGreater |
| signaling_greater_equal | compareSignalingGreaterEqual |
| signaling_greater_unordered | compareSignalingGreaterUnordered |
| signaling_less | compareSignalingLess |
| signaling_less_equal | compareSignalingLessEqual |
| signaling_less_unordered | compareSignalingLessUnordered |
| signaling_not_equal | compareSignalingNotEqual |
| signaling_not_greater | compareSignalingNotGreater |
| signaling_not_less | compareSignalingNotLess |

**非计算操作函数（Non-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| class | class |
| defaultMode | defaultModes |
| getBinaryRoundingDirection | getBinaryRoundingDirection |
| is754version1985 | is754version1985 |
| is754version2008 | is754version2008 |
| isCanonical | isCanonical |
| isFinite | isFinite |
| isInfinite | isInfinite |
| isNaN | isNaN |
| isNormal | isNormal |
| isSignaling | isSignaling |
| isSignMinus | isSignMinus |
| isSubnormal | isSubnormal |
| isZero | isZero |
| lowerFlags | lowerFlags |
| radix | radix |
| raiseFlags | raiseFlags |
| restoreFlags | restoreFlags |
| restoreModes | restoreModes |
| saveFlags | saveAllFlags |
| saveModes | saveModes |
| setBinaryRoundingDirection | setBinaryRoundingDirection |
| testFlags | testFlags |
| testSavedFlags | testSavedFlags |
| totalOrder | totalOrder |
| totalOrderMag | totalOrderMag |

<!-- ==== PAGE 561 ==== -->

## Homogeneous General-Computational Operations Functions（同类通用计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于同类通用计算操作的函数：

### round_integral_nearest_even

说明：该函数将浮点数 x 舍入到与其最接近的整数值，恰好居中（tied）的情况舍入到偶数。

调用接口：

```c
float __binary32_round_integral_nearest_even(float x);
double __binary64_round_integral_nearest_even(double x);
```

### round_integral_nearest_away

说明：该函数将浮点数 x 舍入到与其最接近的整数值，恰好居中的情况远离零舍入。

调用接口：

```c
float __binary32_round_integral_nearest_away(float x);
double __binary64_round_integral_nearest_away(double x);
```

<!-- ==== PAGE 562 ==== -->

### round_integral_zero

说明：该函数将浮点数 x 舍入到向零方向的最近整数值。

调用接口：

```c
float __binary32_round_integral_zero(float x);
double __binary64_round_integral_zero(double x);
```

### round_integral_positive

说明：该函数将浮点数 x 舍入到向正无穷方向的最近整数值。

调用接口：

```c
float __binary32_round_integral_positive(float x);
double __binary64_round_integral_positive(double x);
```

### round_integral_negative

说明：该函数将浮点数 x 舍入到向负无穷方向的最近整数值。

调用接口：

```c
float __binary32_round_integral_negative(float x);
double __binary64_round_integral_negative(double x);
```

### round_integral_exact

说明：该函数根据适用的舍入方向，将浮点数 x 舍入到与其最接近的整数值。

调用接口：

```c
float __binary32_round_integral_exact(float x);
double __binary64_round_integral_exact(double x);
```

### next_up

说明：该函数返回与 x 同格式、且大于 x 的最小浮点数。

调用接口：

```c
float __binary32_next_up(float x);
double __binary64_next_up(double x);
```

### next_down

说明：该函数返回与 x 同格式、且小于 x 的最大浮点数。

调用接口：

```c
float __binary32_next_down(float x);
double __binary64_next_down(double x);
```

### rem

说明：该函数返回 x 和 y 的余数（remainder）。

调用接口：

```c
float __binary32_rem(float x, float y);
double __binary64_rem(double x, double y);
```

<!-- ==== PAGE 563 ==== -->

### minnum

说明：该函数返回 x 和 y 中的最小值。

调用接口：

```c
float __binary32_minnum(float x, float y);
double __binary64_minnum(double x, double y);
```

### maxnum

说明：该函数返回 x 和 y 中的最大值。

调用接口：

```c
float __binary32_maxnum(float x, float y);
double __binary64_maxnum(double x, double y);
```

### minnum_mag

说明：该函数返回 x 和 y 中绝对值最小的值。

调用接口：

```c
float __binary32_minnum_mag(float x, float y);
double __binary64_minnum_mag(double x, double y);
```

### maxnum_mag

说明：该函数返回 x 和 y 中绝对值最大的值。

调用接口：

```c
float __binary32_maxnum_mag(float x, float y);
double __binary64_maxnum_mag(double x, double y);
```

### scalbn

说明：该函数计算 x × 2^n，其中 n 为整数值。

调用接口：

```c
float __binary32_scalbn(float x, int n);
double __binary64_scalbn(double x, int n);
```

### ilogb

说明：该函数以整数形式返回 x 的指数（exponent）部分。

调用接口：

```c
int __binary32_ilogb(float x);
int __binary64_ilogb(double x);
```

## General-Computational Operation Functions（通用计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于 formatOf 通用计算操作的函数：

<!-- ==== PAGE 564 ==== -->

### add

说明：该函数计算两个浮点数之和，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_add_binary32_binary32(float x, float y);
float __binary32_add_binary32_binary64(float x, double y);
float __binary32_add_binary64_binary32(double x, float y);
float __binary32_add_binary64_binary64(double x, double y);
double __binary64_add_binary32_binary32(float x, float y);
double __binary64_add_binary32_binary64(float x, double y);
double __binary64_add_binary64_binary32(double x, float y);
double __binary64_add_binary64_binary64(double x, double y);
```

### sub

说明：该函数计算两个浮点数之差，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_sub_binary32_binary32(float x, float y);
float __binary32_sub_binary32_binary64(float x, double y);
float __binary32_sub_binary64_binary32(double x, float y);
float __binary32_sub_binary64_binary64(double x, double y);
double __binary64_sub_binary32_binary32(float x, float y);
double __binary64_sub_binary32_binary64(float x, double y);
double __binary64_sub_binary64_binary32(double x, float y);
double __binary64_sub_binary64_binary64(double x, double y);
```

### mul

说明：该函数计算两个浮点数之积，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_mul_binary32_binary32(float x, float y);
float __binary32_mul_binary32_binary64(float x, double y);
float __binary32_mul_binary64_binary32(double x, float y);
float __binary32_mul_binary64_binary64(double x, double y);
double __binary64_mul_binary32_binary32(float x, float y);
double __binary64_mul_binary32_binary64(float x, double y);
double __binary64_mul_binary64_binary32(double x, float y);
double __binary64_mul_binary64_binary64(double x, double y);
```

### div

说明：该函数计算两个浮点数之商，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_div_binary32_binary32(float x, float y);
float __binary32_div_binary32_binary64(float x, double y);
float __binary32_div_binary64_binary32(double x, float y);
float __binary32_div_binary64_binary64(double x, double y);
double __binary64_div_binary32_binary32(float x, float y);
```

<!-- ==== PAGE 565 ==== -->

```c
double __binary64_div_binary32_binary64(float x, double y);
double __binary64_div_binary64_binary32(double x, float y);
double __binary64_div_binary64_binary64(double x, double y);
```

### sqrt

说明：该函数计算浮点数的平方根，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_sqrt_binary32(float x);
float __binary32_sqrt_binary64(double x);
double __binary32_sqrt_binary32(float x);
double __binary32_sqrt_binary64(double x);
```

### fma

说明：该函数计算三个浮点数 x、y 和 z 的融合乘加（fused multiply and add），即 (x×y) + z；然后将结果转换为目标格式。

调用接口：

```c
float __binary32_fma_binary32_binary32_binary32(float x, float y, float z);
float __binary32_fma_binary32_binary32_binary64(float x, float y, double z);
float __binary32_fma_binary32_binary64_binary32(float x, double y, float z);
float __binary32_fma_binary32_binary64_binary64(float x, double y, double z);
float __binary32_fma_binary64_binary32_binary32(double x, float y, float z);
float __binary32_fma_binary64_binary32_binary64(double x, float y, double z);
float __binary32_fma_binary64_binary64_binary32(double x, double y, float z);
float __binary32_fma_binary64_binary64_binary64(double x, double y, double z);
double __binary64_fma_binary32_binary32_binary32(float x, float y, float z);
double __binary64_fma_binary32_binary32_binary64(float x, float y, double z);
double __binary64_fma_binary32_binary64_binary32(float x, double y, float z);
double __binary64_fma_binary32_binary64_binary64(float x, double y, double z);
double __binary64_fma_binary64_binary32_binary32(double x, float y, float z);
double __binary64_fma_binary64_binary32_binary64(double x, float y, double z);
double __binary64_fma_binary64_binary64_binary32(double x, double y, float z);
double __binary64_fma_binary64_binary64_binary64(double x, double y, double z);
```

### from_int32 / from_uint32 / from_int64 / from_uint64

说明：该函数将指定整数格式的整数值转换为浮点数。

调用接口：

```c
float __binary32_from_int32(int n);
double __binary64_from_int32(int n);
float __binary32_from_uint32(unsigned int n);
double __binary64_from_uint32(unsigned int n);
float __binary32_from_int64(long long int n);
double __binary64_from_int64(long long int n);
float __binary32_from_uint64(unsigned long long int n);
double __binary64_from_uint64(unsigned long long int n);
```

<!-- ==== PAGE 566 ==== -->

### to_int32_rnint / to_uint32_rnint / to_int64_rnint / to_uint64_rnint

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况舍入到偶数，不引发不精确（inexact）异常。

调用接口：

```c
int __binary32_to_int32_rnint(float x);
int __binary64_to_int32_rnint(double x);
unsigned int __binary32_to_uint32_rnint(float x);
unsigned int __binary64_to_uint32_rnint(double x);
long long int __binary32_to_int64_rnint(float x);
long long int __binary64_to_int64_rnint(double x);
unsigned long long int __binary32_to_uint64_rnint(float x);
unsigned long long int __binary64_to_uint64_rnint(double x);
```

### to_int32_int / to_uint32_int / to_int64_int / to_uint64_int

说明：该函数将浮点数舍入为指定整数格式的向零方向的最近整数值，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_int(float x);
int __binary64_to_int32_int(double x);
unsigned int __binary32_to_uint32_int(float x);
unsigned int __binary64_to_uint32_int(double x);
long long int __binary32_to_int64_int(float x);
long long int __binary64_to_int64_int(double x);
unsigned long long int __binary32_to_uint64_int(float x);
unsigned long long int __binary64_to_uint64_int(double x);
```

### to_int32_ceil / to_uint32_ceil / to_int64_ceil / to_uint64_ceil

说明：该函数将浮点数舍入为指定整数格式的向正无穷方向的最近整数值，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_ceil(float x);
int __binary64_to_int32_ceil(double x);
unsigned int __binary32_to_uint32_ceil(float x);
unsigned int __binary64_to_uint32_ceil(double x);
long long int __binary32_to_int64_ceil(float x);
long long int __binary64_to_int64_ceil(double x);
unsigned long long int __binary32_to_uint64_ceil(float x);
unsigned long long int __binary64_to_uint64_ceil(double x);
```

### to_int32_floor / to_uint32_floor / to_int64_floor / to_uint64_floor

说明：该函数将浮点数舍入为指定整数格式的向负无穷方向的最近整数值，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_floor(float x);
int __binary64_to_int32_floor(double x);
unsigned int __binary32_to_uint32_floor(float x);
unsigned int __binary64_to_uint32_floor(double x);
long long int __binary32_to_int64_floor(float x);
```

<!-- ==== PAGE 567 ==== -->

```c
long long int __binary64_to_int64_floor(double x);
unsigned long long int __binary32_to_uint64_floor(float x);
unsigned long long int __binary64_to_uint64_floor(double x);
```

### to_int32_rninta / to_uint32_rninta / to_int64_rninta / to_uint64_rninta

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况远离零舍入，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_rninta(float x);
int __binary64_to_int32_rninta(double x);
unsigned int __binary32_to_uint32_rninta(float x);
unsigned int __binary64_to_uint32_rninta(double x);
long long int __binary32_to_int64_rninta(float x);
long long int __binary64_to_int64_rninta(double x);
unsigned long long int __binary32_to_uint64_rninta(float x);
unsigned long long int __binary64_to_uint64_rninta(double x);
```

### to_int32_xrnint / to_uint32_xrnint / to_int64_xrnint / to_uint64_xrnint

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况舍入到偶数，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xrnint(float x);
int __binary64_to_int32_xrnint(double x);
unsigned int __binary32_to_uint32_xrnint(float x);
unsigned int __binary64_to_uint32_xrnint(double x);
long long int __binary32_to_int64_xrnint(float x);
long long int __binary64_to_int64_xrnint(double x);
unsigned long long int __binary32_to_uint64_xrnint(float x);
unsigned long long int __binary64_to_uint64_xrnint(double x);
```

### to_int32_xint / to_uint32_xint / to_int64_xint / to_uint64_xint

说明：该函数将浮点数舍入为指定整数格式的向零方向的最近整数值，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xint(float x);
int __binary64_to_int32_xint(double x);
unsigned int __binary32_to_uint32_xint(float x);
unsigned int __binary64_to_uint32_xint(double x);
long long int __binary32_to_int64_xint(float x);
long long int __binary64_to_int64_xint(double x);
unsigned long long int __binary32_to_uint64_xint(float x);
unsigned long long int __binary64_to_uint64_xint(double x);
```

### to_int32_xceil / to_uint32_xceil / to_int64_xceil / to_uint64_xceil

说明：该函数将浮点数舍入为指定整数格式的向正无穷方向的最近整数值，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xceil(float x);
int __binary64_to_int32_xceil(double x);
```

<!-- ==== PAGE 568 ==== -->

```c
unsigned int __binary32_to_uint32_xceil(float x);
unsigned int __binary64_to_uint32_xceil(double x);
long long int __binary32_to_int64_xceil(float x);
long long int __binary64_to_int64_xceil(double x);
unsigned long long int __binary32_to_uint64_xceil(float x);
unsigned long long int __binary64_to_uint64_xceil(double x);
```

### to_int32_xfloor / to_uint32_xfloor / to_int64_xfloor / to_uint64_xfloor

说明：该函数将浮点数舍入为指定整数格式的向负无穷方向的最近整数值，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xfloor(float x);
int __binary64_to_int32_xfloor(double x);
unsigned int __binary32_to_uint32_xfloor(float x);
unsigned int __binary64_to_uint32_xfloor(double x);
long long int __binary32_to_int64_xfloor(float x);
long long int __binary64_to_int64_xfloor(double x);
unsigned long long int __binary32_to_uint64_xfloor(float x);
unsigned long long int __binary64_to_uint64_xfloor(double x);
```

### to_int32_xrninta / to_uint32_xrninta / to_int64_xrninta / to_uint64_xrninta

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况远离零舍入，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xrninta(float x);
int __binary64_to_int32_xrninta(double x);
unsigned int __binary32_to_uint32_xrninta(float x);
unsigned int __binary64_to_uint32_xrninta(double x);
long long int __binary32_to_int64_xrninta(float x);
long long int __binary64_to_int64_xrninta(double x);
unsigned long long int __binary32_to_uint64_xrninta(float x);
unsigned long long int __binary64_to_uint64_xrninta(double x);
```

### binary32_to_binary64

说明：该函数将 binary32 格式的浮点数转换为 binary64 格式。

调用接口：

```c
double __binary32_to_binary64(float x);
```

### binary64_to_binary32

说明：该函数将 binary64 格式的浮点数舍入为 binary32 格式。

调用接口：

```c
float __binary64_to_binary32(double x);
```

### from_string

说明：该函数将十进制字符序列转换为浮点数。

调用接口：

```c
float __binary32_from_string(char * s);
double __binary64_from_string(char * s);
```

<!-- ==== PAGE 569 ==== -->

### to_string

说明：该函数将浮点数转换为十进制字符序列。

调用接口：

```c
void__binary32_to_string(char * s, float x);
void__binary64_to_string(char * s, double x);
```

### from_hexstring

说明：该函数将十六进制字符序列转换为浮点数。

调用接口：

```c
float __binary32_from_hexstring(char * s);
double __binary64_from_hexstring(char * s);
```

### to_hexstring

说明：该函数将浮点数转换为十六进制字符序列。

调用接口：

```c
void__binary32_to_hexstring(cgar * s, float x);
void__binary64_to_hexstring(char * s, double x);
```

## Quiet-Computational Operations Functions（静默计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于静默计算操作的函数：

### copy

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号保持不变。

调用接口：

```c
float __binary32_copy(float x);
double __binary64_copy(double x);
```

### negate

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号取反。

调用接口：

```c
float __binary32_negate(float x);
double __binary64_negate(double x);
```

### abs

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号设为正。

调用接口：

```c
float __binary32_abs(float x);
double __binary64_abs(double x);
```

<!-- ==== PAGE 570 ==== -->

### copysign

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号与 y 相同。

调用接口：

```c
float __binary32_copysign(float x, float y);
double __binary64_copysign(double x, double y);
```

注意：对于列出的静默计算操作函数，当第一个输入为信号 NaN（signaling NaN）时，标准允许两种不同的结果。该操作要么引发无效操作（invalid operation）异常并以静默化后的信号 NaN 作为输出，要么不引发任何异常而直接以信号 NaN 作为输出。

## Signaling-Computational Operations Functions（信号计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于信号计算操作的函数：

### quiet_equal

说明：当两个输入 x 和 y 的关系为相等时，该函数返回 1（真），否则返回 0（假）。当输入中包含信号 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_equal_binary32 (float x, float y);
int __binary32_quiet_equal_binary64(float x, double y);
int __binary64_quiet_equal_binary32(double x, float y);
int __binary64_quiet_equal_ binary64(double x, double y);
```

### quiet_not_equal

说明：当两个输入 x 和 y 的关系为不相等时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_not_equal_binary32(float x, float y);
int __binary32_quiet_not_equal_binary64(float x, double y);
int __binary64_quiet_not_equal_binary32(double x, float y);
int __binary64_quiet_not_equal_binary64(double x, double y);
```

### signaling_equal

说明：当两个输入 x 和 y 的关系为相等时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_equal_binary32(float x, float y);
int __binary32_signaling_equal_binary64(float x, double y);
```

<!-- ==== PAGE 571 ==== -->

```c
int __binary64_signaling_equal_binary32(double x, float y);
int __binary64_signaling_equal_binary64(double x, double y);
```

### signaling_greater

说明：当两个输入 x 和 y 的关系为大于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_greater_binary32(float x, float y);
int __binary32_signaling_greater_binary64(float x, double y);
int __binary64_signaling_greater_binary32(double x, float y);
int __binary64_signaling_greater_binary64(double x, double y);
```

### signaling_greater_equal

说明：当两个输入 x 和 y 的关系为大于或等于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_greater_equal_binary32(float x, float y);
int __binary32_signaling_greater_equal_binary64(float x, double y);
int __binary64_signaling_greater_equal_binary32(double x, float y);
int __binary64_signaling_greater_equal_binary64(double x, double y);
```

### signaling_less

说明：当两个输入 x 和 y 的关系为小于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_less_binary32(float x, float y);
int __binary32_signaling_less_binary64(float x, double y);
int __binary64_signaling_less_binary32(double x, float y);
int __binary64_signaling_less_binary64(double x, double y);
```

### signaling_less_equal

说明：当两个输入 x 和 y 的关系为小于或等于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_less_equal_binary32(float x, float y);
int __binary32_signaling_less_equal_binary64(float x, double y);
int __binary64_signaling_less_equal_binary32(double x, float y);
int __binary64_signaling_less_equal_binary64(double x, double y);
```

### signaling_not_equal

说明：当两个输入 x 和 y 的关系为不相等时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_not_equal_binary32(float x, float y);
int __binary32_signaling_not_equal_binary64(float x, double y);
int __binary64_signaling_not_equal_binary32(double x, float y);
int __binary64_signaling_not_equal_binary64(double x, double y);
```

<!-- ==== PAGE 572 ==== -->

### signaling_not_greater

说明：当两个输入 x 和 y 的关系为不大于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_not_greater_binary32(float x, float y);
int __binary32_signaling_not_greater_binary64(float x, double y);
int __binary64_signaling_not_greater_binary32(double x, float y);
int __binary64_signaling_not_greater_binary64(double x, double y);
```

### signaling_less_unordered

说明：当两个输入 x 和 y 的关系为小于或无序（unordered）时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_less_unordered_binary32(float x, float y);
int __binary32_signaling_less_unordered_binary64(float x, double y);
int __binary64_signaling_less_unordered_binary32(double x, float y);
int __binary64_signaling_less_unordered_binary64(double x, double y);
```

### signaling_not_less

说明：当两个输入 x 和 y 的关系为不小于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_not_less_ binary32(float x, float y);
int __binary32_signaling_not_less_binary64(float x, double y);
int __binary64_signaling_not_less_binary32(double x, float y);
int __binary64_signaling_not_less_binary64 (double x, double y);
```

### signaling_greater_unordered

说明：当两个输入 x 和 y 的关系为大于或无序时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_greater_unordered_binary32(float x, float y);
int __binary32_signaling_greater_unordered_binary64(float x, double y);
int __binary64_ signaling_greater_unordered_binary32(double x, float y);
int __binary64_signaling_greater_unordered_binary64(double x, double y);
```

### quiet_greater

说明：当两个输入 x 和 y 的关系为大于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_greater_binary32(float x, float y);
int __binary32_quiet_greater_binary64(float x, double y);
int __binary64_quiet_greater_binary32(double x, float y);
int __binary64_quiet_greater_binary64(double x, double y);
```

<!-- ==== PAGE 573 ==== -->

### quiet_greater_equal

说明：当两个输入 x 和 y 的关系为大于或等于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_greater_equal_binary32(float x, float y);
int __binary32_quiet_greater_equal_binary64(float x, double y);
int __binary64_quiet_greater_equal_binary32(double x, float y);
int __binary64_quiet_greater_equal_binary64(double x, double y);
```

### quiet_less

说明：当两个输入 x 和 y 的关系为小于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_less_binary32(float x, float y);
int __binary32_quiet_less_binary64(float x, double y);
int __binary64_quiet_less_binary32(double x, float y);
int __binary64_quiet_less_binary64(double x, double y);
```

### quiet_less_equal

说明：当两个输入 x 和 y 的关系为小于或等于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_less_equal_binary32(float x, float y);
int __binary32_quiet_less_equal_binary64(float x, double y)
int __binary64_quiet_less_equal_binary32(double x, float y);
int __binary64_quiet_less_equal_binary64(double x, double y);
```

### quiet_unordered

说明：当两个输入 x 和 y 的关系为无序时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_unordered_binary32(float x, float y);
int __binary32_quiet_unordered_binary64(float x, double y);
int __binary64_quiet_unordered_binary32(double x, float y);
int __binary64_quiet_unordered_binary64(double x, double y);
```

### quiet_not_greater

说明：当两个输入 x 和 y 的关系为不大于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_not_greater_binary32(float x, float y);
int __binary32_quiet_not_greater_binary64(float x, double y);
int __binary64_quiet_not_greater_binary32(double x, float y);
```

<!-- ==== PAGE 574 ==== -->

```c
int __binary64_quiet_not_greater_binary64(double x, double y);
```

### quiet_less_unordered

说明：当两个输入 x 和 y 的关系为小于或无序时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_less_unordered_binary32(float x, float y);
int __binary32_quiet_less_unordered_binary64(float x, double y);
int __binary64_quiet_less_unordered_binary32(double x, float y);
int __binary64_quiet_less_unordered_binary64(double x, double y);
```

### quiet_not_less

说明：当两个输入 x 和 y 的关系为不小于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_not_less_binary32(float x, float y);
int __binary32_quiet_not_less_binary64(float x, double y);
int __binary64_quiet_not_less_binary32(double x, float y);
int __binary64_quiet_not_less_binary64(double x, double y);
```

### quiet_greater_unordered

说明：当两个输入 x 和 y 的关系为大于或无序时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_greater_unordered_binary32(float x, float y);
int __binary32_quiet_greater_unordered_binary64(float x, double y);
int __binary64_quiet_greater_unordered_binary32(double x, float y);
int __binary64_quiet_greater_unordered_binary64(double x, double y);
```

### quiet_ordered

说明：当两个输入 x 和 y 的关系为有序（ordered）时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_ordered_binary32(float x, float y);
int __binary32_quiet_ordered_binary64(float x, double y);
int __binary64_quiet_ordered_binary32(double x, float y);
int __binary64_quiet_ordered_binary64(double x, double y);
```

## Non-Computational Operations Functions（非计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于非计算操作的函数：

<!-- ==== PAGE 575 ==== -->

### is754version1985

说明：当且仅当此编程环境符合 IEEE Std. 754-1985 时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_is754version1985(void);
```

注意：此库中的该函数始终返回 0。

### is754version2008

说明：当且仅当此编程环境符合 IEEE Std. 754-2008 时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_is754version2008(void);
```

注意：此库中的该函数始终返回 1。

### class

说明：该函数返回输入浮点数 x 所属的十个类别之一：signalingNaN、quietNaN、negativeInfinity、negativeNormal、negativeSubnormal、negativeZero、positiveZero、positiveSubnormal、positiveNormal、positiveInfinity。

| 返回值 | 类别 |
| --- | --- |
| 0 | signalingNaN |
| 1 | quietNaN |
| 2 | negativeInfinity |
| 3 | negativeNormal |
| 4 | negativeSubnormal |
| 5 | negativeZero |
| 6 | positiveZero |
| 7 | positiveSubnormal |
| 8 | positiveNormal |
| 9 | positiveInfinity |

调用接口：

```c
int __binary32_class(float x);
int __binary64_class(double x);
```

<!-- ==== PAGE 576 ==== -->

### isSignMinus

说明：当且仅当其参数具有负号时，该函数返回 1。

调用接口：

```c
int __binary32_isSignMinus(float x);
int __binary64_isSignMinus(double x);
```

### isNormal

说明：当且仅当其参数是正规数（normal，即非零、非次正规数、非无穷、非 NaN）时，该函数返回 1。

调用接口：

```c
int __binary32_isNormal(float x);
int __binary64_isNormal(double x);
```

### isFinite

说明：当且仅当其参数是有限数（finite，即非无穷、非 NaN）时，该函数返回 1。

调用接口：

```c
int __binary32_isFinite(float x);
int __binary64_isFinite(double x);
```

### isZero

说明：当且仅当其参数为 ±0 时，该函数返回 1。

调用接口：

```c
int __binary32_isZero(float x);
int __binary64_isZero(double x);
```

### isSubnormal

说明：当且仅当其参数是次正规数（subnormal）时，该函数返回 1。

调用接口：

```c
int __binary32_isSubnormal(float x);
int __binary64_isSubnormal(double x);
```

### isInfinite

说明：当且仅当其参数为无穷时，该函数返回 1。

调用接口：

```c
int __binary32_isInfinite(float x);
int __binary64_isInfinite(double x);
```

### isNaN

说明：当且仅当其参数为 NaN 时，该函数返回 1。

调用接口：

```c
int __binary32_isNaN(float x);
int __binary64_isNaN(double x);
```

### isSignaling

说明：当且仅当其参数是信号 NaN 时，该函数返回 1。

调用接口：

```c
int __binary32_isSignaling(float x);
```

<!-- ==== PAGE 577 ==== -->

```c
int __binary64_isSignaling(double x);
```

### isCanonical

说明：当且仅当其参数是规范形式（canonical）的有限数、无穷或 NaN 时，该函数返回 1。

调用接口：

```c
int __binary32_isCanonical(float x);
int __binary64_isCanonical(double x);
```

注意：此库中的该函数始终返回 1，因为只期望出现规范形式的浮点数。

### radix

说明：该函数返回输入浮点数格式的基数（radix）。

调用接口：

```c
int __binary32_radix(float x);
int __binary64_radix(double x);
```

注意：此库中的该函数始终返回 2，因为该库是为二进制浮点数设计的。

### totalOrder

说明：当且仅当两个浮点输入 x 和 y 完全有序（total ordered）时，该函数返回 1，否则返回 0。

调用接口：

```c
int _binary32_totalOrder(float x, float y);
int _binary64_totalOrder(double x, double y);
```

### totalOrderMag

说明：totalOrderMag(x, y) 与 totalOrder(abs(x), abs(y)) 相同。

调用接口：

```c
int _binary32_totalOrderMag(float x, float y);
int _binary64_totalOrderMag(double x, double y);
```

### lowerFlags

说明：该函数降低（lower）输入所指定的异常组（exception group）的标志（flags）。

| 值 | 异常名称 |
| --- | --- |
| 1 | __BFP754_INVALID |
| 2 | __BFP754_DIVBYZERO |
| 4 | __BFP754_OVERFLOW |

<!-- ==== PAGE 578 ==== -->

| 值 | 异常名称 |
| --- | --- |
| 8 | __BFP754_UNDERFLOW |
| 16 | __BFP754_INEXACT |

调用接口：

```c
void __binary_lowerFlags(int x);
```

### raiseFlags

说明：该函数引发（raise）输入所指定的异常组的标志。

调用接口：

```c
void __binary_raiseFlags(int x);
```

### testFlags

说明：当且仅当输入所指定的异常组中任一标志已被引发时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_testFlags(int x);
```

### testSavedFlags

说明：当且仅当输入 y 所指定的异常组中任一标志在 x 中已被引发时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_testSavedFlags(int x, int y);
```

### restoreFlags

说明：该函数将标志恢复为 x 所表示的状态。

调用接口：

```c
void __binary_restoreFlags(int x);
```

### saveFlags

说明：该函数返回所有状态标志状态的表示。

调用接口：

```c
int __binary_saveFlags(void);
```

### getBinaryRoundingDirection

说明：该函数返回表示当前所用舍入方向的整数。

| 值 | 异常名称 |
| --- | --- |
| 0 | __BFP754_ROUND_TO_NEAREST_EVEN |
| 1 | __BFP754_ROUND_TOWARD_POSITIVE |
| 2 | __BFP754_ROUND_TOWARD_NEGATIVE |
| 3 | __BFP754_ROUND_TOWARD_ZERO |

调用接口：

```c
int __binary_getBinaryRoundingDirection(void);
```

<!-- ==== PAGE 579 ==== -->

### setBinaryRoundingDirection

说明：该函数根据输入整数设置舍入方向。

调用接口：

```c
void __binary_setBinaryRoundingDirection(int x);
```

### saveModes

说明：该函数保存所有动态可指定模式的值。

调用接口：

```c
int __binary_saveModes(void);
```

注意：saveModes 的行为与 getBinaryRoundingDirection 相同，因为舍入模式是唯一受支持的动态可指定模式。

### restoreModes

说明：该函数将所有动态可指定模式的值恢复为输入值。

调用接口：

```c
int __binary_restoreModes(void);
```

注意：restoreModes 的行为与 setBinaryRoundingDirection 相同，因为舍入模式是唯一受支持的动态可指定模式。

### defaultMode

说明：该函数将所有动态可指定模式的值设置为默认值。

调用接口：

```c
void __binary_defaultMode(void);
```

注意：defaultMode 将舍入方向属性设置为 roundTiesToEven，因为舍入模式是唯一受支持的动态可指定模式。

## Intel's Numeric String Conversion Library（Intel 数字字符串转换库）

Intel 数字字符串转换库（Numeric String Conversion Library）libistrconv 提供了一系列用于在 ASCII 字符串与 C 数据类型之间进行转换的例程，这些例程针对性能进行了优化。

#### 产品与性能信息（Product and Performance Information）

性能因用途、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

<!-- ==== PAGE 580 ==== -->

## Use Intel's Numeric String Conversion Library（使用 Intel 数字字符串转换库）

Intel 数字字符串转换库 libistrconv 提供了一系列用于在 ASCII 字符串与 C 数据类型之间进行转换的例程，这些例程针对性能进行了优化。istrconv.h 头文件声明了库函数的原型（prototypes）。

在 Linux* 平台上，您可以将 libistrconv 库链接为静态库或共享库。在 Windows* 平台上，您只能将 libistrconv 链接为静态库。

### Use Intel's Numeric String Conversion Library（使用 Intel 数字字符串转换库）

要使用 libistrconv 库，请在程序中包含头文件 istrconv.h。

考虑以下演示如何在该库的辅助下于字符串与浮点数据类型之间进行转换的 conv.c 示例文件。

```c
// conv.c 
#include <stdio.h> 
#include <istrconv.h> 
#define LENGTH 20 
int main() {
 const char pi[] = "3.14159265358979323";
 char s[LENGTH];
 int prec;
 float fx;
 double dx;
 printf("PI: %s\n", pi);
 printf("single-precision\n");
 fx = __IML_string_to_float(pi, NULL);
 prec = 6;
 __IML_float_to_string(s, LENGTH, prec, fx);
 printf("prec: %2d, val: %s\n", prec, s);
 printf("double-precision\n");
 dx = __IML_string_to_double(pi, NULL);
 prec = 15;
 __IML_double_to_string(s, LENGTH, prec, dx);
 printf("prec: %2d, val: %s\n", prec, s);    
 return 0; 
}
```

要使用 Intel 数字字符串转换库（libistrconv）编译 conv.c 文件，请使用以下命令之一。有关所有可用的编译器和驱动程序的信息，请参阅「调用编译器」（Invoke the Compiler）。

**Linux**

```bash
icpx conv.c –libistrconv
```

**Windows**

```bash
icx conv.c libistrconv.lib
```

编译此示例并运行程序后，您应得到以下结果：

```
PI: 3.14159265358979323 
single-precision        
prec: 6, val: 3.14159 
double-precision        
prec: 15, val: 3.14159265358979
```

<!-- ==== PAGE 581 ==== -->

## Integer Conversion Functions Optimized with SSE4.2 Instructions（使用 SSE4.2 指令优化的整数转换函数）

以下整数转换函数使用 SSE4.2 字符串处理指令进行了优化，以获得更好的性能：

- __IML_int_to_string
- __IML_uint_to_string
- __IML_int64_to_string
- __IML_uint64_to_string
- __IML_i_to_str
- __IML_u_to_str
- __IML_ll_to_str
- __IML_ull_to_str
- __IML_string_to_int
- __IML_string_to_uint
- __IML_string_to_int64
- __IML_string_to_uint64
- __IML_str_to_i
- __IML_str_to_u
- __IML_str_to_ll
- __IML_str_to_ull

在以下情况下可以部署这些函数的 SSE4.2 优化版本：

- 在 post-SSE4.2 处理器上通过 Intel 运行时处理器调度（runtime processor dispatching）自动使用
- 通过在包含 `<istrconv.h>` 的 C 预处理器中定义「__SSE4_2__」宏直接调用

在以下情况下可以部署这些函数的通用版本：

- 在 pre-SSE4.2 处理器上通过 Intel 运行时处理器调度自动使用
- 通过在函数名后添加 _generic 后缀直接调用

这些函数的 SSE4.2 优化版本将字符串直接在内存与 XMM 寄存器之间移动，以最大限度地提高性能。这些函数不会覆盖边界之外的内存；但是，当紧随字符串之后的内存位置未分配或不可访问时，这可能会引入内存访问违规（memory access violation）。担心潜在内存访问违规的用户应改用通用版本。

## Function List（函数列表）

本主题列出了 Intel 数字字符串转换库（libistrconv）的函数。

### Routines to Convert Floating-point Numbers to ASCII Strings（将浮点数转换为 ASCII 字符串的例程）

Intel 数字字符串转换库支持以下函数，用于将浮点数 x 以各种格式转换为字符串 s，其中 l 表示允许完整转换的格式化字符串的长度（不包括空终止符）。

#### __IML_float_to_string、__IML_double_to_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*g, p, x) 类似，其中 p 指定定点或指数计数法格式中的最大有效数字位数。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_float_to_string(char * s, size_t n, int p, float x);
int __IML_double_to_string(char * s, size_t n, int p, double x);
```

#### __IML_float_to_string_f、__IML_double_to_string_f

<!-- ==== PAGE 582 ==== -->

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*f, p, x) 类似，其中 p 指定定点计数法格式中小数点后的位数。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_float_to_string_f(char * s, size_t n, int p, float x);
int __IML_double_to_string_f(char * s, size_t n, int p, double x);
```

#### __IML_float_to_string_e、__IML_double_to_string_e

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*e, p, x) 类似，其中 p 指定指数计数法格式中小数点后的位数。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_float_to_string_e(char * s, size_t n, int p, float x);
int __IML_double_to_string_e(char * s, size_t n, int p, double x);
```

#### __IML_f_to_str、__IML_d_to_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*g, p, x) 类似，其中 p 指定定点或指数计数法格式中的最大有效数字位数。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_f_to_str(char * s, size_t n, int p, float x);
int __IML_d_to_str(char * s, size_t n, int p, double x);
```

#### __IML_f_to_str_f、__IML_d_to_str_f

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*f, p, x) 类似，其中 p 指定定点计数法格式中小数点后的位数。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_f_to_str_f(char * s, size_t n, int p, float x);
int __IML_d_to_str_f(char * s, size_t n, int p, double x);
```

#### __IML_f_to_str_e、__IML_d_to_str_e

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*e, p, x) 类似，其中 p 指定指数计数法格式中小数点后的位数。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_f_to_str_e(char * s, size_t n, int p, float x);
```

<!-- ==== PAGE 583 ==== -->

```c
int __IML_d_to_str_e(char * s, size_t n, int p, double x);
```

### Routines to Convert Integers to ASCII Strings（将整数转换为 ASCII 字符串的例程）

Intel 数字字符串转换库支持以下函数，用于将整数 x 转换为字符串 s，其中 l 表示允许完整转换的格式化字符串的长度（不包括空终止符）。

#### __IML_int_to_string、__IML_uint_to_string、__IML_int64_to_string、__IML_uint64_to_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[d|u|lld|llu], x) 类似。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_int_to_string(char * s, size_t n, int x);
int __IML_uint_to_string(char * s, size_t n, unsigned int x);
int __IML_int64_to_string(char * s, size_t n, long long x);
int __IML_uint64_to_string(char * s, size_t n, unsigned long long x);
```

#### __IML_int_to_oct_string、__IML_uint_to_oct_string、__IML_int64_to_oct_string、__IML_uint64_to_oct_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[o|llo], x) 类似。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_int_to_oct_string(char * s, size_t n, int x);
int __IML_uint_to_oct_string(char * s, size_t n, unsigned int x);
int __IML_int64_to_oct_string(char * s, size_t n, long long x);
int __IML_uint64_to_oct_string(char * s, size_t n, unsigned long long x);
```

#### __IML_int_to_hex_string、__IML_uint_to_hex_string、__IML_int64_to_hex_string、__IML_uint64_to_hex_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[x|llx], x) 类似。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_int_to_hex_string(char * s, size_t n, int x);
int __IML_uint_to_hex_string(char * s, size_t n, unsigned int x);
int __IML_int64_to_hex_string(char * s, size_t n, long long x);
int __IML_uint64_to_hex_string(char * s, size_t n, unsigned long long x);
```

#### __IML_i_to_str、__IML_u_to_str、__IML_ll_to_str、__IML_ull_to_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[d|u|lld|llu], x) 类似。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l，否则结果未定义。

<!-- ==== PAGE 584 ==== -->

调用接口：

```c
int __IML_i_to_str(char * s, size_t n, int x);
int __IML_u_to_str(char * s, size_t n, unsigned int x);
int __IML_ll_to_str(char * s, size_t n, long long x);
int __IML_ull_to_str(char * s, size_t n, unsigned long long x);
```

#### __IML_i_to_oct_str、__IML_u_to_oct_str、__IML_ll_to_oct_str、__IML_ull_to_oct_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[o|llo], x) 类似。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l，否则结果未定义。

调用接口：

```c
int __IML_i_to_oct_str(char * s, size_t n, int x);
int __IML_u_to_oct_str(char * s, size_t n, unsigned int x);
int __IML_ll_to_oct_str(char * s, size_t n, long long x);
int __IML_ull_to_oct_str(char * s, size_t n, unsigned long long x);
```

#### __IML_i_to_hex_str、__IML_u_to_hex_str、__IML_ll_to_hex_str、__IML_ull_to_hex_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[x|llx], x) 类似。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l，否则结果未定义。

调用接口：

```c
int __IML_i_to_hex_str(char * s, size_t n, int x);
int __IML_u_to_hex_str(char * s, size_t n, unsigned int x);
int __IML_ll_to_hex_str(char * s, size_t n, long long x);
int __IML_ull_to_hex_str(char * s, size_t n, unsigned long long x);
```

### Routines to Convert ASCII Strings to Floating-point Numbers（将 ASCII 字符串转换为浮点数的例程）

Intel 数字字符串转换库支持以下函数，用于将十进制字符串 s 的初始部分转换为浮点数 x。如果无法进行任何转换，则返回零。如果正确值超出返回类型的范围，则返回加号（+）或减号（-）的 HUGE_VALF、HUGE_VAL 或 HUGE_VALL，并将宏 ERANGE 的值存储到 errno 中。

#### __IML_string_to_float、__IML_string_to_double、__IML_string_to_long_double

说明：这些函数与 stdlib.h 中的 strtof(nptr, endptr)、strtod(nptr, endptr) 和 strtold(nptr, endptr) 类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
float __IML_string_to_float(const char * nptr, char ** endptr);
double __IML_string_to_double(const char * nptr, char ** endptr);
long double __IML_string_to_long_double(const char * nptr, char ** endptr);
```

#### __IML_str_to_f、__IML_str_to_d、__IML_str_to_ld

<!-- ==== PAGE 585 ==== -->

说明：这些函数将有效数（significand）字符串的前 n 位十进制数字乘以 10 的指数次方（exponent），将结果作为浮点数返回。endptr 指向存储有效数末尾部分的对象（前提是 endptr 不是空指针）。

调用接口：

```c
float __IML_str_to_f(const char * significand, size_t n, int exponent, char ** endptr);
double __IML_str_to_d(const char * significand, size_t n, int exponent, char ** endptr);
long double __IML_str_to_ld(const char * significand, size_t n, int exponent, char ** endptr);
```

### Routines to Convert ASCII Strings to Integers（将 ASCII 字符串转换为整数的例程）

Intel 数字字符串转换库支持以下函数，用于将字符串 s 的初始部分转换为整数 x。如果无法进行任何转换，则返回零。如果正确值超出返回类型的范围，则返回 INT_MIN、INT_MAX、UINT_MAX、LLONG_MIN、LLONG_MAX、ULLONG_MAX，并将宏 ERANGE 的值存储到 errno 中。

#### __IML_string_to_int、__IML_string_to_uint、__IML_string_to_int64、__IML_string_to_uint64

说明：这些函数与 stdlib.h 中的 ([unsigned] int)strto[u]l(nptr, endptr, 10) 和 strto[u]ll(nptr, endptr, 10) 函数类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
int __IML_string_to_int(const char * nptr, char ** endptr);
unsigned int __IML_string_to_uint(const char * nptr, char ** endptr);
long long __IML_string_to_int64(const char * nptr, char ** endptr);
unsigned long long __IML_string_to_uint64(const char * nptr, char ** endptr);
```

#### __IML_oct_string_to_int、__IML_oct_string_to_uint、__IML_oct_string_to_int64、__IML_oct_string_to_uint64

说明：这些函数与 stdlib.h 中的 ([unsigned] int)strto[u]l(nptr, endptr, 8) 和 strto[u]ll(nptr, endptr, 8) 函数类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
int __IML_oct_string_to_int(const char * nptr,char ** endptr);
unsigned int __IML_oct_string_to_uint(const char * nptr,char ** endptr);
long long __IML_oct_string_to_int64(const char * nptr,char ** endptr);
unsigned long long __IML_oct_string_to_uint64(const char * nptr,char ** endptr);
```

#### __IML_hex_string_to_int、__IML_hex_string_to_uint、__IML_hex_string_to_int64、__IML_hex_string_to_uint64

说明：这些函数与 stdlib.h 中的 ([unsigned] int)strto[u]l(nptr, endptr, 16) 和 strto[u]ll(nptr, endptr, 16) 函数类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
int __IML_hex_string_to_int(const char * nptr,char ** endptr);
unsigned int __IML_hex_string_to_uint(const char * nptr,char ** endptr);
long long __IML_hex_string_to_int64(const char * nptr,char ** endptr);
unsigned long long __IML_hex_string_to_uint64(const char * nptr,char ** endptr);
```
