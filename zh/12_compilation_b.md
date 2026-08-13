<!-- ==== PAGE 644 ==== -->

| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_THREAD_LIMIT | 无强制限制 | 限制 OpenMP 争用组（contention group）中同时执行的线程数。该值可以是正整数或数字抽象名称。有关数字抽象名称的进一步信息，请参阅 OMP_PLACES 中的注意（NOTE）。<br>如果达到此限制，且另一个原生操作系统线程遇到 OpenMP API 调用或结构，程序可能会以错误消息中止。如果在 OpenMP 并行区域开始时达到此限制，可能会生成一次性警告消息，指示团队（team）中的线程数已减少，但程序将继续执行。<br>此环境变量仅用于使用 [q 或 Q]openmp 选项编译的程序。<br>omp_get_thread_limit() 例程返回该限制的值。<br>相关环境变量：KMP_ALL_THREADS（覆盖 OMP_THREAD_LIMIT）。<br>示例语法：OMP_THREAD_LIMIT=value |
| OMP_TOOL_ENABLED | — | 控制 OpenMP 运行时是否尝试注册使用 OpenMP 工具（OMPT）接口的第一方工具（first-party tool）。<br>可能的值：ENABLED 或 DISABLED。<br>**注意：** 仅支持主机 OpenMP 运行时。 |
| OMP_TOOL_LIBRARIES | 空（Empty） | 设置使用 OMPT 接口的第一方工具位置的列表。该列表使用操作系统特定的路径分隔符列举可动态加载库的名称。<br>**注意：** 仅支持主机 OpenMP 运行时。 |
| OMP_TOOL_VERBOSE_INIT | DISABLED | 控制 OpenMP 运行时是否详细记录使用 OMPT 接口的工具的注册过程。<br>可能的值：<br>• DISABLED：不记录注册过程。<br>• STDOUT：将注册过程记录到 stdout。<br>• STDERR：将注册过程记录到 stderr。<br>• File_Name：将注册过程记录到 File_Name 指定的位置。<br>**注意：** 仅支持主机 OpenMP 运行时。 |
| OMP_WAIT_POLICY | PASSIVE | 决定线程在等待时是自旋（spin，ACTIVE）还是让出（yield，PASSIVE）。<br>OMP_WAIT_POLICY=ACTIVE 是 KMP_LIBRARY=turnaround 的别名，OMP_WAIT_POLICY=PASSIVE 是 KMP_LIBRARY=throughput 的别名。<br>语法：OMP_WAIT_POLICY=value |

<!-- ==== PAGE 645 ==== -->

| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| ONEAPI_DEVICE_SELECTOR | 参见 ONEAPI_DEVICE_SELECTOR | 此设备选择环境变量可用于限制运行使用 SYCL 的应用程序时可用的设备选择。它可用于将设备限制为特定类型（如 GPU 或加速器）或特定后端（如 Level Zero 或 OpenCL™）。此设备选择机制正在取代 SYCL_DEVICE_FILTER。ONEAPI_DEVICE_SELECTOR 语法与 OpenMP 共享，并且还允许选择子设备。 |
| SYCL_CACHE_DIR | 路径（Path） | 持久缓存根目录的路径。默认值为 Linux 上的 $XDG_CACHE_HOME/libsycl_cache 和 Windows 上的 %AppData%\libsycl_cache。<br>如果未设置 XDG_CACHE_HOME，则为 $HOME/.cache/libsycl_cache。<br>当这些环境变量均未设置时，SYCL 持久缓存被禁用。 |
| SYCL_CACHE_DISABLE_PERSISTENT（已弃用） | Any(*) | 无效果。 |
| SYCL_CACHE_EVICTION_DISABLE | Any(*) | 设置该变量时关闭缓存逐出（cache eviction）。 |
| SYCL_CACHE_IN_MEM | 1 | 启用（1）或禁用（0）设备编译代码的内存内缓存。启用缓存时，SYCL 运行时尝试缓存并重用即时（JIT）编译的二进制文件。默认值为 1。 |
| SYCL_CACHE_MAX_DEVICE_IMAGE_SIZE | 1GB | 缓存的设备映像的最大大小（以字节为单位）。过大的内核（kernel）可能会过快占满磁盘。默认值为 1 GB。 |
| SYCL_CACHE_MAX_SIZE | 正整数 | 当缓存映像的总大小超过该值（以兆字节为单位，默认值为 8 192，即 8 GB）时触发缓存逐出。设置为 0 可禁用基于大小的缓存逐出。 |
| SYCL_CACHE_MIN_DEVICE_IMAGE_SIZE | 0 | 适合缓存在磁盘上的设备代码映像的最小大小（以字节为单位），因为磁盘访问操作可能比对其执行 JIT 编译花费更多时间。默认值为 0，即缓存所有映像。 |
| SYCL_CACHE_PERSISTENT | Off | 控制持久设备编译代码缓存。设置为 1 时启用，设置为 0 时关闭。启用缓存时，SYCL 运行时将尝试缓存并重用 JIT 编译的二进制文件。默认关闭。 |
| SYCL_CACHE_THRESHOLD | 正整数 | 缓存逐出阈值（以天为单位，默认值为 7，即 1 周）。设置为 0 可禁用基于时间的缓存逐出。 |

<!-- ==== PAGE 646 ==== -->

| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| SYCL_DEVICE_ALLOWLIST | 参见 SYCL_DEVICE_ALLOWLIST | 过滤掉与指定模式不匹配的设备。<br>• BackendName 接受 host、opencl、level_zero 或 cuda。<br>• DeviceType 接受 host、cpu、gpu 或 acc。<br>• DeviceVendorId 接受十六进制形式的 uint32_t（0xXYZW）。<br>• DriverVersion、PlatformVersion、DeviceName 和 PlatformName 接受正则表达式。<br>特殊字符（如括号）必须转义。DPC++ 运行时仅选择满足上述值和正则表达式（RegEx）的设备。可以使用管道符号（\|）指定多个设备。 |
| SYCL_DEVICE_FILTER（已弃用） | backend:device_type:device_num | 请改用 ONEAPI_DEVICE_SELECTOR 环境变量。 |
| SYCL_DISABLE_PARALLEL_FOR_RANGE_ROUNDING | Any(*) | 禁用 parallel_for 调用范围自动向上取整。 |
| SYCL_EAGER_INIT | 0 | 通过指定非零值启用。告诉 SYCL 运行时在对象构造时尽可能多地完成初始化，而不是在运行时进行惰性初始化（lazy initialization）。这可能意味着在预热阶段做一些冗余工作，但可确保在后续的热路径（hot）和可报告路径（reportable）上实现尽可能快的执行。它还指示 PI 插件执行相同的操作。默认值为 0。 |
| SYCL_ENABLE_DEFAULT_CONTEXTS | 1 或 0 | 启用（1）或禁用（0）在 SYCL 运行时中创建默认平台上下文（context）。每个平台的默认上下文包含该平台中的所有设备。更多信息请参阅 Platform Default Contexts 扩展。在 Linux 上默认启用，在 Windows 上默认禁用。 |
| SYCL_ENABLE_FUSION_CACHING | 1 | 启用（1）或禁用（0）内核融合（kernel fusion）的 JIT 编译缓存。缓存可避免在相同的内核序列被多次融合时重复运行 JIT 编译管线。默认值为 1。 |
| SYCL_ENABLE_PCI | 1 | 设置为 1 时，使用 Level Zero 后端时可获取 GPU PCI 地址。保留此选项是为了兼容性原因，并立即被弃用。默认值为 1。 |
| SYCL_PI_LEVEL_ZERO_DISABLE_USM_ALLOCATOR | Any(*) | 在 Level Zero 插件中禁用 USM 分配器（每次内存请求将直接发送到 Level Zero 运行时）。 |
| SYCL_PI_LEVEL_ZERO_TRACK_INDIRECT_ACCESS_MEMORY | Any(*) | 在 Level Zero 插件中启用对具有间接访问的内核的支持以及相应的内存分配延迟释放。 |

<!-- ==== PAGE 647 ==== -->

| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| SYCL_REDUCTION_PREFERRED_WORKGROUP_SIZE | 参见 SYCL_REDUCTION_PREFERRED_WORKGROUP_SIZE | 控制归约（reduction）的首选工作组大小。 |
| SYCL_RT_WARNING_LEVEL | 0 | 警告级别越高，运行时库可能打印的警告和性能提示越多。默认值为 0，表示不允许运行时库输出任何警告/提示消息。值 1 启用来自设备运行时/代码生成（codegen）的性能警告。大于 1 的值保留供将来使用。 |
| SYCL_UR_USE_LEVEL_ZERO_V2 | 整数 | 启用（1）或禁用（0）使用 Level Zero 适配器的预览版本，该版本具有重新设计的架构，旨在针对不同的队列模式（立即/批处理、有序/无序）优化性能。此版本有望降低运行时开销，目前仅支持立即、有序模式。 |
| SYCL_USM_HOSTPTR_IMPORT | 整数 | 通过指定非零值启用。使用主机指针创建的缓冲区将导致主机数据提升到 USM，从而提高数据传输性能。要使用此功能，还需设置 SYCL_HOST_UNIFIED_MEMORY=1。 |

**注意：** Any(*) 表示该环境变量在设置为任何非空值（non-null value）时生效。

**注意：** 某些环境变量同时适用于 Intel® 微处理器和非 Intel 微处理器，但在 Intel® 微处理器上执行的可能优化可能多于非 Intel 微处理器。

另请参阅
- qopenmp、Qopenmp 编译器选项
- 线程亲和性接口（Thread Affinity Interface）

## 向链接器传递选项（Pass Options to the Linker）

### 指定链接器选项（Specify Linker Options）

本主题介绍可让你控制和定制使用工具与库进行链接，并定义链接器输出的选项。

**注意：** 从 2024.0 版本开始，使用 Clang -mllvm 标志指定的选项不再传递给链接器选项处理。请改用 -Wl 选项向链接器传递选项。例如，要将 -lto-debug-options 选项传递给链接器，请使用：

```
-Wl,-plugin-opt,-lto-debug-options
```

<!-- ==== PAGE 648 ==== -->

**Linux**

本节介绍在编译时指定、在链接时生效以定义 ld 链接器输出的选项。有关链接器的更多信息，请参阅 ld 手册页。

| 选项 | 描述 |
| --- | --- |
| -Ldirectory | 指示链接器在 directory 中搜索库。 |
| -Qoption,tool,list | 将参数列表传递给编译序列中的另一个程序，例如汇编器或链接器。 |
| -shared | 指示编译器构建动态共享对象（Dynamic Shared Object，DSO）而不是可执行文件。 |
| -shared-libgcc | -shared-libgcc 与 -static-libgcc 的效果相反。使用该选项时，GNU 标准库以动态方式链接，允许用户在使用 -static 选项时覆盖静态链接行为。<br>**注意：** 默认情况下，所有 C++ 标准库和支持库都以动态方式链接。 |
| -shared-intel | 指定所有 Intel 提供的库都应动态链接。 |
| -static | 使可执行文件将所有库以静态方式链接，而不是动态链接。<br>不使用 -static 时：<br>• 链接 /lib/ld-linux.so.2<br>• 所有其他库以动态方式链接<br>使用 -static 时：<br>• 不链接 /lib/ld-linux.so.2<br>• 所有其他库以静态方式链接 |
| -static-libgcc | 此选项使 GNU 标准库以静态方式链接。 |
| -static-intel | 此选项使 Intel 提供的库以静态方式链接。它是 -shared-intel 的反义选项。 |
| -Wl,optlist | 此选项将逗号分隔的选项列表（optlist）传递给链接器。 |
| -Xlinker val | 此选项将值（val）直接传递给链接器，例如链接器选项、对象或库。 |

**Windows**

本节介绍在编译时指定、在链接时生效的选项。

<!-- ==== PAGE 649 ==== -->

**注意：** 链接器选项对 SYCL 内核（kernel）无效，但对主机代码有效（包括用于链接器选项的 pragma）。

你可以在编译时使用 link 选项将选项专门传递给链接器。例如：

```
icx a.cpp libfoo.lib /link -delayload:comct132.dll
```

编译器能识别 libfoo.lib 是应与 a.cpp 一起链接的库，因此它不需要跟在命令行的 link 选项之后。

但是，编译器不能识别 -delayload:comct132.dll，因此使用 link 选项将该选项导向链接阶段：

```
#pragma comment(linker, "/defaultlib:mylib.lib")
```

在 C++ 中，你可以使用 Qoption 选项将选项传递给各种工具，包括链接器。你也可以使用 #pragma comment 向链接器传递选项。例如：

```
#pragma comment(lib, "mylib.lib")
```

请注意，上面两个 #pragma 示例都指示编译器在链接时链接 mylib.lib。

## 指定替代工具（Specify Alternate Tools）

本节内容不适用于 SYCL。

使用 Qoption 选项将由 optlist 指定的选项传递给某个工具，其中 optlist 是以逗号分隔的选项列表。此命令的语法为：

