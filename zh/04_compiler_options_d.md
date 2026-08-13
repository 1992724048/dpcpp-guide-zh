<!-- ==== PAGE 184 ==== -->

### fsycl-force-target

#### 说明

此选项强制编译器在从命令行上任何给定对象中提取设备代码时，使用指定的目标三元组（target triple）设备。

你的对象中可能同时包含 spir64 和 spir64_gen。指定 -fsycl-force-target 时，编译器将使用该选项中指定的目标。即使 -fsycl-targets 中指定了值，也不会使用该值。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载（offload）时，此选项仅适用于设备专用编译（device-specific compilation）。

#### IDE 等效选项

Visual Studio

Visual Studio：C/C++ > General > Force SYCL offloading bundling target

DPC++ > General > Force SYCL offloading bundling target

Eclipse

Eclipse：Intel(R) C++ Compiler > General > DPC++ > Force SYCL offloading bundling target

Intel(R) oneAPI DPC++ Compiler > General > DPC++ > Force SYCL offloading bundling target

#### 替代选项

无

#### 示例

以下命令行序列演示了使用此选项的一种方式：

```
icx -fsycl -fsycl-targets=spir64_gen -fsycl-force-target=spir64 
```

在这种情况下，将提取 spir64 对象/归档（archive），但 spir64_gen 目标仍将编译。

#### 另请参阅

- `fsycl` 编译器选项
- `fsycl-targets` 编译器选项

<!-- ==== PAGE 185 ==== -->
### fsycl-fp64-conv-emu

*告知编译器，对仅包含 fp64 转换运算且不含 fp64 计算运算的内核使用 fp64 部分模拟。它要求 Intel GPU 支持 fp64 部分模拟。*

#### 语法

Linux：

```
-fsycl-fp64-conv-emu
```

Windows：

```
-fsycl-fp64-conv-emu
```

#### 参数

无

#### 默认

OFF

如果未指定此选项，编译器将不会尝试对任何 fp64 转换运算使用 fp64 部分模拟。

#### 说明

此选项告知编译器，对仅包含 fp64 转换运算且不含 fp64 计算运算的内核使用 fp64 部分模拟。它要求 Intel GPU 支持 fp64 部分模拟。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了在 Linux* 上使用此选项的方法：

```
icpx -g -fsycl -fsycl-fp64-conv-emu test.cpp
```

<!-- ==== PAGE 186 ==== -->
### fsycl-help

*使设备编译器后端（backend）发出帮助信息。*

#### 语法

Linux：

```
-fsycl-help[=arg]
```

Windows：

```
-fsycl-help[=arg]
```

#### 参数

**arg**

可以是 x86_64、gen 或 all 之一。选项 -fsycl-help=all 输出 x86_64 和 gen 的帮助信息。

指定 all 与不带参数指定 fsycl-help 相同。

#### 默认

OFF

设备编译器后端不发出任何帮助信息。

#### 说明

此选项使设备编译器后端发出帮助信息。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 187 ==== -->
### fsycl-host-compiler

*告知编译器，在所执行的整个卸载编译过程中，使用指定编译器进行主机编译（host compilation）。*

#### 语法

Linux：

```
-fsycl-host-compiler=arg
```

Windows：

```
-fsycl-host-compiler=arg
```

#### 参数

**arg**

是作为编译主机的编译器。它可以是编译器的名称，也可以是编译器的特定路径。

#### 默认

OFF

主机编译将由 Intel® DPC++ Compiler 执行。

#### 说明

此选项告知编译器，在所执行的整个卸载编译过程中，使用指定编译器进行主机编译。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

请考虑以下示例：

```
-fsycl-host-compiler=g++              // the compiler looks for g++ in the PATH
-fsycl-host-compiler=/usr/bin/g++     // the compiler looks for g++ in the explicit path
```

#### 另请参阅

- `fsycl` 编译器选项
- `fsycl-host-compiler-options` 编译器选项
- `Zc` 编译器选项

### fsycl-host-compiler-options

*将选项传递给由 fsycl-host-compiler 选项指定的编译器。*

#### 语法

Linux：

```
-fsycl-host-compiler-options="opts"
```

Windows：

```
-fsycl-host-compiler-options="opts"
```

#### 参数

**opts**

是要传递的一组兼容编译器选项字符串。该字符串必须用引号括起来。

如果有多个编译器选项，每个选项名称之间必须有一个空格。

#### 默认

OFF

不向 -fsycl-host-compiler 指定的编译器传递任何选项。

**注意：** 如果指定 -fsycl-host-compiler=cl，则主机编译将由 Microsoft* __cplusplus 预处理器宏执行，该宏取决于 /Qstd（或 MSVC 兼容选项 /std）选项的设置。在这种情况下，默认值为 /Zc:__cplusplus。要覆盖此默认值，请指定 /fsycl-host-compiler-options=/Zc:cplusplus- 选项。有关宏 /Zc:__cplusplus 的更多信息，请参阅 Microsoft 文档。

#### 说明

此选项告知编译器，将选项传递给由 fsycl-host-compiler 选项指定的编译器。这些选项必须与 fsycl-host-compiler 指定的编译器兼容。

**注意：** 指定任何类型的阶段限制选项（phase limiting option，例如 -c、-E 或 -S）都可能干扰主机编译期间预期的输出集。这可能导致未定义行为。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `fsycl-host-compiler` 编译器选项

<!-- ==== PAGE 188 ==== -->

### fsycl-id-queries-fit-in-int

*告知编译器，假定 SYCL ID 查询（query）结果适合 MAX_INT 范围。*

#### 语法

Linux：

```
-fsycl-id-queries-fit-in-int
-fno-sycl-id-queries-fit-in-int
```

Windows：

```
-fsycl-id-queries-fit-in-int
-fno-sycl-id-queries-fit-in-int
```

#### 参数

无

#### 默认

ON

编译器假定 SYCL ID 查询结果适合 MAX_INT 范围。

#### 说明

此选项告知编译器，假定 SYCL ID 查询结果适合 MAX_INT 范围。它假定以下值适合 MAX_INT 范围：

- `id` 类的 `get()` 成员函数和 `operator[]`
- `item` 类的 `get_id()` 成员函数和 `operator[]`
- `nd_item` 类的 `get_global_id()`/`get_global_linear_id()` 成员函数

有关这些值的更多信息，请参阅 Khronos* Group SYCL* 1.2.1 规范。

如果需要使用更多的工作项（work item），请使用此选项的 OFF 设置，即 -fno-sycl-id-queries-fit-in-int。

**警告：** 当工作项数量较多时，应仔细评估是否应使用 OFF 设置。在这种情况下，截断为 int 数据类型通常是错误的。如果值适合 MAX_INT 范围却使用了 OFF 设置，可能导致意外的性能问题。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 189 ==== -->
### fsycl-instrument-device-code

*启用或禁用用于 VTune™ 的插桩与跟踪技术（Instrumentation and Tracing Technology，ITT）设备库的链接。*

#### 语法

Linux：

```
-fsycl-instrument-device-code
-fno-sycl-instrument-device-code
<!-- ==== PAGE 190 ==== -->
```

Windows：

```
-fsycl-instrument-device-code
-fno-sycl-instrument-device-code
```

#### 参数

无

#### 默认

ON

启用插桩与跟踪技术（ITT）所需的设备库。

#### 说明

此选项启用或禁用用于 VTune™ 的插桩与跟踪技术（ITT）设备库的链接。这提供了注释（annotation），用于拦截由即时（Just in Time，JIT）编译生成的内核中的各种事件。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。如果指定 -fno-sycl-instrument-device-code，则不会链接插桩与跟踪技术（ITT）设备库。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

### fsycl-link

*告知编译器执行设备二进制文件（device binary）的部分链接（partial link）。*

#### 语法

Linux：

```
-fsycl-link
```

Windows：

```
-fsycl-link
```

#### 参数

无

#### 默认

OFF

不执行设备二进制文件的部分链接。

#### 说明

此选项告知编译器执行设备二进制文件的部分链接。

此部分链接随后由卸载包装器（offload wrapper）包装，使设备二进制文件可以由主机编译器或链接器链接。

当仅与 -fsycl（-fsycl -fsycl-link）一起使用时，驱动程序将生成可进行主机链接的设备对象（host linkable device object）。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：Linker > General > Generate partially linked device object to be used with the host link

Eclipse

Eclipse：Linker > General > Generate partially linked device object to be used with the host link

#### 替代选项

无

<!-- ==== PAGE 191 ==== -->
### fsycl-max-parallel-link-jobs

*告知编译器，可以同时派生（spawn）最多指定数量的进程，以执行链接 SYCL 应用程序所需的操作。这是一个实验性功能。*

#### 语法

Linux：

```
-fsycl-max-parallel-link-jobs=n
```

Windows：

```
-fsycl-max-parallel-link-jobs=n
```

#### 参数

**n**

是要派生的进程数量。

<!-- ==== PAGE 192 ==== -->
#### 默认

-fsycl-max-parallel-link-jobs=1

同时派生一个进程，执行链接 SYCL 应用程序所需的操作。

#### 说明

此选项告知编译器，可以同时派生最多指定数量的进程，以执行链接 SYCL 应用程序所需的操作。这是一个实验性功能。

使用此选项时，请注意以下限制：

- 如果指定了诸如 c 或 E 之类的编译器选项，此选项无效。
- 当通过 -fsycl-device-code-split=off 选项关闭设备代码拆分（device code split）时，此选项不生效。
- -fsycl-max-parallel-link-jobs 派生的进程数量不会超过应用程序产生的设备代码模块数量。

  例如，如果应用程序包含 m 个内核（kernel），请求了 per_kernel 设备代码拆分，并且 -fsycl-max-parallel-link-jobs 请求 n > m 个进程，则派生的最大进程数为 m。

- 不保证 n 个进程始终处于活动状态。

  例如，当前实现不保证附加进程在完成对当前设备代码模块的操作后，会立即重新分配到下一个设备代码模块。

- 不保证派生设备链接进程可以与构建系统级的并行化安全地组合。

每当为设备代码链接指定大量要派生的进程时，需要注意 RAM 使用量增加、过度订阅（oversubscription）风险等问题，这些问题可能导致性能问题，甚至可能引发编译问题。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了在 Linux* 上使用此选项的方法：

```
icx -fsycl -fsycl-max-parallel-link-jobs=4 a.cpp b.cpp c.cpp d.cpp -o a.out
icx -fsycl -fsycl-max-parallel-link-jobs=8 a.o b.o c.o d.so e.a -o b.out
```

#### 另请参阅

- `fsycl` 编译器选项

<!-- ==== PAGE 193 ==== -->
### fsycl-optimize-non-user-code

*告知编译器优化 SYCL 框架实用函数，并使内核代码保持未优化状态，以便进一步调试。*

#### 语法

Linux：

```
-fsycl-optimize-non-user-code
```

Windows：

```
-fsycl-optimize-non-user-code
```

#### 参数

无

#### 默认

OFF

SYCL 框架函数和方法不进行优化。

#### 说明

此选项告知编译器优化 SYCL 框架实用函数，并使内核代码保持未优化状态，以便进一步调试。

要使用此选项，还必须指定 -O0（Linux）或 /Od（Windows）选项。请勿指定任何其他优化设置，否则会出现编译错误。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下命令可以成功编译：

```
icpx -fsycl -O0 -fsycl-optimize-non-user-code ./code.cpp
```

以下命令会产生编译错误，因为只能指定 -O0 或 /Od：

```
icpx -fsycl -O2 -fsycl-optimize-non-user-code ./code.cpp
```

以下命令会产生编译错误，因为必须指定 -O0 或 /Od：

```
icpx -fsycl -fsycl-optimize-non-user-code ./code.cpp
```

<!-- ==== PAGE 194 ==== -->
### fsycl-pstl-offload

*启用将 C++ 标准并行算法自动卸载（offload）到 SYCL 设备。*

#### 语法

Linux：

```
-fsycl-pstl-offload[=arg]
-fno-sycl-pstl-offload
```

Windows：

```
/fsycl-pstl-offload[:arg]
/fno-sycl-pstl-offload
```

#### 参数

**arg**

是以下之一：

- cpu

  告知编译器执行到 SYCL CPU 设备的卸载。

- gpu

  告知编译器执行到 SYCL GPU 设备的卸载。

#### 默认

-fno-sycl-pstl-offload

C++ 标准并行算法不会自动卸载。

#### 说明

此选项启用将使用 std::execution::par_unseq 策略调用的 C++ 标准并行算法自动卸载到 SYCL 设备。卸载的算法通过 oneAPI Data Parallel C++ 库（oneAPI Data Parallel C++ Library，oneDPL）实现。

如果未指定 arg，则告知编译器执行到默认 SYCL 设备的卸载。

卸载支持需要 oneDPL。有关如何在环境中提供 oneDPL 的信息，请参阅 oneDPL 文档。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。

使用 fsycl-pstl-offload 选项时有以下限制、要求和约束：

- 并行算法可调用对象的限制

  并行算法可调用对象与 SYCL 内核具有相同的限制：

<!-- ==== PAGE 195 ==== -->
  - 不允许异常。
  - 不允许动态内存分配。
  - 可能有不支持的 std API。

  有关内核限制的完整列表，请参阅 SYCL 2020 规范。

- 数据放置要求

  - 只有使用 C++ 标准专用设施分配的堆内存（heap memory）才能传递给标准算法进行卸载。
  - std::vector 也可以与并行算法一起用于卸载，因为它在底层动态分配内存。
  - 主机上的栈（stack）分配不能用于已卸载的并行算法，栈上的 std::array 和 C 风格数组也是如此。针对这种情况的解决方案是，通过按值捕获到算法可调用对象中进行深拷贝，或在堆上分配 std::array 或 C 风格数组。

- 其他限制：

  - 并行算法可调用对象中只能使用标准 C++ API 的子集。有关完整列表，请参阅 oneDPL 文档中关于已测试标准 C++ API（Tested Standard C++ APIs）的说明。
  - 具有相同参数的 -fsycl-pstl-offload 选项必须应用于可执行文件或动态库中的所有编译单元（translation unit，TU）。

#### 性能

如果性能不令人满意，以下环境变量可能会有所帮助：

- 使用 SYCL_PI_LEVEL_ZERO_USM_ALLOCATOR 环境变量可以改善内存分配的性能。
- 使用 SYCL_CACHE_PERSISTENT 环境变量可以改善算法的启动时间性能。

有关这些环境变量的更多信息，请参阅 GitHub 上的 Environment Variables（环境变量）。

**注意：** 此选项允许你卸载到 NVIDIA* 和 AMD* GPU，以及 Intel GPU。

要使用 AMD GPU（仅限 Linux）：