**Linux**

```
-Qoption,tool,optlist
```

**Windows**

```
/Qoption,tool,optlist
```

其中

- tool 指定哪个编译工具接收 optlist
- optlist 指示指定程序的一个或多个有效参数字符串。如果参数是命令行选项，则必须包含连字符。如果参数包含空格或制表符，则整个参数必须用引号字符（""）括起来。多个参数用逗号分隔。

## 使用配置文件（Use Configuration Files）

你可以通过使用配置文件自动输入命令行条目，减少输入命令行选项所花费的时间。每次运行 Intel® oneAPI DPC++/C++ 编译器时，都会自动处理配置文件。你可以将任何有效的命令行选项插入配置文件中。编译器按出现顺序处理配置文件中的选项，然后是调用编译器时指定的命令行选项。

**注意：** 每次运行编译器时都会执行配置文件中的选项。如果不同项目对选项有不同的要求，请使用响应文件（Using Response Files）。

<!-- ==== PAGE 650 ==== -->

### 配置文件示例（Sample Configuration Files）

默认配置文件 icx.cfg 和 icpx.cfg（Linux）或 icx.cfg（Windows）位于与编译器可执行文件相同的目录中。如果你想使用不同于默认的配置文件，可以使用 ICCCFG/ICPCCFG 环境变量（Linux）或 ICLCFG 环境变量（Windows）来指定另一个配置文件的位置。

**注意：** 每次你指示编译器使用不同的配置文件时，默认配置文件将被忽略。

以下示例说明了基本的配置文件。

**Linux**

```
## Sample icpx.cfg file
  -I/my_headers 
```

**Windows**

```
## Sample icx.cfg file
  /Ic:\my_headers 
```

在这些示例中，编译器读取配置文件，并在每次运行编译器时调用 I 选项，以及命令行上指定的任何选项。

另请参阅
- 受支持的环境变量（Supported Environment Variables）

## 使用响应文件（Use Response Files）

你可以使用响应文件来：

- 指定在特定编译或项目中使用的选项。
- 将此信息保存在单独的文件中。

你可以将响应文件作为命令行选项调用。与每次运行编译器时自动处理的配置文件不同，响应文件必须作为命令行选项调用。如果你创建了响应文件但未在命令行中指定它，则它不会被调用。

### 响应文件示例（Sample Response Files）

**Linux**

```
vi response1.txt 
  -fp-model=precise  
vi response2.txt 
  -O0
```

**Windows**

```
notepad response1.txt
  /fp:precise 
notepad response2.txt 
  /O0 
```

你可以使用响应文件来减少输入命令行选项所花费的时间，并通过自动输入命令行条目来确保一致性。使用单独的响应文件来维护特定项目的选项。

<!-- ==== PAGE 651 ==== -->

选项或文件名可以放在响应文件的一行中。同一命令行中可以引用多个响应文件。以下示例显示如何在命令行中指定响应文件：

**Linux**

```
  icpx @response1.txt prog1.cpp @response2.txt prog2.cpp
```

**Windows**

```
  icx @response1.txt prog1.cpp @response2.txt prog2.cpp
```

**注意：** 响应文件的名称前面必须加上 at 符号（@）。

另请参阅
- 使用配置文件（Using Configuration Files）

## Linux* 的全局符号与可见性属性（Global Symbols and Visibility Attributes for Linux*）

全局符号（global symbol）是在声明它的编译单元（单个源文件及其包含文件）外部可见的符号。在 C/C++ 中，这意味着任何在文件级别声明而没有 static 关键字的符号。例如：

```cpp
int x = 5;        // global data definition 
extern int y;     // global data reference 
int five()        // global function definition 
  { return 5; } 
extern int four(); // global function reference
```

一个完整的程序由一个主程序文件以及可能的一个或多个可共享对象（.so）文件组成，这些文件包含主程序引用的数据或函数的定义。类似地，可共享对象可能引用在其他可共享对象中定义的数据或函数。可共享对象之所以如此命名，是因为如果多个同时执行的进程将该可共享对象映射到其虚拟内存中，则对象的只读部分在物理内存中只有一个副本。主程序文件及其引用的任何可共享对象统称为程序的组件。

编译单元中的每个全局符号定义或引用都具有一个可见性属性（visibility attribute），用于控制如何（或是否）从定义它的组件外部引用它。可见性属性接受以下五个关键字值之一：

- external：编译器必须将该符号视为在另一个组件中定义。对于定义来说，这意味着编译器必须假定该符号将被另一个组件中的同名定义覆盖（抢占，preempted）。请参阅符号抢占（Symbol Preemption）。如果函数符号具有 external 可见性，编译器知道必须间接调用它，并且可以内联间接调用存根（stub）。
- default：其他组件可以引用该符号。此外，该符号定义可以被另一个组件中的同名定义覆盖（抢占）。
- protected：其他组件可以引用该符号，但不能被另一个组件中的同名定义抢占。
- hidden：其他组件不能直接引用该符号。但是，它的地址可能会被间接传递给其他组件（例如，作为对另一个组件中函数的调用的参数，或者通过将其地址存储在另一个组件中的函数引用的数据项中）。
- internal：该符号不能在其定义组件外部被引用，无论是直接还是间接。

静态局部符号（在 C/C++ 中，在文件作用域或其他地方用 static 关键字声明）通常具有 hidden 可见性——它们不能被其他组件直接引用（同样，也不能被同一组件中的其他编译单元直接引用），但可能被间接引用。

<!-- ==== PAGE 652 ==== -->

**注意：** 可见性同时适用于引用和定义。符号引用的可见性属性是对应定义将具有该可见性的断言。

### 显式指定符号可见性（Specify Symbol Visibility Explicitly）

你可以使用数据或函数声明上的可见性属性显式设置单个符号的可见性。例如：

```cpp
int i __attribute__ ((visibility("default"))); 
void __attribute__ ((visibility("hidden"))) x () {...} 
extern void y() __attribute__ ((visibility("protected")));
```

可见性声明属性的值会覆盖 -fpic 或 -fno-common 选项设置的默认值。

## 在可执行文件中保存编译器信息（Save Compiler Information in Your Executable）

**Linux**

要查看存储在目标文件中的信息，请使用 objdump 命令。例如：

```
objdump -sj comment a.out
strings -a a.out | grep comment:
```

**Windows**

要查看以字符串格式存储在目标文件中的链接器指令，请使用 link 命令。例如：

```
link /dump /directives filename.obj
```

在输出中，?-comment 链接器指令显示编译器版本信息。要搜索可执行文件中的编译器信息，请使用 findstr 命令。例如，要搜索包含子字符串 "Compiler" 的任何字符串：