- 阅读 Codeplay 提供的《oneAPI for AMD GPUs 指南》（oneAPI for AMD GPUs Guide）。
- 下载 oneAPI for AMD GPUs。

要使用 NVIDIA GPU（Linux 和 Windows）：

- 阅读 Codeplay 提供的《oneAPI for NVIDIA® GPUs 指南》（oneAPI for NVIDIA® GPUs Guide）。
- 访问「Download oneAPI for NVIDIA® GPUs」（下载 oneAPI for NVIDIA® GPUs）页面。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下展示了使用此选项的一种方式：

```cpp
#include <algorithm>
#include <vector>
#include <execution>

int main()
{
    std::vector<int> v(1000000);
    // If this code is compiled with -fsycl-pstl-offload=gpu, the 
    // for_each algorithm is going to be offloaded to the default  
    // SYCL GPU device automatically
    std::for_each(std::execution::par_unseq, v.begin(), v.end(), [](auto& v)
    {
        // do some computation
    });
}
```

<!-- ==== PAGE 196 ==== -->
### fsycl-rdc

*确定编译器在 SYCL* 卸载目标编译期间是否生成可重定位设备代码（relocatable device code，RDC）。*

#### 语法

Linux：

```
-fsycl-rdc
-fno-sycl-rdc
```

Windows：

```
-fsycl-rdc
-fno-sycl-rdc
```

#### 参数

无

#### 默认

-fsycl-rdc

编译器在 SYCL 卸载目标编译期间生成可重定位设备代码。

#### 说明

此选项确定编译器在 SYCL* 卸载目标编译期间是否生成可重定位设备代码（RDC）。

选项 -fno-sycl-rdc 在 SYCL 卸载目标编译期间禁用可重定位设备代码。它允许编译器按编译单元（per-translation-unit）链接设备代码。指定此选项时，设备代码不能使用 SYCL_EXTERNAL 函数。

选项 -fno-sycl-rdc 可能会缩短编译时间并降低编译器内存使用量。

如果同时指定选项 -fno-sycl-rdc 和选项 -c（Linux）或 /c（Windows），编译器将在生成的胖目标文件（fat object）中生成最终设备二进制文件。

如果同时指定选项 -fno-sycl-rdc 和选项 -fsycl-max-parallel-link-jobs，则可为胖静态归档（fat static archive）启用额外的设备链接并行性。

选项 -fno-sycl-rdc 会影响选项 -fsycl-device-code-split。如果同时指定这两个选项，则 -fsycl-device-code-split=off 等效于 -fsycl-device-code-split=per_source。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `c` 编译器选项
- `fsycl-max-parallel-link-jobs` 编译器选项
- `fsycl-targets` 编译器选项
- `fsycl-device-code-split` 编译器选项

<!-- ==== PAGE 197 ==== -->

<!-- ==== PAGE 198 ==== -->
### fsycl-remove-unused-external-funcs

*确定在 SYCL 设备代码编译期间是否移除未使用的 SYCL_EXTERNAL 函数。*

#### 语法

Linux：

```
-fsycl-remove-unused-external-funcs
-fno-sycl-remove-unused-external-funcs
```

Windows：

```
-fsycl-remove-unused-external-funcs
-fno-sycl-remove-unused-external-funcs
```

#### 参数

无

#### 默认

-fsycl-remove-unused-external-funcs

编译期间移除未使用的 SYCL_EXTERNAL 函数。

#### 说明

此选项确定在 SYCL 设备代码编译期间是否移除未使用的 SYCL_EXTERNAL 函数。

指定 -fno-sycl-remove-unused-external-funcs 可禁用此移除。此选项可以提升性能，因为它可防止 SYCL_EXTERNAL 函数被当作 SYCL 设备代码的入口点（entry point）。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icpx -g -fsycl -fno-sycl-remove-unused-external-funcs test.cpp
```

Windows

```
icx /Zi -fsycl -fno-sycl-remove-unused-external-funcs test.cpp
```

<!-- ==== PAGE 200 ==== -->
### fsycl-targets

*告知编译器为指定的设备目标生成代码。*

#### 语法

Linux：

```
-fsycl-targets=T1,...,Tn
```

Windows：

```
-fsycl-targets=T1,...,Tn
```

#### 参数

**T**

是目标三元组设备名称。如果指定多个 T，必须用逗号分隔。支持以下三元组：

- spir64

  告知编译器对基于 SPIR64 的设备使用默认启发式方法。这是默认值。你也可以将此值指定为 spir64-unknown-unknown。

- spir64_x86_64

  告知编译器为 Intel® CPU 生成代码。你也可以将此值指定为 spir64_x86_64-unknown-unknown。

<!-- ==== PAGE 199 ==== -->
- x86_64

  告知编译器提前为 x86_64 CPU 生成代码；它提供更好的可调试性（debuggability）。此三元组也可以指定为 x86_64-unknown-unknown。

- spir64_gen

  告知编译器为 Intel® 处理器显卡（Processor Graphics）生成代码。你也可以将此值指定为 spir64_gen-unknown-unknown。

#### 默认

spir64

编译器将对基于 SPIR64 的设备使用默认启发式方法。

#### 说明

此选项告知编译器为指定的设备目标生成代码。

通常，在链接应用程序时指定选项 -fsycl-targets，此时提前（Ahead of Time，AOT）编译的设备二进制文件嵌入在应用程序的胖可执行文件（fat executable）中。

但是，在编译源文件时，此选项也可以与选项 -c（Linux）或 /c（Windows）以及选项 -fno-sycl-rdc 组合使用。在这种情况下，AOT 编译的设备二进制文件嵌入在胖目标文件（fat object file）中。

**注意：** 包含 -sycldevice 的长语法值（例如 spir64-unknown-unknown-sycldevice）仍受支持，但已弃用（deprecated）。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：C/C++ > General > Specify SYCL offloading targets for AOT compilation

DPC++ > General > Specify SYCL offloading targets for AOT compilation

Eclipse

Eclipse：Intel(R) C++ Compiler > General > DPC++ > Specify SYCL offloading targets for AOT compilation

Intel(R) oneAPI DPC++ Compiler > General > DPC++ > Specify SYCL offloading targets for AOT compilation

#### 替代选项

无

#### 另请参阅

- `fsycl` 编译器选项
- `fsycl-force-target` 编译器选项

<!-- ==== PAGE 201 ==== -->
### fsycl-unnamed-lambda

*启用未命名 SYCL* lambda 内核。*

#### 语法

Linux：

```
-fsycl-unnamed-lambda
-fno-sycl-unnamed-lambda
```

Windows：

```
-fsycl-unnamed-lambda
-fno-sycl-unnamed-lambda
```

#### 参数

无

#### 默认

ON

启用未命名 SYCL lambda 内核。

#### 说明

此选项启用定义为 lambda 的未命名 SYCL 内核。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。如果指定 -fno-sycl-unnamed-lambda，则禁用未命名 SYCL lambda 内核。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：DPC++ > General > Allow unnamed SYCL lambda kernels

Eclipse

Eclipse：Intel(R) oneAPI DPC++ Compiler > Language > Allow unnamed SYCL lambda kernels

#### 替代选项

无

<!-- ==== PAGE 202 ==== -->
### fsycl-use-bitcode

*告知编译器以 LLVM 中间表示（Intermediate Representation，IR）bitcode 格式将设备代码生成到胖目标文件中。*

#### 语法

Linux：

```
-fsycl-use-bitcode
```

Windows：

```
-fsycl-use-bitcode
```

#### 参数

无

#### 默认

ON

发出 LLVM IR bitcode 格式。

#### 说明

此选项告知编译器以 LLVM 中间表示（IR）bitcode 格式将设备代码生成到胖目标文件中。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 203 ==== -->
### ftarget-compile-fast

*告知编译器执行较不激进的优化以减少编译时间，代价是生成次优的目标代码。这是一个实验性功能。*

#### 语法

Linux：

```
-ftarget-compile-fast
```

Windows：

```
/ftarget-compile-fast
```

#### 参数

无

#### 默认

OFF

不执行较不激进的优化来减少编译时间。

#### 说明

此选项告知编译器执行较不激进的优化以减少编译时间，代价是生成次优的目标代码。这是一个实验性功能。

在以下情况下指定此选项可能很有用：

- 处于开发阶段，希望在测试时快速周转（fast turnaround）
- 为采用即时（Just in Time，JIT）编译的产品指定 O2 或 O3 选项，且编译时间和执行性能都很重要时

对于采用提前（Ahead of Time，AOT）编译的产品，不建议使用此选项；在这种产品中，为了获得最佳性能，较长但一次性的编译可能是可以接受的。

**注意：** 如果你计划将目标文件作为最终产品的一部分交付，则不建议使用此编译器选项。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device skl" test.cpp -ftarget-compile-fast foo.cpp -o:a.out
icpx -fiopenmp -fopenmp-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device skl" -ftarget-compile-fast foo.cpp -o a.out
```

Windows

```
icx /Qiopenmp /Qopenmp-targets:spir64_gen -Xopenmp-target-backend=spir64_gen "-device skl" /ftarget-compile-fast foo.cpp /Fo:a.out
```

### ftarget-export-symbols

*在生成的目标库中公开导出的符号，以便其他模块可以查看。*

#### 语法

Linux：

```
-ftarget-export-symbols
-fno-target-export-symbols
```

Windows：

```
-ftarget-export-symbols
-fno-target-export-symbols
```

#### 参数

无

#### 默认

fno-target-export-symbols

生成的目标库中的导出符号不会公开。

#### 说明

此选项在生成的目标库中公开导出的符号，以便其他模块可以查看。它可以用来防止运行时的未解析符号（unresolved symbol）问题。

**注意：** 启用 SYCL 或 OpenMP 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：C/C++: Linker > DPC++ > Expose exported symbols

DPC++: Linker > General > Expose exported symbols

Linux

Eclipse：C/C++: Intel C++ Linker > DPC++ > Expose exported symbols

DPC++: Linker > General > Expose exported symbols

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icpx -fsycl -fsycl-targets=spir64_gen -ftarget-export-symbols -Xsycl-target-backend "-device *"
icpx -fiopenmp -fopenmp-targets=spir64_gen -ftarget-export-symbols -Xopenmp-target-backend "-device *"
```

Windows

```
icx -fsycl -fsycl-targets=spir64_gen -ftarget-export-symbols -Xsycl-target-backend "-device *"
icx -Qopenmp -Qopenmp-targets=spir64_gen -ftarget-export-symbols -Xopenmp-target-backend "-device *"
```

<!-- ==== PAGE 204 ==== -->

<!-- ==== PAGE 205 ==== -->
### ftarget-register-alloc-mode, Qtarget-register-alloc-mode

*为受支持的目标后端指定特定硬件的寄存器分配模式（register allocation mode）。*

#### 语法

Linux：

```
-ftarget-register-alloc-mode=device-name:reg-mode[, device-name:reg-mode][,...]
```

Windows：

```
/Qtarget-register-alloc-mode:device-name:reg-mode[, device-name:reg-mode][,...]
```

#### 参数

**device-name**

是设备名称。目前，你只能指定以下设备：

- pvc

  表示 Ponte Vecchio 设备。将来可能会添加更多设备。

**reg-mode**

是寄存器分配模式。可以是以下任何一种：

- default

  告知目标后端在选择寄存器分配模式时不施加任何规范。

- small

  告知目标后端选择小型寄存器分配模式（对于 Ponte Vecchio，这意味着使用 128 个寄存器文件）。

- large

  告知目标后端选择大型寄存器分配模式（对于 Ponte Vecchio，这意味着使用 256 个寄存器文件）。

- auto

  告知目标后端根据内核分析使用内部启发式方法选择寄存器分配模式。

#### 默认

以下是在 Ponte Vecchio 硬件上的默认行为：

Linux*：

```
-ftarget-register-alloc-mode=pvc:auto
```

告知目标后端根据内核分析使用内部启发式方法选择寄存器分配模式。

Windows*：

```
/Qtarget-register-alloc-mode=pvc:default
```

告知目标后端在选择寄存器分配模式时不施加任何规范。

#### 说明

此选项为受支持的目标后端指定特定硬件的寄存器分配模式。目前，如果你针对的不是 Ponte Vecchio 硬件，此选项无效。

**警告：** 在为 Ponte Vecchio 编译 SYCL* 程序或 OpenMP*-offload 程序时，或者程序将在 Ponte Vecchio 上运行时，不应使用 -Xs 高级选项中的 Intel® 图形编译器（Intel® Graphics Compiler，IGC）选项（例如 -ze-opt-large-register-file）来指定寄存器分配模式。相反，应使用 -ftarget-register-alloc-mode（Linux）或 /Qtarget-register-alloc-mode（Windows）选项。

但是，当你针对其他硬件时，应使用 IGC 选项。

有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icpx -fiopenmp -fopenmp-targets=spir64 -ftarget-register-alloc-mode=pvc:large a.cpp
icpx -fsycl -ftarget-register-alloc-mode=pvc:large -fsycl-targets=spir64_gen -Xs "-device pvc"
```

Windows

```
icx /Qiopenmp /Qopenmp-targets:spir64 /Qtarget-register-alloc-mode:pvc:large a.cpp
icx -fsycl /Qtarget-register-alloc-mode:pvc:large -fsycl-targets=spir64_gen -Xs "-device pvc"
```

<!-- ==== PAGE 206 ==== -->
### nolibsycl

*禁用 SYCL* 运行时库的链接。*

#### 语法

Linux：

```
-nolibsycl
```

Windows：

```
-nolibsycl
```

#### 参数

无

#### 默认

OFF

链接 SYCL* 运行时库。

#### 说明

此选项禁用 SYCL* 运行时库的链接。

使用 icx/icpx 编译器驱动程序时，只有在指定了 -fsycl 选项的情况下，此选项才有效。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 208 ==== -->
### qopenmp, Qopenmp

*启用对 OpenMP* 功能（如 parallel、simd 和 offloading 指令）的识别，并告知并行化器根据 OpenMP* 指令生成多线程代码。这是编译器选项 -fiopenmp（和 /Qiopenmp）的替代名称。*

#### 语法

Linux：

```
-qopenmp
-qno-openmp
```

Windows：

```
/Qopenmp
/Qopenmp-
```

#### 参数

无

#### 默认

-qno-openmp 或 /Qopenmp-

编译器不生成任何 OpenMP* 多线程代码。

<!-- ==== PAGE 207 ==== -->
#### 说明

此选项启用对 OpenMP* 功能的识别，并告知并行化器根据 OpenMP* 指令生成多线程代码。代码可以在单处理器和多处理器系统上并行执行。

此选项适用于任何优化级别。不指定优化（Linux* 上为 -O0，Windows* 上为 /Od）有助于调试 OpenMP 应用程序。