```
findstr "Compiler" filename.exe
```

## 链接调试信息（Link Debug Information）

**Linux**

在编译时使用 g 选项告诉编译器在目标文件中生成符号化调试信息。

使用 gsplit-dwarf 选项创建一个包含 DWARF 调试信息的单独目标文件。由于链接器不使用 DWARF 目标文件，因此这减少了链接器必须处理的调试信息量，并产生更小的可执行文件。详细信息请参阅 gsplit-dwarf。

**Windows**

在编译时使用 Z7 选项或在链接时使用 debug 选项告诉编译器在目标文件中生成符号化调试信息。或者，在链接时使用 Zi 选项生成在 .pdb 文件中包含调试信息的可执行文件。

<!-- ==== PAGE 653 ==== -->

## 提前编译（Ahead of Time Compilation）

提前编译（Ahead of Time，AOT）是开发周期或分发阶段的有用功能。当你在应用程序执行时预先知道目标设备是什么时，AOT 功能提供以下好处：

- 运行应用程序时无需额外的编译时间。
- 不会遇到由于针对目标进行编译而导致的即时（JIT）编译错误。任何错误都应在 AOT 期间发现并解决。
- 在交付给最终用户之前，可以在目标设备上按原样测试最终代码。

为特定目标设备使用 AOT 编译构建的程序将无法在不同的设备上运行。你必须在运行时检测正确的目标设备，并在目标设备不存在时报告错误。建议使用带异步异常处理程序的异常处理。

SYCL 支持以下目标的 AOT 编译：Intel® CPU 和 Intel® 处理器显卡（Intel® Processor Graphics）。

OpenMP 支持以下目标的 AOT 编译：Intel® 处理器显卡。

有关更多信息，请观看两个视频以快速了解如何应用 JIT 和 AOT 编译选项：

- Debug Just-in-Time and Ahead-of-Time GPU Code with Intel® Distribution for GDB*
- Compilation Options and Debugging: Just-in-Time and Ahead-of-Time GPU Code with Intel® Distribution for GDB*

### 先决条件（Prerequisites）

要将 GPU 作为 AOT 功能的目标，你必须安装 OpenCL™ 离线编译器（OpenCL™ Offline Compiler，OCLOC）工具。OCLOC 可以生成使用 OpenCL™（仅限 SYCL）或 Intel® oneAPI Level Zero（Level Zero）后端的二进制文件。

OCLOC 不与编译器一起打包，必须单独安装。要安装 OCLOC，你需要安装 GPU 驱动程序（无论你的系统上是否有 Intel GPU）。安装说明请参阅 Installing GPU drivers。

### 加速器要求（Requirements for Accelerators）

GPU：

- Intel® UDH Graphics for 11th generation Intel processors or newer（第 11 代及更新 Intel 处理器的 Intel® UDH Graphics）
- Intel® Iris® Xe graphics
- Intel® Arc™ graphics
- Intel® Data Center GPU Flex Series
- Intel® Data Center GPU Max Series

### OpenMP 支持的 AOT 编译选项（AOT Compilation Supported Options for OpenMP）

使用以下选项为 OpenMP 的 AOT 编译指定特定设备为目标：

- -fopenmp-target 指定设备目标
- -Xopenmp-target-backend 向后端工具传递选项

选项 -Xopenmp-target-backend 是一个通用设备目标选项。如果需要多个目标（例如：-fopenmp-targets=spir64,spir64_gen），则使用 -Xopenmp-target-backend 指定的选项适用于所有目标。

对于多个目标，你可以通过使用例如 Xopenmp-target-backend=spir64_gen <option> 来增加特异性。

使用提前编译（AOT）时，通过 -Xopenmp-target-backend 传递的选项不是编译器选项，而是要传递给 OCLOC 的选项。

<!-- ==== PAGE 654 ==== -->

要在使用 AOT 时查看可以通过 -Xopenmp-target-backend 传递的选项列表，请在命令行中指定 -fsycl-help=gen。

### SYCL 支持的 AOT 编译选项（AOT Compilation Supported Options for SYCL）

使用以下选项为 SYCL 的 AOT 编译指定特定设备为目标：

- -fsycl-target 指定设备目标
- -Xsycl-target-backend 向后端工具传递选项

选项 -Xsycl-target-backend 是一个通用设备目标选项。如果需要多个目标（例如：-fopenmp-targets=spir64_gen,spir64_x86_64），则使用 -Xsycl-target-backend 指定的选项适用于所有目标。

对于多个目标，你可以通过使用例如 Xsycl-target-backend=spir64_gen <option> 来增加特异性。

使用提前编译（AOT）时，通过 -Xsycl-target-backend 传递的选项不是编译器选项。

要在使用 AOT 时查看可以通过 -Xsycl-target-backend 传递的选项列表，请在命令行中指定 -fsycl-help=gen 或 -fsycl-help=x86_64。

### 为目标设备使用 AOT（Intel® CPU）

**注意：** SYCL 编译仅适用于 C/C++ 编译器。但是，你可以使用 Fortran 编译器链接 SYCL 生成的对象。在 ifx 中使用 -fsycl 允许这样做，尽管它仅限于 spir64、spir64_gen 和 spir64_x86_64）。

使用以下选项参数将 Intel® CPU 指定为 AOT 编译的目标设备：

- -fsycl-targets=spir64_x86_64
- -Xsycl-target-backend "-march=<arch>"，其中 <arch> 是以下之一：

| 开关（Switch） | 显示名称（Display Name） |
| --- | --- |
| avx | Intel® 高级矢量扩展（Intel® Advanced Vector Extensions，Intel® AVX） |
| avx2 | Intel® 高级矢量扩展 2（Intel® Advanced Vector Extensions 2，Intel® AVX2） |
| avx512 | Intel® 高级矢量扩展 512（Intel® Advanced Vector Extensions 512，Intel® AVX-512） |
| sse4.2 | Intel® 流式 SIMD 扩展 4.2（Intel® Streaming SIMD Extensions 4.2，Intel® SSE4.2） |

以下示例告诉编译器生成使用 Intel® AVX2 指令的代码：

**Linux\***

```
icpx -fsycl -fsycl-targets=spir64_x86_64 -Xsycl-target-backend  "-march=avx2" main.cpp
```

**Windows\***

```
icx -fsycl /EHsc -fsycl-targets=spir64_x86_64 -Xsycl-target-backend  "-march=avx2" main.cpp
```

### 构建包含多个源文件的 CPU 目标应用程序（Build an Application with Multiple Source Files for CPU Targeting）