选项 -fiopenmp（和 /Qiopenmp）是选项 -qopenmp（和 /Qopenmp）的替代名称。

**注意：** 要启用对指定 GPU 目标的卸载，还必须指定选项 -fopenmp-targets（Linux*）或 /Qopenmp-targets（Windows）。

**注意：** 使用 OpenMP* API 的选项在 Intel® 微处理器和非 Intel 微处理器上都可用，但这些选项在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。

在 Intel® 微处理器上与非 Intel 微处理器上表现可能不同的主要、用户可见的 OpenMP 构造和功能列表包括：锁（内部和用户可见）、SINGLE 构造、屏障（显式和隐式）、并行循环调度、归约（reduction）、内存分配、线程亲和性（thread affinity）和绑定（binding）。

**产品与性能信息**

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

#### IDE 等效选项

Visual Studio

Visual Studio：Language > OpenMP* Support

Eclipse

Eclipse：Language > Process OpenMP Directives

#### 替代选项

Linux：-fiopenmp

Windows：/Qiopenmp

#### 示例

以下命令对 "parallel"、"loop" 和 "simd" 等 OpenMP 构造启用 OpenMP 并行化（但不进行卸载）：

```
icx -qopenmp foo.c   
```

由于未指定 -qopenmp 选项，以下命令启用 SIMD 向量化，但不启用 OpenMP 并行化或卸载：

```
icpx -qopenmp-simd foo.c 
```

以下命令启用 OpenMP 并行化和 SIMD 向量化，并卸载到 spir64 目标：

```
icpx -qopenmp -fopenmp-targets=spir64 bar1.cpp  
```

#### 另请参阅

- `fopenmp-targets`、`Qopenmp-targets` 编译器选项
- `fiopenmp`、`Qiopenmp` 编译器选项
- `fopenmp` 编译器选项

<!-- ==== PAGE 209 ==== -->
### qopenmp-link

*控制编译器链接静态还是动态 OpenMP* 运行时库。*

#### 语法

Linux：

```
-qopenmp-link=library
```

Windows：

无

#### 参数

**library**

指定要使用的 OpenMP 库。可能的值为：

- static

  告知编译器链接静态 OpenMP 运行时库。请注意，静态 OpenMP 库已弃用。

- dynamic

  告知编译器链接动态 OpenMP 运行时库。

#### 默认

-qopenmp-link=dynamic

编译器链接动态 OpenMP* 运行时库。但是，如果指定了 Linux* 选项 -static，编译器将链接静态 OpenMP 运行时库。

#### 说明

此选项控制编译器链接静态还是动态 OpenMP* 运行时库。

要链接静态 OpenMP 运行时库（RTL）并创建纯静态可执行文件，必须指定 -qopenmp-link=static。但是，我们强烈建议使用默认设置 -qopenmp-link=dynamic。

选项 -qopenmp-link=dynamic 不能与选项 -static 结合使用。如果尝试同时指定这两个选项，将显示错误。

**注意：** 编译器选项 -static-intel 和 -shared-intel（Linux*）不影响链接哪个 OpenMP 运行时库。

**注意：** 在 Linux 系统上，OpenMP 运行时库依赖于使用 libpthread 和 libc（使用 gcc 编译时为 libgcc）。libpthread 和 libc（libgcc）必须同为静态或同为动态。

如果 libpthread 和 libc（libgcc）都是静态的，则应使用静态版本的 OpenMP 运行时。如果 libpthread 和 libc（libgcc）都是动态的，则可以使用静态或动态版本的 OpenMP 运行时。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

### qopenmp-simd, Qopenmp-simd

*启用或禁用 OpenMP* SIMD 编译。*

#### 语法

Linux：

```
-qopenmp-simd
-qno-openmp-simd
```

Windows：

```
/Qopenmp-simd
/Qopenmp-simd-
```

#### 参数

无

#### 默认

-qno-openmp-simd 或 /Qopenmp-simd-

禁用 OpenMP* SIMD 编译。

#### 说明

此选项启用或禁用 OpenMP* SIMD 编译。

如果你想在不影响其他 OpenMP 功能的情况下启用或禁用 SIMD 支持，可以使用此选项。在这种情况下，无需链接 OpenMP 运行时库，编译器也无需生成 OpenMP 运行时初始化代码。

指定 [q 或 Q]openmp 时，它隐含 [q 或 Q]openmp-simd。

如果将此选项与 [q 或 Q]openmp 选项一起指定，则可能会影响其他 OpenMP 功能。

选项 -qopenmp-simd 等效于选项 -fiopenmp-simd；选项 /Qopenmp-simd 等效于选项 /Qiopenmp-simd。

**注意：** 希望使用 LLVM 社区实现的 OpenMP* 的高级用户，可以通过使用选项 -fopenmp 和 -fopenmp-simd 获得大部分此类功能。

#### IDE 等效选项

无

#### 替代选项

Linux：-fiopenmp-simd

Windows：/Qiopenmp-simd

#### 示例

以下示例中的命令行等效于仅指定 [q 或 Q]openmp-simd。在这种情况下，只提供 SIMD 支持，不链接 OpenMP* 库，并且只处理与 SIMD 相关的 omp pragma：

Linux

```
-qno-openmp -qopenmp-simd   
```

Windows

```
/Qopenmp- /Qopenmp-simd     
```

在以下示例中，提供 SIMD 支持，链接 OpenMP 库，并生成 OpenMP 运行时初始化代码：

Linux

```
-qopenmp -qopenmp-simd       
```

Windows

```
/Qopenmp /Qopenmp-simd       
```

#### 另请参阅

- `qopenmp`、`Qopenmp` 编译器选项
- `O` 编译器选项

<!-- ==== PAGE 210 ==== -->

<!-- ==== PAGE 211 ==== -->
### qopenmp-stubs, Qopenmp-stubs

*启用按顺序模式编译 OpenMP* 程序。*

#### 语法

Linux：

```
-qopenmp-stubs
```

Windows：

```
/Qopenmp-stubs
```

#### 参数

无

#### 默认

OFF

不链接 OpenMP* 函数桩（stub）库。

#### 说明

此选项启用按顺序模式编译 OpenMP* 程序。OpenMP 指令被忽略，并链接一个桩（stub）OpenMP 库。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：Language > OpenMP Support

Linux

Eclipse：Language > Process OpenMP Directives

#### 替代选项

无

#### 另请参阅

- `qopenmp`、`Qopenmp` 编译器选项

<!-- ==== PAGE 212 ==== -->
### Wno-sycl-strict

*禁用强制执行严格 SYCL* 语言兼容性的警告。*

#### 语法

Linux：

```
-Wno-sycl-strict
```

Windows：

```
-Wno-sycl-strict
```

#### 参数

无

#### 默认

OFF

启用强制执行严格 SYCL* 语言兼容性的警告。

#### 说明

此选项禁用强制执行严格 SYCL* 语言兼容性的警告。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 213 ==== -->
### Xopenmp-target

*允许将选项传递给 OpenMP* 目标的设备编译工具链（tool chain）中的指定工具。*

#### 语法

Linux：

```
-Xopenmp-target-tool=T "options"
```

Windows：

```
-Xopenmp-target-tool=T "options"
```

#### 参数

**tool**

可以是以下之一：

- frontend

  表示目标三元组 T 的基于标准可移植中间表示（Standard Portable Intermediate Representation，SPIR-V*）的设备编译器的前端（frontend）+ 中端（middle end）。中端是基于 SPIR-V* 的设备编译器生成 SPIR-V* 的部分。随后编译器驱动程序将该 SPIR-V* 传递给目标 T 的后端。