<!-- ==== PAGE 655 ==== -->

**注意：** 本节仅适用于 SYCL。

编译你的普通文件（不含 SYCL 内核）以创建主机对象。然后编译包含内核代码的文件，并将其与应用程序的其余部分链接。

**Linux**

以下显示了一个 Linux 编译代码示例：

```
icpx -c main.cpp      // This creates the host object that is used below
icpx -c -fsycl-targets=spir64_x86_64 -Xsycl-target-backend "-march=mavx2" mandel.cpp
icpx -fsycl-targets=spir64_x86_64 -Xsycl-target-backend "-march=mavx2" mandel.o main.o
```

**Windows**

以下显示了一个 Windows 编译代码示例：

```
icx /EHsc -c main.cpp
icx /EHsc -c -fsycl-targets=spir64_x86_64 -Xsycl-target-backend "-march=mavx2" mandel.cpp
icx -fsycl-targets=spir64_x86_64 -Xsycl-target-backend "-march=mavx2" mandel.obj main.obj
```

### 为集成显卡使用 AOT（Intel® GPU）

使用以下选项参数将 Intel® GPU 指定为 AOT 编译的目标设备：

**OpenMP**

选项 -Xopenmp-target-backend 是一个通用选项，使用 -Xopenmp-target-backend 提供的任何参数将应用于所有离线编译调用。这些是相关的选项和参数：

- -Xopenmp-target-backend "-device <arch>"，其中 <arch> 是目标设备
- -fopenmp-targets=spir64_gen
- -fopenmp-device-code-split=<value> 执行 OpenMP 设备代码拆分。<value> 为：
  - per_kernel，为每个 OpenMP 内核创建一个设备代码模块

**SYCL**

选项 -Xsycl-target-backend 是一个通用选项，使用 -Xsycl-target-backend 提供的任何参数将应用于所有离线编译调用。这些是相关的选项和参数：

- -Xsycl-target-backend "-device <arch>"，其中 <arch> 是目标设备
- -fsycl-targets=spir64_gen
- -fsycl-device-code-split=<value> 选项执行 SYCL 设备代码拆分。<value> 可以是：
  - per_kernel，为每个 SYCL 内核创建一个设备代码模块
  - per_source，为每个源（翻译单元）创建一个设备代码模块
  - off，禁用设备代码拆分
  - auto，告诉编译器使用启发式方法选择最佳的设备代码拆分方式

这是默认值，与指定不带 <value> 的 -fsycl-device-code-split 相同。

要查看所安装的 OCLOC 版本支持的完整目标设备类型列表，请运行：

```
ocloc compile --help
```

要查找支持的设备，请在网上帮助中查找 -device <device_type>。

如果编译命令中列出了多个目标设备，编译器将为每个目标编译并创建一个 fat-binary，其中包含以这种方式生成的所有设备二进制文件。

<!-- ==== PAGE 656 ==== -->

受支持的 -device 模式示例：

**Linux 的 OpenMP**

- 要为单个目标编译，以 skl 为例，请使用：
  ```
  icpx -fiopenmp -fopenmp-targets=spir64_gen -Xopenmp-target-backend "-device skl" vector-add.cpp
  ```
- 要为两个目标编译，以 skl 和 icllp 为例，请使用：
  ```
  icpx -fiopenmp -fopenmp-targets=spir64_gen -Xopenmp-target-backend "-device skl,icllp" vector-add.cpp
  ```
- 要为 OCLOC 已知的所有目标编译，请使用：
  ```
  icpx -fiopenmp -fopenmp-targets=spir64_gen -Xopenmp-target-backend "-device *" vector-add.cpp
  ```
  或
  ```
  icpx -fiopenmp -fopenmp-targets=spir64_gen -Xopenmp-target-backend=spir64_gen "-device *" vector-add.cpp
  ```

**Linux 的 SYCL**

- 要为单个目标编译，以 skl 为例，请使用：
  ```
  icpx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend "-device skl" vector-add.cpp
  ```
- 要为两个目标编译，以 skl 和 icllp 为例，请使用：
  ```
  icpx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend "-device skl,icllp" vector-add.cpp
  ```
- 要为 OCLOC 已知的所有目标编译，请使用：
  ```
  icpx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend "-device *" vector-add.cpp
  ```
- 要传递多个选项以使用 OCLOC，请使用：
  - -Xs 选项：
    ```
    icpx -fsycl -fsycl-targets=spir64_gen -Xs "-device tgllp --format zebin -options <-user-option1> -options <-user-option2>" vector-add.cpp
    ```
  - -Xsycl-target-backend 选项：
    ```
    icpx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device tgllp --format zebin -options <-user-option1> -options <-user-option2>" vector-add.cpp 
    ```

**Windows 的 SYCL**

- 要为单个目标编译，以 skl 为例，请使用：
  ```
  icx -fsycl /EHsc -fsycl-targets=spir64_gen -Xsycl-target-backend "-device skl" vector-add.cpp
  ```
- 要为两个目标编译，以 skl 和 icllp 为例，请使用：
  ```
  icx -fsycl /EHsc -fsycl-targets=spir64_gen -Xsycl-target-backend "-device skl,icllp" vector-add.cpp
  ```
- 要为 OCLOC 已知的所有目标编译，请使用：
  ```
  icx -fsycl /EHsc -fsycl-targets=spir64_gen -Xsycl-target-backend "-device *" vector-add.cpp
  ```
  或
  ```
  icx -fsycl /EHsc -fsycl-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device *" vector-add.cpp
  ```

### 构建包含多个源文件的 GPU 目标应用程序（Build an Application with Multiple Source Files for GPU Targeting）

编译你的普通文件（不含 SYCL 内核）以创建主机对象。然后编译包含内核代码的文件，并将其与应用程序的其余部分链接。

<!-- ==== PAGE 657 ==== -->

**Linux**

```
icpx -c main.cpp
icpx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device *" mandel.o 
main.o
```

**Windows**

```
icx /c main.cpp
icx -fsycl /EHsc -fsycl-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device *" 
mandel.cpp main.obj
```

### 在 Microsoft Visual Studio 中使用 AOT（Use AOT in Microsoft Visual Studio）

**注意：** 本节仅适用于 SYCL。

你可以使用 Microsoft Visual Studio 进行编译和链接。设置以下标志以对 CPU 或 GPU 使用 AOT 编译：

CPU：

- 要编译，请在对话框中选择：Configuration Properties > DPC++ > General > Specify SYCL offloading targets for AOT compilation。
- 要链接，请在对话框中选择：Configuration Properties > Linker > General > Specify CPU Target Device for AOT compilation。

GPU：

- 要编译，请在对话框中选择：Configuration Properties > DPC++ > General > Specify SYCL offloading targets for AOT compilation。
- 要链接，请在对话框中选择：Configuration Properties > Linker > General > Specify GPU Target Device for AOT compilation。

### 可用 GPU 平台（Available GPU Platforms）

| GPU 型号（GPU Model Name） | 垂直细分（Vertical Segment） | 产品代码名称（Product Code Name） | AOT 编译设备名称（AOT Compilation Device Name） | 兼容目标（Compatible Targets） |
| --- | --- | --- | --- | --- |
| Intel® Arc™ 140T GPU（集成于 Intel® Core™ Ultra 9 Processor 285H、Intel® Core™ Ultra 7 Processor 265H、Intel® Core™ Ultra 5 Processor 235H） | 移动端（Mobile） | Arrow Lake-H | arl-h | — |

<!-- ==== PAGE 658 ==== -->

| GPU 型号（GPU Model Name） | 垂直细分（Vertical Segment） | 产品代码名称（Product Code Name） | AOT 编译设备名称（AOT Compilation Device Name） | 兼容目标（Compatible Targets） |
| --- | --- | --- | --- | --- |
| Intel® Graphics（集成于 Intel® Core™ Ultra 9 Processor 285T、Intel® Core™ Ultra 9 Processor 285K、Intel® Core™ Ultra 9 Processor 285HX、Intel® Core™ Ultra 9 Processor 285、Intel® Core™ Ultra 7 Processor 265T、Intel® Core™ Ultra 7 Processor 265K、Intel® Core™ Ultra 7 Processor 265HX、Intel® Core™ Ultra 7 Processor 265、Intel® Core™ Ultra 5 Processor 245T、Intel® Core™ Ultra 5 Processor 245K、Intel® Core™ Ultra 5 Processor 245HX、Intel® Core™ Ultra 5 Processor 245、Intel® Core™ Ultra 5 Processor 235T、Intel® Core™ Ultra 5 Processor 235） | 台式机/移动端（Desktop/Mobile） | Arrow Lake-S | mtl-u（或 arl-u、arl-s） | mtl |
| Intel® Graphics（集成于 Intel® Core™ Ultra 7 Processor 265U、Intel® Core™ Ultra 5 Processor 235U） | 移动端（Mobile） | Arrow Lake-U | mtl-u（或 arl-u、arl-s） | mtl |
| Intel® Arc™ B580 Graphics、Intel® Arc™ B570 Graphics | 台式机（Desktop） | Battlemage | bmg-g21 | bmg |
| Intel® Arc™ graphics 140V（集成于 Intel® Core™ Ultra 9 Processor 288V、Intel® Core™ Ultra 7 Processor 268V、Intel® Core™ Ultra 7 Processor 266V、Intel® Core™ Ultra 7 Processor 258V、Intel® Core™ Ultra 7 Processor 256V） | 移动端（Mobile） | Lunar Lake | lnl-m | bmg |

<!-- ==== PAGE 659 ==== -->

| GPU 型号（GPU Model Name） | 垂直细分（Vertical Segment） | 产品代码名称（Product Code Name） | AOT 编译设备名称（AOT Compilation Device Name） | 兼容目标（Compatible Targets） |
| --- | --- | --- | --- | --- |
| Intel® Arc™ graphics 130V（集成于 Intel® Core™ Ultra 5 Processor 238V、Intel® Core™ Ultra 5 Processor 236V、Intel® Core™ Ultra 5 Processor 228V、Intel® Core™ Ultra 5 Processor 226V） | 移动端（Mobile） | Lunar Lake | lnl-m | bmg |
| Intel® Arc™ graphics（集成于 Intel® Core™ Ultra 9 Processor 185H、Intel® Core™ Ultra 7 Processor 165H、Intel® Core™ Ultra 7 Processor 155H、Intel® Core™ Ultra 5 Processor 135H、Intel® Core™ Ultra 5 Processor 125H） | 移动端（Mobile） | Meteor Lake-H | mtl-h | mtl |
| Intel® Arc™ graphics（集成于 Intel® Core™ Ultra 7 Processor 165HL、Intel® Core™ Ultra 7 Processor 155HL、Intel® Core™ Ultra 5 Processor 135HL、Intel® Core™ Ultra 5 Processor 125HL） | 嵌入式（Embedded） | Meteor Lake-H | mtl-h | mtl |
| Intel® Graphics（集成于 Intel® Core™ Ultra 7 Processor 165U、Intel® Core™ Ultra 7 Processor 164U、Intel® Core™ Ultra 7 Processor 155U、Intel® Core™ Ultra 5 Processor 135U、Intel® Core™ Ultra 5 Processor 134U、Intel® Core™ Ultra 5 Processor 125U） | 移动端（Mobile） | Meteor Lake-U | mtl-u（或 arl-u、arl-s） | mtl |

<!-- ==== PAGE 660 ==== -->

| GPU 型号（GPU Model Name） | 垂直细分（Vertical Segment） | 产品代码名称（Product Code Name） | AOT 编译设备名称（AOT Compilation Device Name） | 兼容目标（Compatible Targets） |
| --- | --- | --- | --- | --- |
| Intel® Graphics（集成于 Intel® Core™ Ultra 7 Processor 165UL、Intel® Core™ Ultra 7 Processor 155UL、Intel® Core™ Ultra 5 Processor 135UL、Intel® Core™ Ultra 5 Processor 125UL、Intel® Core™ Ultra 3 Processor 105UL） | 嵌入式（Embedded） | Meteor Lake-U | mtl-u（或 arl-u、arl-s） | mtl |
| Intel® MAX® 1550、Intel® MAX® 1100 | 数据中心（Data Center） | Ponte Vecchio | pvc | — |
| Intel® Flex 170 | 数据中心（Data Center） | Arctic Sound | ats-m150 | dg2 |
| Intel® Flex 140 | 数据中心（Data Center） | Arctic Sound | ats-m75 | dg2 |
| Intel® Arc™ A770、Intel® Arc™ A750、Intel® Arc™ A580 | 台式机（Desktop） | Alchemist | acm-g10（或 dg2-g10、ats-m150） | dg2 |
| Intel® Arc™ A770M、Intel® Arc™ A730M、Intel® Arc™ A550M | 移动端（Mobile） | Alchemist | acm-g10（或 dg2-g10、ats-m150） | dg2 |
| Intel® Arc™ A380、Intel® Arc™ A310、Intel® Arc™ Pro A40/A50 | 台式机（Desktop） | Alchemist | acm-g11（或 dg2-g11、ats-m75） | dg2 |