- backend

  表示目标三元组 T 的提前（Ahead of Time，AOT）编译，以及目标 T 在运行时的即时（Just in Time，JIT）编译。

- linker

  表示目标三元组 T 的设备代码链接器。

某些目标的前端和后端可能位于同一组件中；在这种情况下，选项会合并。

**T**

是目标三元组设备。

**options**

是要传递给工具（tool）的选项。

#### 默认

OFF

不向任何工具传递选项。

#### 说明

此选项允许将选项传递给 OpenMP 目标的设备编译工具链中的指定工具。

**注意：** 启用 OpenMP* 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：Linker > General > Pass <arg> to the backend of target device compiler specified by <triple> for OpenMP offload

DPC++ > Language > Pass <arg> to the frontend of target device compiler for OpenMP offload

C/C++ > Language [Intel C++] > Pass <arg> to the frontend of target device compiler for OpenMP offload

Linker > General > Pass <arg> to the device code linker for OpenMP offload

Linux

Eclipse：Linker(Or Intel C++ Linker) > General > Pass <arg> to the backend of target device compiler specified by <triple> for OpenMP offload

Intel(R) oneAPI DPC++ Compiler > Language > Pass <arg> to the frontend of target device compiler for OpenMP offload

Intel C++ Compiler > Language > Pass <arg> to the frontend of target device compiler for OpenMP offload

Linker(Or Intel C++ Linker) > General > Pass <arg> to the device code linker for OpenMP offload

#### 替代选项

无

#### 另请参阅

- `Xs` 编译器选项

<!-- ==== PAGE 214 ==== -->
### Xs

*将选项传递给后端工具。*

#### 语法

Linux：

```
-Xs -option 或 -Xsoption
```

Windows：

```
-Xs -option 或 -Xsoption
```

#### 参数

**option**

是要在设备编译中传递给后端工具的选项。要查看 option 可以使用的值，请指定编译器选项 -fsycl-help 以显示离线工具（offline tool）的帮助信息。

#### 默认

OFF

不向后端工具传递任何选项。

#### 说明

此选项将选项传递给后端工具。它是选项 Xsycl-target-backend 或选项 Xopenmp-target-backend 的替代形式。

例如，以下选项（使用 -Xsoption 语法形式）：

```
-Xsversion
```

以及以下选项（使用 -Xs -option 语法形式）：

```
-Xs -version
```

都等效于指定：

```
-Xsycl-target-backend -version
```

或

```
-Xopenmp-target-backend -version
```

**注意：** 使用提前（Ahead of Time，AOT）编译时，通过 -Xs 传递的选项不是编译器选项。要查看使用 AOT 时可以通过 -Xs 传递的选项列表，请在命令行上指定 -fsycl-help=gen 或 -fsycl-help=x86_64。

**注意：** 启用卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `Xsycl-target` 编译器选项
- `Xopenmp-target` 编译器选项

<!-- ==== PAGE 216 ==== -->
### Xsycl-target

*允许将选项传递给 SYCL* 目标的设备编译工具链中的指定工具。*

#### 语法

Linux：

```
-Xsycl-target-tool=T "options"
```

Windows：

```
-Xsycl-target-tool=T "options"
```

#### 参数

**tool**

可以是以下之一：

<!-- ==== PAGE 215 ==== -->
- frontend

  表示目标三元组 T 的基于标准可移植中间表示（SPIR-V*）的设备编译器的前端 + 中端。中端是基于 SPIR-V* 的设备编译器生成 SPIR-V* 的部分。随后编译器驱动程序将该 SPIR-V* 传递给目标 T 的后端。

- backend

  表示目标三元组 T 的提前（AOT）编译，以及目标 T 在运行时的即时（JIT）编译。

- linker

  表示目标三元组 T 的设备代码链接器。

某些目标的前端和后端可能位于同一组件中；在这种情况下，选项会合并。

**T**

是目标三元组设备。

**options**

是要传递给工具（tool）的选项。

#### 默认

OFF

不向任何工具传递选项。

#### 说明

此选项允许将选项传递给 SYCL 目标的设备编译工具链中的指定工具。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：Linker > General > Pass <arg> to the backend of target device compiler specified by <triple> (target-backend)

DPC++ > General > Pass <arg> to the frontend of target device compiler (target-frontend)

Linker > General > Pass <arg> to the device code linker (target-linker)

Eclipse

Eclipse：Linker > General > Pass <arg> to the backend of target device compiler specified by <triple> (target-backend)

Intel(R) oneAPI DPC++ Compiler > General > Pass <arg> to the frontend of target device compiler (target-frontend)

Linker > General > Pass <arg> to the device code linker (target-linker)

#### 替代选项

无

#### 另请参阅

- `Xs` 编译器选项

<!-- ==== PAGE 217 ==== -->
## 过程间优化选项（Interprocedural Optimization Options）

本节包含与过程间优化（interprocedural optimization）相关的编译器选项的说明。这些选项按字母顺序列出。

### flto

*启用全程序链接时优化（link time optimization，LTO）。*

#### 语法

Linux：

```
-flto[=arg]
-fno-lto
```

Windows：

```
-flto[=arg]
-fno-lto
```

#### 参数

**arg**

是要执行的链接时优化。可能的值为：

- full

  告知编译器在执行链接时优化（LTO）之前将所有输入合并到单个模块中。如果指定不带参数的 -flto，这是默认值。

- thin

  告知编译器从摘要（summary）中读取信息，然后并行执行 LTO。这种形式的 LTO（也称为 ThinLTO）是可扩展且增量的。有关 thin LTO 的更多信息，请参阅 https://clang.llvm.org/docs/ThinLTO.html。

#### 默认

-fno-lto

不执行链接时优化。

#### 说明

此选项启用全程序链接时优化（LTO）。

如果指定选项 -fno-lto，则禁用全程序链接时优化。

如果指定 -flto 或 -flto=full，由于额外的优化，编译时间可能会增加。

Linux：

可以将选项 -ipo 指定为 -flto 的别名。-ipo 等效于 -flto。如果要指定非默认链接器，还必须指定 fuse-ld 选项。否则，将使用默认链接器 ld。

Windows：

可以将 /Qipo 指定为 -flto 的别名。/Qipo 在编译步骤中与 -flto 相同。在链接步骤中，编译器会自动添加 -fuse-ld=lld，以便选取正确的链接器（lld）来执行预期的优化。此自动添加仅对 /Qipo 执行；在 Windows 上不会对 -flto 执行。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `ipo`、`Qipo` 编译器选项
- `fuse-ld` 编译器选项

<!-- ==== PAGE 218 ==== -->
### ipo, Qipo

*启用文件之间的过程间优化。*

#### 语法

Linux：

```
-ipo
-no-ipo
```

Windows：

```
/Qipo
/Qipo-
```

#### 参数

无

#### 默认

-no-ipo 或 /Qipo-

不启用多文件过程间优化。

#### 说明

此选项启用文件之间的过程间优化。这也称为多文件过程间优化（multifile interprocedural optimization，multifile IPO）或全程序优化（Whole Program Optimization，WPO）。

指定此选项时，编译器会对在单独文件中定义的函数调用执行内联函数展开（inline function expansion）和其他过程间优化。然后它会创建一个目标文件。你不能为创建的目标文件指定名称。