<!-- ==== PAGE 661 ==== -->

| GPU 型号（GPU Model Name） | 垂直细分（Vertical Segment） | 产品代码名称（Product Code Name） | AOT 编译设备名称（AOT Compilation Device Name） | 兼容目标（Compatible Targets） |
| --- | --- | --- | --- | --- |
| Intel® Arc™ A370M、Intel® Arc™ A350M、Intel® Arc™ Pro A30M | 移动端（Mobile） | Alchemist | acm-g11（或 dg2-g11、ats-m75） | dg2 |
| Intel® Arc™ A380E、Intel® Arc™ A370E、Intel® Arc™ A350E、Intel® Arc™ A310E | 嵌入式（Embedded） | Alchemist | acm-g11（或 dg2-g11、ats-m75） | dg2 |
| Intel® UHD Graphics | 移动端（Mobile） | Alder Lake-N | adl-n | — |
| Intel® UHD Graphics、Intel® Iris® Xe graphics | 移动端（Mobile） | Alder Lake-P | adl-p | — |
| Intel® UHD Graphics 770/730/710 | 移动端（Mobile） | Alder Lake-S | adl-s | — |
| Intel® UHD Graphics 617/615 | 移动端（Mobile） | Amber Lake | aml | — |
| Intel® HD Graphics、Intel® HD Graphics 505/500 | 移动端（Mobile） | Apollo Lake、Broxton | apl（或 bxt） | — |
| Intel® Iris® Plus graphics 655/645、Intel® UHD Graphics 630/610/P630 | 移动端（Mobile） | Coffee Lake | cfl | — |
| Intel® UHD Graphics | 移动端（Mobile） | Comet Lake | cml | — |
| Intel® Iris® Xe MAX graphics、Intel® Iris® Xe graphics、Intel® Iris® Xe MAX 100、Intel® Server GPU SG-18M | 移动端/服务器端（Mobile/Server） | DG1 | dg1 | — |
| Intel® UHD Graphics | 移动端（Mobile） | Elkhart Lake、Jasper Lake | ehl jsl | — |
| Intel® UHD Graphics 605/600 | 移动端（Mobile） | Gemini Lake | glk | — |

<!-- ==== PAGE 662 ==== -->

| GPU 型号（GPU Model Name） | 垂直细分（Vertical Segment） | 产品代码名称（Product Code Name） | AOT 编译设备名称（AOT Compilation Device Name） | 兼容目标（Compatible Targets） |
| --- | --- | --- | --- | --- |
| Intel® HD Graphics、Intel® UHD Graphics、Intel® Iris® Plus Graphics | 移动端（Mobile） | Ice Lake | icllp | — |
| Intel® HD Graphics 635、Intel® Iris® Plus Graphics 650/640、Intel® HD Graphics 630/620/P630/615/610、Intel® UHD Graphics 617/615 | 移动端（Mobile） | Kaby Lake | kbl | — |
| Intel® UHD Graphics 750/730/P750 | 移动端（Mobile） | Rocket Lake | rkl | — |
| Intel® Iris® Xe Graphics、Intel® UHD Graphics | 移动端（Mobile） | Raptor Lake-P | rpl-p | — |
| Intel® UHD Graphics 770/730/710 | 移动端（Mobile） | Raptor Lake-S | rpl-s | — |
| Intel® HD Graphics 535/530/520/515/510/P530、Intel® Iris® Pro Graphics 580/P580、Intel® Iris® Graphics 555/550/540/P555 | 移动端（Mobile） | Intel® microarchitecture code name Skylake | skl | — |
| Intel® UHD Graphics、Intel® Iris® Xe Graphics | 移动端（Mobile） | Tiger Lake | tgllp | — |
| Intel® UHD Graphics、Intel® UHD Graphics 620 | 移动端（Mobile） | Whiskey Lake | whl | — |

1 Intel、Intel 标识和 Arc 是 Intel Corporation 或其子公司的商标。

<!-- ==== PAGE 663 ==== -->

### 与非 Intel GPU 一起使用 AOT（Use AOT with Non-Intel GPUs）

**SYCL**

除了以 Intel GPU 为目标外，SYCL 应用程序还可以编译一次并在各种硬件上运行，包括 AMD* 和 NVIDIA* GPU。你可以创建包含设备代码的单个二进制文件，该代码能够在 AMD GPU、NVIDIA GPU 或任何支持 SPIR-V* 的设备（包括 Intel GPU）上运行。

要查看环境设置：

- 参阅 Set Up Your Environment for compiling with AMD GPUs（使用 AMD GPU 编译的环境设置）。
- 参阅 Set Up Your Environment for compiling with NVIDIA GPUs（使用 NVIDIA GPU 编译的环境设置）。

**Linux 上用于 NVIDIA GPU 的 SYCL**

要为 NVIDIA GPU 编译和运行 SYCL，以 NVIDIA sm_80 GPU 架构为例：

```
icpx -fsycl -fsycl-targets=nvptx64-nvidia-cuda -Xsycl-target-backend=nvptx64-nvidia-cuda --offload-arch=sm_80 -o sycl-app sycl-app.cpp
```

- -Xsycl-target-backend=nvptx64-nvidia-cuda 告诉标志解析器，以下标志应仅传递给 nvptx64-nvidia-cuda 目标的编译器后端。
- --offload-arch=sm_80 为 AOT 编译指定 NVIDIA GPU 架构（计算能力）sm_80。

**注意：** 此处使用的 --offload-arch=<arch> 语法与 -device <intel-arch> 语法不同，后者是用于 Intel 目标的编译器工具链所必需的。

**Linux 上用于 AMD GPU 的 SYCL**

要为 AMD GPU 编译和运行 SYCL，以 AMD GPU gfx90a 架构为例：

```
icpx -fsycl -fsycl-targets=amdgcn-amd-amdhsa -Xsycl-target-backend=amdgcn-amd-amdhsa --offload-arch=gfx90a -o sycl-app sycl-app.cpp
```

- -Xsycl-target-backend=amdgcn-amd-amdhsa 告诉标志解析器，以下标志应仅传递给 amdgcn-amd-amdhsa 目标的编译器后端。
- --offload-arch=gfx90a 为 AOT 编译指定 AMD GPU 架构 gfx90a。

### 使用别名目标（Using Alias Targets）