Linux

选项 -ipo 会自动设置选项 -flto。

Windows

选项 /Qipo 会自动设置选项 -fuse-ld=lld。

**注意：** 当你将 [Q]ipo 选项与 [q 或 Q]opt-report 选项一起指定时，会在编译步骤中为每个被编译的文件以及链接时编译生成优化报告。编译步骤中生成的文件命名为 <file-name>.optrpt。链接步骤中生成的文件称为 ipo_out.optprt。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：Optimization > Interprocedural Optimization

Linux

Eclipse：Optimization > Enable Whole Program Optimization

#### 替代选项

无

#### 另请参阅

- `flto` 编译器选项
- `fuse-ld` 编译器选项

## 配置文件引导优化选项（Profile Guided Optimization Options）

本节包含与配置文件引导优化（profile-guided optimization，PGO）相关的编译器选项的说明。这些选项按字母顺序列出。

<!-- ==== PAGE 219 ==== -->
### fprofile-dwo-dir

*指定使用 fprofile-sample-generate 和 gsplit-dwarf 选项时 .dwo 文件的存储目录。这是一个实验性功能。*

#### 语法

Linux：

```
-fprofile-dwo-dir=dir
```

Windows：

```
/fprofile-dwo-dir:dir
```

#### 参数

**dir**

是存储 DWARF .dwo 文件的目录。

#### 默认

OFF

编译器将 .dwo 文件存储在默认目录中。

#### 说明

此选项指定使用 fprofile-sample-generate 和 gsplit-dwarf 选项时 .dwo 文件的存储目录。这是一个实验性功能。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例在 profile_dwo 目录中创建 a.dwo、b.dwo 和 c.dwo 文件。如果该目录尚不存在，将创建该目录。

Linux

```
icpx -c -fprofile-sample-generate -gsplit-dwarf -fprofile-dwo-dir=profile_dwo a.cpp 
icx -c -fprofile-sample-generate -gsplit-dwarf -fprofile-dwo-dir=profile_dwo b.c
```

Windows

```
icx /c /fprofile-sample-generate -gsplit-dwarf /fprofile-dwo-dir:profile_dwo c.cpp
```

#### 另请参阅

- `fprofile-sample-generate` 编译器选项
- `gsplit-dwarf` 编译器选项

<!-- ==== PAGE 220 ==== -->
### fprofile-ml-use

*启用使用预训练的机器学习模型来预测分支执行概率，以驱动配置文件引导优化。这是一个已弃用的选项，将在未来的版本中移除。*

#### 语法

Linux：

```
-fprofile-ml-use
```

Windows：

```
/fprofile-ml-use
```

#### 参数

无

#### 默认

OFF

编译器对配置文件引导优化采用默认的静态启发式方法。

#### 说明

此选项启用使用预训练的机器学习模型来预测分支执行概率，以驱动配置文件引导优化。

这是一个已弃用的选项，将在未来的版本中移除。没有替代选项。

此选项取代编译器中的默认静态启发式方法，并作为单遍（single-pass）代理，通过插桩/采样（instrumentation/sampling）获得真正的两遍（2-pass）分析方法所带来的性能提升。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：DPC++ > Optimization > Use Pre-trained Machine Learning Model for Profile Guided Optimizations

C/C++ -> Optimization [Intel C++] > Use Pre-trained Machine Learning Model for Profile Guided Optimizations

Eclipse

Eclipse：Intel® oneAPI DPC++ Compiler > Optimization > Use Pre-trained Machine Learning Model for Profile Guided Optimizations (-fprofile-ml-use)