编译器驱动程序为每个目标和架构对提供别名目标，使命令行更短、更易读。使用别名时可以省略 -Xsycl-target-backend 标志。以下示例显示如何输出包含设备代码的单个二进制文件，该代码无需任何 JIT 编译即可直接在 AMD GPU、NVIDIA GPU 和 Ponte Vecchio Intel GPU 上运行，或在任何支持 SPIR-V 且进行 JIT 编译的设备（例如 Intel 集成 GPU）上运行。

```
icpx -fsycl -fsycl-targets=intel_gpu_pvc,amd_gpu_gfx90a,nvidia_gpu_sm_80 \ 
      -o sycl-app sycl-app.cpp 
```

上面的命令等效于：

```
icpx -fsycl -fsycl-targets=spir64_gen,amdgcn-amd-amdhsa,nvptx64-nvidia-cuda \ 
-Xsycl-target-backend=spir64_gen '-device pvc' \  
-Xsycl-target-backend=amdgcn-amd-amdhsa --offload-arch=gfx90a \ 
-Xsycl-target-backend=nvptx64-nvidia-cuda --offload-arch=sm_80 \ 
-o sycl-app sycl-app.cpp 
```

另请参阅
- fopenmp-targets 编译器选项
- fsycl-targets 编译器选项
- Xsycl-target 编译器选项

<!-- ==== PAGE 664 ==== -->

- Xopenmp-target 编译器选项
- Xs 编译器选项

## 设备卸载编译注意事项（Device Offload Compilation Considerations）

SYCL 编译会为单个源文件生成主机和目标二进制文件。SYCL 编译流程会生成从设备编译到主机编译的文件依赖关系。这些依赖文件被视为集成文件（integration files），包含在主机端编译中。

在编译原始源文件之前，会在其末尾添加一个名为集成页脚（integration footer）的文件。为实现此过程，会生成一个新的临时源文件，并将其视为编译的主机源文件。该文件是一个新的源依赖项，可能会破坏在编译期间跟踪生成文件的构建环境。这些构建环境需要在 SYCL 空间中进行配置，使额外的中间文件成为编译流程的一部分。

附加文件的位置生成在公共临时文件位置，由 TMP 然后是 TEMP 环境变量指定。

## 使用第三方编译器作为 SYCL 代码的主机编译器（Use a Third-Party Compiler as a Host Compiler for SYCL Code）

要将多种不同的编译器与 Intel® oneAPI DPC++/C++ 编译器一起使用来编译 SYCL* 代码，有三个基本规则：

1. 主机代码可以用任何编译器编译。
2. 包含设备代码的源文件必须使用 Intel® oneAPI DPC++/C++ 编译器编译。
3. 最终程序的链接必须使用 Intel® oneAPI DPC++/C++ 编译器完成。

以下示例显示了将编译器与 Intel® oneAPI DPC++/C++ 编译器混合使用时这些规则的应用：

1. michigan.cpp 可能包含主机和设备代码：
   ```
   icpx -fsycl -c michigan.cpp
   ```
2. erie.cpp 仅包含主机代码：
   ```
   g++ -c erie.cpp
   ```
3. ontario.cpp 仅包含主机代码：
   ```
   ifx -c ontario.f90
   ```
4. huron.cpp 仅包含主机代码：
   ```
   icx -c huron.cpp
   ```
5. superior.cpp 可能包含主机和设备代码：
   ```
   icpx -fsycl -c superior.cpp
   ```
6. 使用 Intel® oneAPI DPC++/C++ 编译器完成最终链接：
   ```
   icpx -fsycl -o greatlakes.out michigan.o superior.o huron.o erio.o ontario.o
   ```

当前不支持将另一个 SYCL* 编译器与 Intel® oneAPI DPC++/C++ 编译器混合使用。

### 外部编译器选项（External Compiler Options）

编译器有两个选项，可让你使用外部编译器执行主机端编译。这些选项是：

- fsycl-host-compiler：告诉编译器对执行的卸载编译使用指定的编译器进行主机编译。
- fsycl-host-compiler-options：将选项传递给由 fsycl-host-compiler 选项指定的编译器。

<!-- ==== PAGE 665 ==== -->

以下示例显示了如何使用主机编译器生成主机对象并执行最终链接。该示例使用 GNU C++ 编译器（g++）编译主机代码，并使用 Intel® oneAPI DPC++/C++ 编译器（icpx -fsycl）编译 SYCL 代码。在示例中：

- a.cpp 包含 SYCL 代码
- b.cpp 包含 SYCL 代码
- main.cpp 包含 C++ 代码

1. 按照 Build and Run a Sample Project Using the Command Line（使用命令行构建和运行示例项目）指南设置构建环境：
   **注意：** 构建环境要求安装并可使用 GCC 版本 5.1 或更高版本。

   组件目录布局：
   ```
   source /opt/intel/oneapi/setvars.sh
   ```
   统一目录布局：
   ```
   source /opt/intel/oneapi/<toolkit_version>/oneapi-vars.sh
   ```
2. 设置 SYCL 头文件位置：
   ```
   export INCLUDEDIR=<Location of SYCL headers>
   ```
3. 使用 -fsycl-host-compiler 告诉编译器使用第三方编译器执行主机编译。设备编译将使用 Intel® oneAPI DPC++/C++ 编译器执行。此步骤将创建包含设备和主机代码的 fat 对象（fat objects）：
   ```
   icpx -fsycl -fsycl-host-compiler=g++ a.cpp -o a.o
   icpx -fsycl -fsycl-host-compiler=g++ b.cpp -o b.o
   ```
4. 使用 G++ 编译其他 C++ 代码（或非 SYCL 代码）：
   ```
   g++ -std=c++17 main.cpp -c -fPIC -I$INCLUDEDIR
   ```
5. 执行最终链接以创建可执行文件：
   ```
   icpx -fsycl main.o a.o b.o -o finalexe.exe
   ```

另请参阅
- fsycl-host-compiler
- fsycl-host-compiler-options

## Ccache*

Ccache* 是一个编译器缓存工具。它通过缓存以前的编译并在检测到正在重复进行相同的编译时加速重新编译。一个常见的使用场景是 CI/CD 系统。访问 Ccache 下载页面获取最新版本。

### 用法（Usage）

Ccache 可以在 Linux* 上与 Intel 编译器一起使用。它也可以用于使用 icpx 编译 SYCL 代码。

### 示例（Examples）

对于直接编译，请在编译命令前加上 Ccache：

```
ccache icx -c test.c
ccache icpx -fsycl -c sycl_test.cpp
```

使用 CMake 时，将 CMAKE_CXX_COMPILER_LAUNCHER 设置为 Ccache：

```
cmake -DCMAKE_CXX_COMPILER=icpx -DCMAKE_CXX_COMPILER_LAUNCHER=ccache ..
```