Intel C++ Compiler > Optimization > Use Pre-trained Machine Learning Model for Profile Guided Optimizations

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icx  -c  -fprofile-ml-use t.c 
icpx  -c  -fprofile-ml-use  t.cpp 
```

Windows

```
icx  /c  /fprofile-ml-use  t.cpp  
```

### fprofile-sample-generate

*启用编译器和链接器为硬件配置文件引导优化（Hardware Profile-Guided Optimization，HWPGO）生成信息并调整优化。*

<!-- ==== PAGE 221 ==== -->
#### 语法

Linux：

```
-fprofile-sample-generate[=level]
```

Windows：

```
/fprofile-sample-generate[:level]
```

#### 参数

**level**

指定编译器应执行的操作。可能的值为：

- none

  与不指定 fprofile-sample-generate 选项相同。

- keep-all-opt

  告知编译器和链接器为 HWPGO 生成信息，而不禁用任何优化。如果未指定 level，这是默认值。

- med-fidelity

  告知编译器和链接器为 HWPGO 生成信息，并禁用一些抑制配置文件保真度（profile fidelity）的优化。

- max-fidelity

  告知编译器和链接器为 HWPGO 生成信息，并禁用大多数编译器优化。这提供了一个以执行计数配置文件保真度为首要目标的二进制文件。

#### 默认

OFF

编译器和链接器不为 HWPGO 生成信息。

#### 说明

此选项启用编译器和链接器为硬件配置文件引导优化（HWPGO）生成信息并调整优化。

在 Windows 上，使用此选项时适用以下注意事项：

- 需要 LLD 链接器，如果 icx/icpx 未调用 LLD 链接器，则必须将 /profile-sample-generate 指定为链接选项。
- 不要将 /Ob0 或 /Ob1 选项与 /fprofile-sample-generate 或 /fprofile-sample-use 一起指定，因为它会禁用内联（inline）。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `fprofile-sample-use` 编译器选项
- `fprofile-dwo-dir` 编译器选项
- 硬件配置文件引导优化（Hardware Profile-Guided Optimization）

<!-- ==== PAGE 222 ==== -->
### fprofile-sample-use

*启用编译器和链接器使用硬件配置文件引导优化（HWPGO）的信息。这是一个实验性功能。*

#### 语法

Linux：

```
-fprofile-sample-use=profile-file
-fno-profile-sample-use
```

Windows：

```
/fprofile-sample-use:profile-file
/fno-profile-sample-use
```

#### 参数

**profile-file**

是由 llvm-profgen 生成的配置文件数据文件。

#### 默认

fno-profile-sample-use

优化期间不使用配置文件信息。

#### 说明

此选项启用编译器和链接器使用硬件配置文件引导优化（HWPGO）的信息。这是一个实验性功能。

**注意：** 在 Windows 上，不要将 /Ob0 或 /Ob1 选项与 /fprofile-sample-use 或 /fprofile-sample-generate 一起指定，因为它会禁用内联。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `fprofile-sample-generate` 编译器选项
- `fprofile-dwo-dir` 编译器选项
- 硬件配置文件引导优化（Hardware Profile-Guided Optimization）

<!-- ==== PAGE 223 ==== -->
## 优化报告选项（Optimization Report Options）

本节包含与优化报告（optimization report）相关的编译器选项的说明。这些选项按字母顺序列出。

<!-- ==== PAGE 224 ==== -->
### qopt-report, Qopt-report

*启用生成包含优化转换（transformation）信息的文本文件。*

#### 语法

Linux：

```
-qopt-report[=arg]
```

Windows：

```
/Qopt-report[=arg]
```

#### 参数

**arg**

确定报告中的详细程度。可能的值为：

- 0

  禁用优化报告的生成。这是未指定该选项时的默认值。

- 1 或 low

  告知编译器仅输出肯定性注释（positive remark）。也就是说，只报告实际发生的转换。

- 2 或 medium

  告知编译器创建低详细程度的报告，并输出否定性注释，以及转换未发生的原因。如果未指定 arg，这是默认值。

- 3 或 high

  告知编译器创建中等详细程度的报告，以及所有其他细节。

#### 默认

OFF

不生成优化报告。

#### 说明

此选项启用生成包含优化转换信息的文本文件。

该文件提供正在编译的源文件的优化信息。例如：

```
icx -fiopenmp -qopt-report foo.c
```

此命令将生成一个名为 foo.optrpt 的文件，其中包含优化报告消息。

启用卸载时，会生成两个优化报告：

- 仅进行 CPU 编译时，生成名为 foo.optrpt 的主机端优化报告。
- 生成设备端优化报告，形式为 foo-xxx-yyy.optrpt，其中 xxx 根据卸载类型为 "sycl" 或 "openmp"，"yyy" 是卸载目标的名称。

例如，如果编译时指定了 -fopenmp-targets=spir64 选项，则报告命名为 foo-openmp-spir64.optrpt。

**注意：** 在 2025.0 之前的版本中，此选项还会生成包含 LLVM 社区优化注释的 YAML 格式优化报告。从 2025.0 版本开始，此选项将不再生成 YAML 文件。但是，你仍然可以使用 Clang 选项 -fsave-optimization-record 生成 YAML 报告。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- 优化报告（Optimization Reports）
- `qopt-report-file`、`Qopt-report-file` 编译器选项
- `qopt-report-phase`、`Qopt-report-phase` 编译器选项

<!-- ==== PAGE 225 ==== -->
### qopt-report-file, Qopt-report-file

*指定生成的优化报告输出是发送到文件、stderr 还是 stdout。*

#### 语法

Linux：

```
-qopt-report-file=keyword
```

Windows：

```
/Qopt-report-file:keyword
```

#### 参数

**keyword**

指定报告输出的位置。你可以指定以下之一：

- filename

  指定生成的报告应写入的文件名。

- stderr

  表示生成的报告应发送到 stderr。

- stdout

  表示生成的报告应发送到 stdout。此设置也可以指定为 -qopt-report-stdout（Linux）或 /Qopt-report-stdout（Windows）。

#### 默认

OFF

不生成优化报告。

#### 说明

此选项指定生成的优化报告输出是发送到文件、stderr 还是 stdout。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。

指定 -qopt-report-file=stdout（Linux）或 /Qopt-report-file:stdout（Windows）与指定选项 -qopt-report-stdout（Linux）或 /qopt-report-stdout（Windows）相同。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：Diagnostics > Optimization Diagnostic File

Diagnostics > Emit Optimization Diagnostic to File

Eclipse

Eclipse：Compilation Diagnostics > Emit Optimization Diagnostics to File

Compilation Diagnostics > Optimization Diagnostics File

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

<!-- ==== PAGE 226 ==== -->
### qopt-report-names, Qopt-report-names

*指定优化报告中应显示 mangled（修饰）还是 unmangled（反修饰）名称。*

#### 语法

Linux：

```
-qopt-report-names=keyword
```

Windows：

```
/Qopt-report-names:keyword
```

#### 参数

**keyword**

指定名称的形式。你可以指定以下之一：

- mangled

  表示优化报告应包含 mangled（修饰）名称。

- unmangled

  表示优化报告应包含 unmangled（反修饰）名称。

#### 默认

unmangled

如果未指定此选项且生成了优化报告，则优化报告中显示 unmangled（反修饰）名称。

#### 说明

此选项指定优化报告中应显示 mangled（修饰）还是 unmangled（反修饰）名称。如果使用此选项，必须指定 mangled 或 unmangled。

如果指定 mangled，则会向优化报告中的名称添加编码（encoding，也称为修饰 decoration）。当你希望将注释与汇编列表对应起来时，此选项很适用。

如果指定 unmangled，则不会向优化报告中的名称添加编码（或修饰）。当你希望将注释与源代码列表对应起来时，此选项很适用。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

<!-- ==== PAGE 227 ==== -->
### qopt-report-phase, Qopt-report-phase

*指定为其生成优化报告的一个或多个优化器阶段。*

#### 语法

Linux：

```
-qopt-report-phase[=list]
```

Windows：

```
/Qopt-report-phase[:list]
```

#### 参数

**list**

（可选）指定要为其生成报告的一个或多个阶段。如果指定多个阶段，必须用逗号分隔。你可以指定的值为：

- cg

  代码生成阶段

- ipo

  过程间优化阶段

- loop

  循环嵌套优化阶段

- openmp

  OpenMP* 阶段

- pgo

  配置文件引导优化阶段

- vec

  向量化阶段

- all

  所有优化器阶段。如果未指定 list，这是默认值。

#### 默认

OFF

不生成优化报告。

#### 说明

此选项指定为其生成优化报告的一个或多个优化器阶段。

对于某些阶段，你还需要指定其他选项：

- 如果指定 cg 阶段，还必须指定 O1、O2（默认）或 O3 选项。
- 如果指定 loop 阶段，还必须指定 O2（默认）或 O3 选项。
- 如果指定 openmp 阶段，还必须指定 fiopenmp（或 /Qiopenmp）选项或 [q 或 Q]openmp 选项。
- 如果指定 pgo 阶段，还必须指定 Clang 选项 -fprofile-use 或 -fprofile-sample-use。有关 Clang 选项的更多信息，请参阅 Clang 文档。
- 如果指定 vec 阶段，还必须指定 O2（默认）或 O3 选项。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。但是，如果你想获取每个阶段的更多详细信息，请将此选项与 [q 或 Q]opt-report=n 选项一起指定，并为 n 指定适当的值以指示所需的详细程度。

启用优化报告时，默认值为 -qopt-report-phase=all（Linux*）或 /Qopt-report-phase:all（Windows*）。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

### qopt-report-stdout, Qopt-report-stdout

*指定生成的报告应发送到 stdout。*

#### 语法

Linux：

```
-qopt-report-stdout
```

Windows：

```
/Qopt-report-stdout
```

#### 参数

无

#### 默认

OFF

不生成优化报告。

#### 说明

此选项指定生成的优化报告输出发送到 stdout。它与指定 -qopt-report-file=stdout（Linux）或 /Qopt-report-file:stdout（Windows）相同。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

<!-- ==== PAGE 228 ==== -->
## 浮点选项（Floating-Point Options）

本节包含与浮点（floating-point）计算相关的编译器选项的说明。这些选项按字母顺序列出。

### ffp-accuracy, Qfp-accuracy

*允许你指定浮点运算和库调用的所需精度。*

#### 语法

Linux：

```
-ffp-accuracy=value
```

Windows：

```
/Qfp-accuracy:value
```

#### 参数

**value**

是编译器应使用的精度。可能的值为：

- high

  设置最大误差为 1 ulp。

- medium

  设置最大误差为 4 ulp。

- low

  将单精度函数的最大误差设置为 11 位精度（约 8192 ulp），将双精度函数的最大误差设置为 26 位精度。

- sycl

  由 OpenCL 规范中的数学函数精度确定，请参阅「Relative Error as ULPs」（以 ULP 表示的相对误差）。

- cuda

  由 CUDA 标准确定，请参阅「Mathematical Functions」（数学函数）。

#### 默认

OFF

如果未指定 ffp-accuracy 或 Qfp-accuracy 选项：

- 在主机上，浮点运算和库调用的精度由选项 -fp-model（Linux*）和选项 /fp（Windows*）的设置决定。
- 在卸载设备上，默认精度取决于设备。
