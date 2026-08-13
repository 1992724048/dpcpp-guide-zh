<!-- ==== PAGE 744 ==== -->


Level Zero

## 主机端编译器 Sanitizer

当经过 sanitizer 检测的应用程序加载其他共享库时，主机端 sanitizer 不支持 RTLD_DEEPBIND 标志。使用 RTLD_DEEPBIND 加载共享库时，必须忽略此标志。为解决此问题，我们引入了以下环境变量来清除该标志：

| 环境变量 | 描述 |
| ---- | ---- |
| `export ASAN_OPTIONS=clear_deepbind_flag=1` | 用于 AddressSanitizer（ASan） |
| `export MSAN_OPTIONS=clear_deepbind_flag=1` | 用于 MemorySanitizer（MSan） |
| `export TSAN_OPTIONS=clear_deepbind_flag=1` | 用于 ThreadSanitizer（TSan） |

> **注意：** 如果您的应用程序严重依赖 RTLD_DEEPBIND 标志，为主机端 sanitizer 启用此标志时可能会出现一些问题。

对于主机端 MSan，可能会出现误报漏报（false negative），因为经 MSan 插桩的应用程序可能依赖所有库的插桩版本（包括 GPU 驱动程序，如 Intel® Graphics Compiler 库、SYCL* 运行时库等）来传播正确的内存信息。由于这些库中有许多是用 C++ 编写的，因此还需要使用经 MSan 插桩的 libc++。但是，我们不提供这些库的 MSan 插桩版本。

## Clang Sanitizer

编译器随附以下 Clang sanitizer，仅用于主机代码：

| Sanitizer | 操作系统支持 |
| ---- | ---- |
| AddressSanitizer | Linux、Windows |
| LeakSanitizer | Linux |
| MemorySanitizer | Linux |
| ThreadSanitizer | Linux |
| UndefinedBehaviorSanitizer | Linux、Windows |

有关每种 sanitizer 的详细信息，请参阅 Clang 文档「Clang documentation」。

# Intel® oneAPI Level Zero

Intel® oneAPI Level Zero（Level Zero）应用程序编程接口（API）的目标是为加速器设备卸载（offload）提供直连硬件（direct-to-metal）接口。其编程接口可针对任何设备需求进行定制，并可加以调整以支持更广泛的语言特性，如函数指针、虚函数、统一内存和 I/O 能力。

大多数应用程序不应需要 Level Zero API 所提供的额外控制。Level Zero API 旨在提供更高级运行时 API 和库所需的显式控制。

尽管 Level Zero API 最初受到 OpenCL™ API 和 Vulkan* 等其他底层 API 的影响，但其设计目标是独立演进。尽管 Level Zero API 最初受 GPU 架构影响，但其设计目标是可跨不同的计算设备架构得到支持。

<!-- ==== PAGE 745 ==== -->


## Intel® oneAPI Level Zero 切换

数据并行 C++（DPC++）只是 oneAPI 项目的众多组件之一。Intel® oneAPI Level Zero（Level Zero）API 提供针对 oneAPI 项目中的设备量身定制的低级直连硬件接口。尽管深受 OpenCL™ API 等其他底层 API 的影响，Level Zero 的设计目标是独立演进。

有关 Level Zero 的更多信息，请参阅 oneAPI 规范（oneAPI Specification）。

### 需要安装的软件包

您必须安装的软件包是 intel-level-zero-gpu 和 level-zero。

### Level Zero 加载器

Level Zero 可跨不同的 oneAPI 计算设备架构得到支持。Level Zero 加载器（loader）可发现系统中的所有 Level Zero 驱动程序。此外，Level Zero 加载器也是 Level Zero 软件开发套件（SDK）：它包含用于构建 Level Zero 程序的 Level Zero 头文件和库。

### Level Zero GPU 驱动程序

该驱动程序是开源的，并定期发布公开版本。它不随 DPC++ 一起提供，必须单独安装。Level Zero 驱动程序和 OpenCL™ 驱动程序包含在同一个软件包中。有关 Level Zero 驱动程序的更多信息，请访问 GitHub。

### DPC++ 后端

SYCL 面向多种设备：CPU 和 GPU。不同的设备可通过不同的低级驱动程序进行操作。统一运行时（Unified Runtime，UR）定义了以统一方式处理不同设备的 API。UR 适配器（adapter）实现了将 UR API 具体转换到低级运行时。创建 Level Zero UR 适配器是为了启用通过 Level Zero 系统支持的设备。

| 场景 | 信息 |
| ---- | ---- |
| SYCL 设备选择 | UR 通过所有可用的 UR 适配器对所有可用设备执行设备发现。如果多个适配器支持同一物理硬件设备（例如 OpenCL™ Gen90 和 Level Zero Gen90），则该设备可被看作多个不同的 SYCL 设备。SYCL 运行时基于设备选择器（device selector）从可用设备中执行设备选择。设备选择器可以是用户定义的，也可以是内置的（例如 gpu_selector）。 |
| 多个 UR 适配器的发现 | 支持发现多个适配器的含义是，同一块 GPU 显卡可被看作在不同 UR 适配器下可用的多个不同 GPU 设备。 |

<!-- ==== PAGE 746 ==== -->


| 场景 | 信息 |
| ---- | ---- |
| 注意 | 必须正确且独立地安装相应的运行时（OpenCL™ 和/或 Level Zero），UR 才能看到它们的设备。SYCL 规范未定义当有多个设备符合条件（例如 is_gpu()）时将使用哪个设备。 |
| 默认优先选择 Level Zero GPU | 默认情况下，如果未采取任何特殊操作且 Level Zero 运行时报告支持已安装的 GPU，则 SYCL 运行时使用已安装的 GPU。对于未采取任何操作来改变默认行为的标准内置设备选择器和自定义设备选择器，情况也是如此。不受 Level Zero 运行时支持的设备（CPU）将继续使用 OpenCL™ 运行。 |
| 如何查看代码在何处运行 | 使用 SYCL_PI_TRACE=1 环境变量可查看代码在何处运行。如果使用了内置设备选择器，它会报告这些选择器所作出的选择。使用 SYCL_PI_TRACE=-1 可启用 UR 的详细跟踪（verbose tracing），并显示 UR 发现过程检测到的所有设备。 |
| 如何查找系统中发现的所有 DPC++ 后端和受支持的设备 | 使用 sycl-ls 实用工具可查找系统中的所有后端。sycl-ls 查询通过后端可用的所有平台和设备，并打印有关 SYCL 设备及其 ID 号的有用信息。当您希望指定特定设备来运行 SYCL 程序时，这些信息很有用。每行都会打印 ONEAPI_DEVICE_SELECTOR 字符串，以显示三条信息：<br>• 后端的名称<br>• device_type（设备类型）<br>• device_id（设备 ID）<br>使用 `$ sycl-ls --verbose` 可获得详细输出，它给出与标准内置设备选择器和其他自定义设备选择器所作出的相同选择。 |

### ONEAPI_DEVICE_SELECTOR

如果未设置其他环境变量，则机器上当前存在的所有平台和设备均可用。默认选择将是这些设备之一，如果可用，通常优先选择 Level Zero GPU 设备。ONEAPI_DEVICE_SELECTOR 可用于限制该设备选择，并将 GPU 子设备（sub-device）或子子设备（sub-sub-device）作为独立设备公开。
<!-- ==== PAGE 747 ==== -->


此环境变量的语法遵循以下 BNF 文法：

```
ONEAPI_DEVICE_SELECTOR = <selector-string>
<selector-string> ::= { <accept-filters> | <discard-filters> | <accept-filters>;<discard-filters> }
<accept-filters> ::= <accept-filter>[;<accept-filter>...]
<discard-filters> ::= <discard-filter>[;<discard-filter>...]
<accept-filter> ::= <term>
<discard-filter> ::= !<term>
<term> ::= <backend>:<devices>
<backend> ::= { * | level_zero | opencl | cuda | hip | esimd_emulator }  // case insensitive
<devices> ::= <device>[,<device>...]
<device> ::= { * | cpu | gpu | <num> | <num>.<num> | <num>.* | *.* | <num>.<num>.<num> | <num>.<num>.* | <num>.*.* | *.*.*  }  // case insensitive
```

文法中的每个项（term）从特定后端选择一组设备。设备名称 cpu 和 gpu 选择该后端中具有相应类型的所有设备。后端的设备也可以通过其数字索引（从零开始）选择，或使用 `*` 选择后端中的所有设备。

点号语法（例如 `<num>.<num>`）可使一个或多个 GPU 子设备作为 SYCL 根设备（root device）公开给应用程序。例如，`1.0` 将第二个设备的第一个子设备公开为 SYCL 根设备。语法 `<num>.*` 将指定设备的所有子设备公开为 SYCL 根设备。语法 `*.*` 将所有 GPU 设备的所有子设备公开为 SYCL 根设备。

一般而言，带有一个或多个星号（`*`）的项匹配具有给定模式的所有后端、设备或子设备。但是，如果该项不匹配任何内容，则会生成警告。例如，`*:gpu` 匹配所有后端中的所有 GPU 设备（忽略没有 GPU 设备的后端），但如果在任何后端中都没有 GPU 设备，则会生成警告。同样，`level_zero:*.*` 匹配 Level Zero 后端中所有可分区 GPU 的所有子设备，但如果没有可分区为子设备的 Level Zero GPU 设备，则会生成警告。

设备索引从零开始，并且仅在单个后端内唯一。因此，`level_zero:0` 是与 `cuda:0` 不同的设备。要查看所有可用设备的索引，请运行 sycl-ls 工具。请注意，不同的后端有时会将同一硬件公开为不同的设备。例如，`level_zero` 和 `opencl` 后端都公开 Intel GPU 设备。

此外，如果选择了子设备（通过数字索引或通配符），则可以指定额外一层的分区。换句话说，可以选择子子设备。与子设备一样，这是通过句点（`.`）和子子设备说明符（通配符符号（`*`）或数字索引）完成的。例如，`ONEAPI_DEVICE_SELECTOR=level_zero:0.*.*` 会将设备 0 划分为子设备，然后将每个子设备再划分为子子设备。孙级子子设备的范围将是最终可供应用程序使用的设备，设备 0 及其子分区都不会出现在该列表中。

最后，文法中的过滤器（filter）可以看作一个项（term）与针对该项所选出的所有设备所执行的动作的结合。该动作可以是接受（accept）动作或丢弃（discard）动作。基于动作类型，过滤器可以是接受过滤器或丢弃过滤器。字符串 `<term>` 表示接受过滤器，字符串 `!<term>` 表示丢弃过滤器。底层项相同，但它们在匹配的设备列表上执行不同的动作。例如，`!opencl:*` 从可用设备列表中丢弃 OpenCL™ 后端的所有设备。丢弃过滤器（如果有）必须全部出现在选择器字符串的末尾。当一个或多个过滤器接受某设备，而一个或多个过滤器丢弃该设备时，后者具有优先权，该设备最终不会提供给用户。这允许用户提供诸如 `*:gpu;!cuda:*` 之类的选择器字符串，该字符串接受除具有 CUDA 后端的设备之外的所有 GPU 设备。

此外，如果此环境变量的值只包含丢弃过滤器，则会隐式地在环境变量中包含一个匹配所有设备（但不匹配子设备和子子设备）的接受过滤器，以允许用户只指定不得提供的设备列表。因此，`!*:cpu` 将接受除 CPU 类型设备之外的所有设备，`opencl:*;!*:cpu` 将接受 OpenCL™ 后端中除属于 OpenCL™ 后端且为 CPU 类型的

<!-- ==== PAGE 748 ==== -->


设备之外的所有设备。即使拒绝过滤器指定的设备已被选择器字符串中先前的过滤器省略，使用该拒绝过滤器也是合法的。这样做没有效果；被拒绝的设备仍被省略。

以下示例进一步说明此环境变量的用法：

| 示例 | 结果 |
| ---- | ---- |
| `ONEAPI_DEVICE_SELECTOR=opencl:*` | 只有 OpenCL™ 设备可用。 |
| `ONEAPI_DEVICE_SELECTOR=level_zero:gpu` | 只有 Level Zero 平台上的 GPU 设备可用。 |
| `ONEAPI_DEVICE_SELECTOR="opencl:gpu;level_zero:gpu"` | Level Zero 和 OpenCL™ 的 GPU 设备均可用。使用分号分隔条目时，很可能需要进行转义（如引号）。 |
| `ONEAPI_DEVICE_SELECTOR=opencl:gpu,cpu` | 只有 OpenCL™ 平台上的 CPU 和 GPU 设备可用。 |
| `ONEAPI_DEVICE_SELECTOR=opencl:0` | 只有 OpenCL™ 后端上索引为 0 的设备可用。 |
| `ONEAPI_DEVICE_SELECTOR=hip:0,2` | 只有 HIP 后端中索引为 0 和 2 的设备可用。 |
| `ONEAPI_DEVICE_SELECTOR=opencl:0.*` | OpenCL™ 后端中索引为 0 的设备的所有子设备都公开为 SYCL 根设备。没有其他设备可用。 |
| `ONEAPI_DEVICE_SELECTOR=opencl:0.2` | 索引为 0 的 OpenCL™ 设备的第三个子设备（按从零开始计数为 2）将是唯一可用的设备。 |
| `ONEAPI_DEVICE_SELECTOR=level_zero:*,*.*` | 以两种不同方式向应用程序公开 Level Zero 设备。每个设备（称为显卡，card）都公开为 SYCL 根设备，每个子设备也公开为 SYCL 根设备。 |
| `ONEAPI_DEVICE_SELECTOR="opencl:*;!opencl:0"` | 除索引为 0 的设备外，所有 OpenCL™ 设备均可用。 |
| `ONEAPI_DEVICE_SELECTOR="!*:cpu"` | 除 CPU 设备外，所有设备均可用。 |

注释：

- backend 参数始终是必需的。如果缺少该参数，将抛出错误。
- 此外，backend 之后必须跟冒号（`:`）和至少一种设备说明符，否则将抛出错误。
- 子设备和子子设备语法尝试按照 `info::partition_property::partition_by_affinity_domain` 和 `info::partition_affinity_domain::next_partitionable` 定义的规则对根设备进行分区。根设备由底层后端确定。
- 使用 Level Zero 后端时，另请参阅 `ZE_FLAT_DEVICE_HIERARCHY` 环境变量的文档，因为它会影响此后端向 SYCL 公开根设备的方式。对于 Intel GPU，可以使用子设备和子子设备语法将片（tile）或计算子系统（CCS）作为 SYCL 根设备公开给 SYCL 应用程序，但具体映射由 `ZE_FLAT_DEVICE_HIERARCHY` 环境变量决定。

<!-- ==== PAGE 749 ==== -->


- 许多 shell 会特殊处理分号（`;`）和感叹号（`!`），因此如果选择字符串包含这些字符，您可能需要将字符串括在引号中。

## Intel® oneAPI Level Zero 后端规范

Intel® oneAPI Level Zero（Level Zero）扩展为 SYCL 引入了 Level Zero 后端。它构建在通过 oneAPI Level Zero 规范启用的 Level Zero 运行时之上。Level Zero 后端旨在在各种受支持的目标上为 SYCL 应用程序提供尽可能最佳的性能。当前支持的目标是从 Gen9 开始的所有 Intel GPU。

此扩展提供一个特性测试宏（feature-test macro），如 SYCL 规范中「特性测试宏」一节所述。任何支持此扩展的实现都必须将宏 `SYCL_EXT_ONEAPI_BACKEND_LEVEL_ZERO` 预定义为下表所列的值之一。应用程序可以测试此宏是否存在，以确定实现是否支持此特性，也可以测试宏的值，以了解实现支持的扩展 API：

| 值 | 描述 |
| ---- | ---- |
| 1 | 初始扩展版本。 |
| 2 | 添加了对 `make_buffer()` API 的支持。 |
| 3 | 在 `backend_input_t<backend::ext_oneapi_level_zero, queue>` 中添加了 `device` 成员。 |
| 4 | 更改了 `queue` 对象的 `backend_input_t` 和 `backend_return_t` 的定义，这会更改 `make_queue` 和 `get_native`（应用于 `queue` 时）的 API。 |
| 5 | 添加了对 `make_image()` API 的支持。 |

> **注意：** 此扩展遵循 SYCL 2020 后端规范。先前用于与 Level Zero 互操作的 API 已标记为弃用，并将在下一个版本中移除。

### 先决条件

您的系统必须安装 Level Zero 加载器和驱动程序，SYCL 运行时才能识别并启用 Level Zero 后端。请访问 Intel® oneAPI DPC++/C++ 编译器系统要求，获取具体说明。

### 用户可见的 Level Zero 后端选择与默认后端

Level Zero 后端通过以下方式添加到 `sycl::backend` 枚举中：

```
enum class backend {
  // ...
  ext_oneapi_level_zero,
  // ...
};
```

以下各节说明选择 Level Zero 后端的不同方式。

#### 通过环境变量

`ONEAPI_DEVICE_SELECTOR` 环境变量将 SYCL 运行时限制为仅使用系统设备中的一部分。在 `ONEAPI_DEVICE_SELECTOR` 中为 backend 使用 `level_zero`，即可选择将 Level Zero 用作 SYCL 后端。有关更多信息，请参阅「环境变量」。

#### 通过编程 API

过滤器选择器（Filter Selector）扩展在 SYCL 提案（SYCL Proposals）的「过滤器选择器」中描述。与 `ONEAPI_DEVICE_SELECTOR` 对整个进程应用过滤的方式类似，此设备选择器可用于选择 Level Zero 后端。

当既不使用环境变量也不使用过滤设备选择器时，实现会为已安装的 Level Zero 运行时支持的 GPU 设备选择 Level Zero 后端。可以使用 `sycl::platform` 的 `get_backend()` 成员函数查询 SYCL 平台的运行后端。
<!-- ==== PAGE 750 ==== -->


### 与 Level Zero API 的互操作性

以下各节描述 SYCL 与 Level Zero 之间可能的各种互操作。要使用本节所述的任何互操作 API，应用程序必须包含以下头文件。必须按所示顺序包含这些头文件：

```
#include "level_zero/ze_api.h"
#include "sycl/ext/oneapi/backend/level_zero.hpp"
```

#### SYCL 对象到 Level Zero 句柄的映射

以下 SYCL 对象封装了相应的 Level Zero 句柄：

| SYCL 类型 | `backend_return_t<backend::ext_oneapi_level_zero, SyclType>` | `backend_input_t<backend::ext_oneapi_level_zero, SyclType>` |
| ---- | ---- | ---- |
| platform | `ze_driver_handle_t` | `ze_driver_handle_t` |
| device | `ze_device_handle_t` | `ze_device_handle_t` |
| context | `ze_context_handle_t` | `struct {`<br>``&nbsp;&nbsp;`ze_context_handle_t NativeHandle;`<br>``&nbsp;&nbsp;`std::vector<device> DeviceList;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}` |
| queue | `ze_command_queue_handle_t` | `struct {`<br>``&nbsp;&nbsp;`ze_command_queue_handle_t NativeHandle;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}`<br>已在 Level Zero 后端规范版本 3 中弃用。 |

<!-- ==== PAGE 751 ==== -->


| SYCL 类型 | `backend_return_t<backend::ext_oneapi_level_zero, SyclType>` | `backend_input_t<backend::ext_oneapi_level_zero, SyclType>` |
| ---- | ---- | ---- |
| queue | `ze_command_queue_handle_t` | `struct {`<br>``&nbsp;&nbsp;`ze_command_queue_handle_t NativeHandle;`<br>``&nbsp;&nbsp;`device Device;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}`<br>自 Level Zero 后端规范版本 3 起支持。 |
| event | `ze_event_handle_t` | `struct {`<br>``&nbsp;&nbsp;`ze_event_handle_t NativeHandle;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}` |
| kernel_bundle | `std::vector<ze_module_handle_t>` | `struct {`<br>``&nbsp;&nbsp;`ze_module_handle_t NativeHandle;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}` |
| kernel | `ze_kernel_handle_t` | `struct {`<br>``&nbsp;&nbsp;`kernel_bundle<bundle_state::executable> KernelBundle;`<br>``&nbsp;&nbsp;`ze_kernel_handle_t NativeHandle;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}` |
| buffer | `void *` | `struct {`<br>``&nbsp;&nbsp;`void *NativeHandle;`<br>``&nbsp;&nbsp;`ext::oneapi::level_zero::ownership Ownership{`<br>``&nbsp;&nbsp;&nbsp;&nbsp;`ext::oneapi::level_zero::ownership::transfer};`<br>`}` |

<!-- ==== PAGE 752 ==== -->


#### 从 SYCL 对象获取原生 Level Zero 句柄

`sycl::get_native<backend::ext_oneapi_level_zero>` 自由函数（free-function）可用于通过原始的原生 Level Zero 句柄获取特定的 SYCL 对象。该函数支持 SYCL platform、device、context、queue、event、kernel_bundle 和 kernel 类。您可以使用在 `sycl::` 命名空间中定义的自由函数来代替成员函数：

```
template <backend BackendName, class SyclObjectT>
auto get_native(const SyclObjectT &Obj)
    -> backend_return_t<BackendName, SyclObjectT>
```

该函数支持 SYCL platform、device、context、queue、event、kernel_bundle 和 kernel 类。

`get_native(queue)` 函数根据输入参数 queue 的创建方式返回 `ze_command_queue_handle_t` 或 `ze_command_list_handle_t`。使用 SYCL 队列构造函数创建的队列，对使用命令队列（command queue）还是命令列表（command list）有默认设置。该默认设置及其更改方式记录在环境变量 `SYCL_PI_LEVEL_ZERO_USE_IMMEDIATE_COMMANDLISTS` 的描述中。使用 `make_queue()` 创建的队列根据 `make_queue` 的输入参数使用命令列表或命令队列，不受 SYCL 队列默认设置或环境变量的影响。

`sycl::get_native<backend::ext_oneapi_level_zero>` 自由函数不支持 SYCL buffer 类。可以使用 `interop_handle` 类获取与缓冲区关联的原生后端对象，如 SYCL 规范中「interop_handle 类」一节所述。指针由 `interop_handle` 类的 `get_native_mem<backend::ext_oneapi_level_zero>` 方法返回，该指针是调用 `zeMemAllocShared()`、`zeMemAllocDevice()` 或 `zeMemAllocHost()` 返回的值，无法直接从主机访问。您可能需要将数据复制到主机才能访问这些数据。您可以使用 `zeMemGetAllocProperties` 返回的 `ze_memory_allocation_properties_t` 结构体的 `type` 数据成员来获取分配类型的信息。

```
Queue.submit([&](handler &CGH) {
    auto BufferAcc = Buffer.get_access<access::mode::write>(CGH);
    CGH.host_task([=](const interop_handle &IH) {
        void *DevicePtr =
            IH.get_native_mem<backend::ext_oneapi_level_zero>(BufferAcc);
        ze_memory_allocation_properties_t MemAllocProperties{};
        ze_result_t Res = zeMemGetAllocProperties(
            ZeContext, DevicePtr, &MemAllocProperties, nullptr);
        ze_memory_type_t ZeMemType = MemAllocProperties.type;
    });
 }).wait();
```

#### 从 Level Zero 句柄构造 SYCL 对象

以下在 `sycl` 命名空间中定义的自由函数针对 Level Zero 后端进行了特化，允许应用程序创建封装相应 Level Zero 对象的 SYCL 对象，具体函数见下表。

| Level Zero 互操作函数 | 描述 |
| ---- | ---- |
| `make_platform<backend::ext_oneapi_level_zero>(const backend_input_t<backend::ext_oneapi_level_zero, platform> &)` | 从 Level Zero `ze_driver_handle_t` 构造 SYCL platform 实例。SYCL 执行环境包含固定数量的平台，可通过 `sycl::platform::get_platforms()` 计数。调用此函数不会创建新平台，而只是创建一个 `sycl::platform` 对象，该对象是该枚举中某个平台的副本。 |

<!-- ==== PAGE 753 ==== -->


| Level Zero 互操作函数 | 描述 |
| ---- | ---- |
| `make_device<backend::ext_oneapi_level_zero>(const backend_input_t<backend::ext_oneapi_level_zero, device> &)` | 从 Level Zero `ze_device_handle_t` 构造 SYCL device 实例。Level Zero 后端的 SYCL 执行环境包含固定数量的设备（可通过 `sycl::device::get_devices()` 计数）和固定数量的子设备（可通过 `sycl::device::create_sub_devices(...)` 计数）。调用此函数不会创建新设备，而只是创建一个 `sycl::device` 对象，该对象是那些枚举中某个设备的副本。 |
| `make_context<backend::ext_oneapi_level_zero>(const backend_input_t<backend::ext_oneapi_level_zero, context> &)` | 从 Level Zero `ze_context_handle_t` 构造 SYCL context 实例。该上下文是针对 `DeviceList` 结构体成员中传入的设备创建的。必须至少提供一个设备，且所有设备必须来自同一 SYCL 平台和同一 Level Zero 驱动程序。输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。有关详细信息，请参阅「Level Zero 句柄所有权与线程安全」一节。 |
| `make_queue<backend::ext_oneapi_level_zero>(const backend_input_t<backend::ext_oneapi_level_zero, queue> &, const context &Context)` | 从 Level Zero `ze_command_queue_handle_t` 构造 SYCL queue 实例。`Context` 参数必须是封装 Level Zero 上下文的有效 SYCL 上下文。输入结构体成员 `Device` 指定要在其上创建队列的设备，且必须位于 `Context` 中。输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。有关详细信息，请参阅「Level Zero 句柄所有权与线程安全」。<br>如果将已弃用的 `backend_input_t<backend::ext_oneapi_level_zero, queue>` 变体传给 `make_queue`，则队列将附加到 `Context` 中的第一个设备。<br>从本规范版本 4 开始，可以通过传入 Level Zero `ze_command_queue_handle_t` 或 Level Zero `ze_command_list_handle_t` 来调用 `make_queue()`。由 Level Zero 立即命令列表（immediate command list，`ze_command_list_handle_t`）创建的队列通常比由标准 Level Zero `ze_command_queue_handle_t` 创建的队列性能更好。有关这些原生句柄的更多详细信息，请参阅 Level Zero 文档。同样从版本 4 开始，`make_queue()` 函数接受 `Properties` 成员变量。它可以包含 SYCL 队列构造函数接受的任何 SYCL 属性，但 `compute_index` 属性除外，该属性内置于命令队列或命令列表中。 |

<!-- ==== PAGE 754 ==== -->


| Level Zero 互操作函数 | 描述 |
| ---- | ---- |
| `make_event<backend::ext_oneapi_level_zero>(const backend_input_t<backend::ext_oneapi_level_zero, event> &, const context &Context)` | 从 Level Zero `ze_event_handle_t` 构造 SYCL event 实例。`Context` 参数必须是封装 Level Zero 上下文的有效 SYCL 上下文。Level Zero 事件应从同一上下文中创建的事件池（event pool）分配。输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。有关详细信息，请参阅「Level Zero 句柄所有权与线程安全」。 |
| `make_kernel_bundle<backend::ext_oneapi_level_zero, bundle_state::executable>(const backend_input_t<backend::ext_oneapi_level_zero, kernel_bundle<bundle_state::executable>> &, const context &Context)` | 从 Level Zero `ze_module_handle_t` 构造 SYCL kernel_bundle 实例。`Context` 参数必须是封装 Level Zero 上下文的有效 SYCL 上下文，且 Level Zero 模块必须是在同一上下文中创建的。Level Zero 模块必须完全链接（不能需要通过 `zeModuleDynamicLink` 进一步链接）。SYCL kernel_bundle 在 executable（可执行）状态下创建。输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。有关详细信息，请参阅「Level Zero 句柄所有权与线程安全」。如果行为是转移（transfer），运行时将销毁输入的 Level Zero 模块，并且在调用此互操作 kernel_bundle 的析构函数时，应用程序不得持有指向底层 `ze_module_handle_t` 的未完成 `ze_kernel_handle_t` 句柄。 |

<!-- ==== PAGE 755 ==== -->


| Level Zero 互操作函数 | 描述 |
| ---- | ---- |
| `make_kernel<backend::ext_oneapi_level_zero>(const backend_input_t<backend::ext_oneapi_level_zero, kernel> &, const context &Context)` | 从 Level Zero `ze_kernel_handle_t` 构造 SYCL kernel 实例。输入结构体 `KernelBundle` 指定与创建该内核所依据的 Level Zero 模块相对应的 kernel_bundle。`KernelBundle` 中必须恰好有一个 Level Zero 模块。`Context` 参数必须是封装 Level Zero 上下文的有效 SYCL 上下文，且 Level Zero 模块必须是在同一上下文中创建的。输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。有关详细信息，请参阅「Level Zero 句柄所有权与线程安全」。如果行为是转移，运行时将销毁输入的 Level Zero 内核。 |
| `template <backend Backend, typename T, int Dimensions = 1, typename AllocatorT = buffer_allocator<std::remove_const_t<T>>> buffer<T, Dimensions, AllocatorT> make_buffer(const backend_input_t<Backend, buffer<T, Dimensions, AllocatorT>> &, const context &Context)` | 此 API 自 Level Zero 后端规范修订版 2 起可用。<br>从指向 Level Zero 内存分配的指针构造 SYCL buffer 实例。该指针必须是先前调用 `zeMemAllocShared()`、`zeMemAllocDevice()` 或 `zeMemAllocHost()` 返回的值。输入的 SYCL 上下文 `Context` 必须与单个设备关联，并且该设备要与先前分配时使用的设备一致。`Context` 参数必须是封装 Level Zero 上下文的有效 SYCL 上下文，且 Level Zero 内存必须是在同一上下文中分配的。创建的 SYCL 缓冲区不仅可以在提供的输入上下文中访问，还可以在其他上下文中访问。输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。有关详细信息，请参阅「Level Zero 句柄所有权与线程安全」。如果行为是转移，运行时将释放输入的 Level Zero 内存分配。使用此 API 创建的缓冲区的同步规则在「互操作缓冲区同步规则」中描述。 |
| `template <backend Backend, typename T, int Dimensions = 1, typename AllocatorT = buffer_allocator<std::remove_const_t<T>>> buffer<T, Dimensions, AllocatorT> make_buffer(const backend_input_t<Backend, buffer<T, Dimensions, AllocatorT>> &, const context &Context, event AvailableEvent)` | 此 API 自 Level Zero 后端规范修订版 2 起可用。<br>从指向 Level Zero 内存分配的指针构造 SYCL buffer 实例。语义和限制请参阅上面的 `make_buffer` 描述。额外的 `AvailableEvent` 参数必须是有效的 SYCL 事件。正在构造的 SYCL buffer 类模板实例必须等待 SYCL event 参数发出信号，表明内存原生句柄已可以使用。 |

<!-- ==== PAGE 756 ==== -->


| Level Zero 互操作函数 | 描述 |
| ---- | ---- |
| `template<backend Backend, int Dimensions = 1, typename AllocrT = sycl::image_allocator> image<Dimensions, AllocrT> make_image(const backend_input_t<Backend, image<Dimensions, AllocrT>> &backendObject, const context &targetContext)` | 此 API 自 Level Zero 后端规范修订版 5 起可用。<br>从 `ze_image_handle_t` 构造 SYCL image 实例。由于 Level Zero 无法从图像获取图像信息，因此必须提供该信息。`backend_input_t` 是一种结构体类型：<br>``struct {``<br>``&nbsp;&nbsp;``ze_image_handle_t ZeImageHandle;``<br>``&nbsp;&nbsp;``sycl::image_channel_order ChanOrder;``<br>``&nbsp;&nbsp;``sycl::image_channel_type ChanType;``<br>``&nbsp;&nbsp;``sycl::range<Dimensions> Range;``<br>``&nbsp;&nbsp;``ext::oneapi::level_zero::ownership Ownership{``<br>``&nbsp;&nbsp;&nbsp;&nbsp;``ext::oneapi::level_zero::ownership::transfer};``<br>``};``<br>其中 Range 对于 1D、2D 和 3D 图像应分别按 (width)、(width, height) 或 (width, height, depth) 排序，这些值应与最初用于创建 `ze_image_handle_t` 的 `ze_image_desc` 中使用的尺寸一致。请注意，此处支持的 SYCL 1.2.1 图像的 range 项顺序为（width 在前，depth 在后）。但未来的类（如 `sampled_image` 和 `unsampled_image`）可能采用不同的顺序。示例：<br>``ze_image_handle_t ZeHImage;``<br>``// ... user provided LevelZero ZeHImage image handle gotten somehow (possibly zeImageCreate)``<br>``// the informational data that matches ZeHImage``<br>``sycl::image_channel_order ChanOrder = sycl::image_channel_order::rgba;``<br>``sycl::image_channel_type ChanType = sycl::image_channel_type::unsigned_int8;``<br>``size_t width = 4;``<br>``size_t height = 2;``<br>``sycl::range<2> ImgRange_2D(width, height);``<br>``constexpr sycl::backend BE = sycl::backend::ext_oneapi_level_zero;``<br>``sycl::backend_input_t<BE, sycl::image<2>> ImageInteropInput{ ZeHImage, ChanOrder, ChanType, ImgRange_2D, sycl::ext::oneapi::level_zero::ownership::transfer };``<br>``sycl::image<2> Image_2D = sycl::make_image<BE, 2>(ImageInteropInput, Context);``<br>该图像只能在其创建的单个设备上使用。此限制将来可能会放宽。`Context` 参数必须是封装 Level Zero 上下文的有效 SYCL 上下文，且 Level Zero 图像必须是在同一上下文中创建的。创建的 SYCL 图像只能从提交到使用此同一上下文的队列的内核中访问。<br>输入结构体成员 `Ownership` 指定 SYCL 运行时是否应取得传入原生句柄的所有权。默认行为是将所有权转移给 SYCL 运行时。如果行为是转移（transfer），SYCL 运行时将释放输入的 Level Zero 内存分配，即当 `~image` 析构函数触发时内存将被释放。使用 transfer 时，`~image` 析构函数可能无需阻塞。如果行为是保留（keep），则 `~image` 析构函数不会释放内存，并且 `~image` 析构函数会阻塞，直到图像上的所有队列工作完成。使用 keep 时，调用方负责以适当方式释放内存。 |
<!-- ==== PAGE 757 ==== -->


| Level Zero 互操作函数 | 描述 |
| ---- | ---- |
| `template<backend Backend, int Dimensions = 1, typename AllocrT = sycl::image_allocator> image<Dimensions, AllocrT> make_image(const backend_input_t<Backend, image<Dimensions, AllocrT>> &backendObject, const context &targetContext, event availableEvent)` | 此 API 自 Level Zero 后端规范修订版 5 起可用。<br>从指向 Level Zero 内存分配的指针构造 SYCL image 实例。语义和限制请参阅上面的 `make_image` 描述。额外的 `AvailableEvent` 参数必须是有效的 SYCL 事件。正在构造的 SYCL image 类模板实例必须等待 SYCL event 参数发出信号，表明内存原生句柄已可以使用。 |

#### Level Zero 句柄所有权与线程安全

Level Zero 运行时不对其对象进行引用计数，因此严格遵守这些 Level Zero 句柄管理实践至关重要。默认情况下，所有权转移给 SYCL 运行时，但某些互操作 API 支持覆盖此行为并在应用程序中保留所有权。使用此枚举显式指定所有权：

```
namespace sycl {
namespace ext {
namespace oneapi {
namespace level_zero {
enum class ownership { transfer, keep };
} // namespace level_zero
```
<!-- ==== PAGE 758 ==== -->

```
} // namespace oneapi
} // namespace ext
} // namespace sycl
```

- **SYCL 运行时取得所有权（默认）：** 每当应用程序使用某个 `make_*` 函数从相应的 Level Zero 句柄创建 SYCL 对象时，如果未显式指定 `ownership::keep`，SYCL 运行时将取得该 Level Zero 句柄的所有权。在 SYCL 对象的最后一个主机副本被销毁后，应用程序不得再使用该 Level Zero 句柄。应用程序不得销毁该 Level Zero 句柄。有关更多信息，请参阅「SYCL 通用引用语义」一节。
- **应用程序保留所有权（显式）：** 如果使用互操作 API 通过 `ownership::keep` 显式要求在应用程序中保留原生句柄所有权来创建 SYCL 对象，则 SYCL 运行时不会取得所有权，也不会在 SYCL 对象销毁时销毁该 Level Zero 句柄。应用程序负责在不再需要时销毁原生句柄，但不得在 SYCL 对象的最后一个主机副本被销毁之前销毁句柄（如核心 SYCL 规范中「SYCL 通用引用语义」所述）。
- **获取原生句柄不会改变所有权：** 应用程序可以对 SYCL 对象调用 `get_native<backend::ext_oneapi_level_zero>` 自由函数以获取底层 Level Zero 句柄。这样做不会改变 Level Zero 句柄的所有权。除非该 SYCL 对象是由应用程序以 `ownership::keep` 创建的，否则在 SYCL 对象的最后一个主机副本被销毁后，应用程序不得再使用此句柄（如核心 SYCL 规范中「SYCL 通用引用语义」所述）。
- **多线程环境注意事项：** Level Zero API 不是线程安全的。应用程序必须确保 Level Zero 句柄不会同时被不同线程使用。SYCL 运行时取得 Level Zero 句柄的所有权，不应再尝试直接使用这些句柄。

#### 互操作缓冲区同步规则

使用此互操作 API 构造的 SYCL 缓冲区在其整个生命周期内使用 Level Zero 内存分配。在 SYCL 缓冲区的生命周期内，Level Zero 内存分配的内容是未指定的。如果应用程序在 SYCL 缓冲区的生命周期内修改该 Level Zero 内存分配的内容，则行为未定义。SYCL 缓冲区的初始内容将是构造 SYCL 缓冲区时 Level Zero 内存分配的初始内容。

SYCL 缓冲区析构函数的行为取决于 `Ownership` 标志。与其他 SYCL 缓冲区一样，只有在缓冲区的最后一个引用计数被释放时才会触发此行为，如 SYCL 规范中「缓冲区同步规则」一节所述。

- 如果所有权是保留（keep）（应用程序保留 Level Zero 内存分配的所有权），则 SYCL 缓冲区析构函数将阻塞，直到缓冲区上的所有队列工作完成。缓冲区的内容不会复制回 Level Zero 内存分配。
- 如果所有权是转移（transfer）（SYCL 运行时拥有 Level Zero 内存分配的所有权），则即使缓冲区上的工作尚未完成，SYCL 缓冲区析构函数也无需阻塞。当 Level Zero 内存分配在队列中不再使用时，SYCL 运行时将异步释放它。

### Level Zero 附加功能

#### 设备信息描述符
<!-- ==== PAGE 759 ==== -->


Level Zero 后端提供以下设备信息描述符，应用程序可使用它们查询有关 Level Zero 设备的信息。应用程序通过 `device::get_backend_info<>()` 成员函数使用这些查询，如下例所示，该示例演示了 `free_memory` 查询：

```
sycl::queue Queue;
auto Device = Queue.get_device();
size_t freeMemory =
  Device.get_backend_info<sycl::ext::oneapi::level_zero::info::device::free_memory>();
```

本规范新增了描述符，如下面的表格和示例所述。

| 描述符 | 描述 |
| ---- | ---- |
| `sycl::ext::oneapi::level_zero::info::device::free_memory` | 返回设备的空闲内存字节数。 |

```
namespace sycl{
namespace ext {
namespace oneapi {
namespace level_zero {
namespace info {
namespace device {
struct free_memory {
    using return_type = size_t;
};
} // namespace device;
} // namespace info
} // namespace level_zero
} // namespace oneapi
} // namespace ext
} // namespace sycl
```

## 使用 Intel® oneAPI Level Zero 后端进行编程

此页介绍使用 Intel® oneAPI Level Zero（Level Zero）后端进行多显卡和多片（multi-tile）编程的受支持场景。

### 设备发现

#### 扩展

`ZE_FLAT_DEVICE_HIERARCHY` 影响 driver/l0 公开 GPU 设备的方式。`ZE_FLAT_DEVICE_HIERARCHY` 允许的值为 FLAT、COMPOSITE 或 COMBINED。`ONEAPI_DEVICE_SELECTOR` 查询 driver/l0 公开的设备，然后选择如何对它们排序和过滤。

#### 根设备

在此编程模型中，Intel GPU 表示为 SYCL GPU 设备，即根设备（root device）。您可以使用 sycl-ls 工具找到根设备。例如：

```
sycl-ls
```

示例输出：

```
[opencl:gpu:0] Intel(R) OpenCL HD Graphics, Intel(R) UHD Graphics 630 [0x3e92] 3.0 [21.49.21786]
[opencl:cpu:1] Intel(R) OpenCL, Intel(R) Core(TM) i7-8700K CPU @ 3.70GHz 2.1 [2020.11.11.0.03_160000]
```
<!-- ==== PAGE 760 ==== -->

```
[ext_oneapi_level_zero:gpu:0] Intel(R) Level-Zero, Intel(R) UHD Graphics 630 [0x3e92] 1.2 [1.2.21786]
[host:host:0] SYCL host platform, SYCL host device 1.2 [1.2]
```

sycl-ls 显示 SYCL 运行时可见的所有 SYCL 后端的设备和平台。

上一个示例显示了 CPU（由 OpenCL™ 后端管理）和两个与单个物理 GPU 对应的 GPU（由 OpenCL™ 或 Level Zero 后端管理）。您有两个选项可以过滤可见的根设备：

**选项一**

使用环境变量 `ONEAPI_DEVICE_SELECTOR`，该变量在「环境变量」中描述。例如：

```
ONEAPI_DEVICE_SELECTOR=ext_oneapi_level_zero sycl-ls
```

示例输出：

```
[ext_oneapi_level_zero:gpu:0] Intel(R) Level-Zero, Intel(R) UHD Graphics 630 [0x3e92] 1.2 [1.2.21786]
```

**选项二**

使用类似的 API，如「过滤器选择器」中所述，例如 `filter_selector("ext_oneapi_level_zero")` 只能看到由 Level Zero 操作的设备。

如果系统中有多个 GPU，它们会被看作多个根设备。在 Linux 上，您会看到同一 SYCL 平台的多个 SYCL 根设备。在 Windows 上，您会看到多个不同 SYCL 平台的根设备。

您可以使用 `CreateMultipleRootDevices=N NEOReadDebugKeys=1` 环境变量来模拟多块 GPU 显卡。例如：

```
CreateMultipleRootDevices=2 NEOReadDebugKeys=1 ONEAPI_DEVICE_SELECTOR=ext_oneapi_level_zero sycl-ls
```

示例输出：

```
[ext_oneapi_level_zero:gpu:0] Intel(R) Level-Zero, Intel(R) UHD Graphics 630 [0x3e92] 1.2 [1.2.21786]
[ext_oneapi_level_zero:gpu:1] Intel(R) Level-Zero, Intel(R) UHD Graphics 630 [0x3e92] 1.2 [1.2.21786]
```

> **注意：** `CreateMultipleRootDevices` 是实验性的，未经验证，仅用于调试/实验目的。

#### 子设备

某些 Intel GPU 硬件由多个片（tile）组成，其中根设备可以划分为与物理片对应的子设备。例如：

```
try {
  vector<device> SubDevices = RootDevice.create_sub_devices<
  sycl::info::partition_property::partition_by_affinity_domain>(
  sycl::info::partition_affinity_domain::next_partitionable);
}
```

每次调用 `create_sub_devices` 都会按固定顺序返回相同的子设备。使用 `ZE_AFFINITY_MASK` 环境变量可控制 Level Zero 驱动程序公开哪些子设备。

`partition_by_affinity_domain` 是 Intel GPU 支持的唯一种类的分区。`next_partitionable` 和 `numa` 属性是仅有的受支持分区属性。

可以使用 `CreateMultipleSubDevices=N NEOReadDebugKeys=1` 环境变量来模拟 GPU 的多个片。

> **注意：** `CreateMultipleSubDevices` 是实验性的，未经验证，仅用于调试/实验目的。

<!-- ==== PAGE 761 ==== -->


### 上下文

上下文用于资源隔离和共享。SYCL 上下文可以由一个或多个设备组成。单个上下文中可以同时包含根设备和子设备，但它们必须来自同一 SYCL 平台。针对具有多个设备的上下文创建的 SYCL kernel_bundle 会针对上下文中的每个根设备构建。对于由同一根设备的多个子设备组成的上下文，只需要一次构建（针对该根设备）。

### 内存

#### 统一共享内存（USM）

您有多种分配内存的方式：

- **malloc_device：**
  - 分配只能由指定设备访问，上下文中的其他设备或主机无法访问。
  - 数据始终驻留在设备上，是内核执行可获得的最快方式。
  - 将数据传输到主机或上下文中的其他设备需要显式拷贝（explicit copy）。
- **malloc_host：**
  - 分配可由主机和上下文中的任何其他设备访问。
  - 数据始终驻留在主机上，设备通过外设组件互连（Peripheral Component Interconnect，PCI）访问。
  - 与主机或设备同步数据无需显式拷贝。
- **malloc_shared：**
  - 分配只能由主机和指定设备访问。
  - 数据可以在主机和设备之间迁移（由 Level Zero 驱动程序操作）以获得更快的访问。
  - 主机与设备之间的同步无需显式拷贝，但上下文中的其他设备需要显式拷贝。

针对根设备分配的内存可被其所有子设备（片）访问。如果您在使用包含同一根设备多个子设备的上下文，则可以对该根设备使用 `malloc_device`，而不必使用较慢的 `malloc_host`。如果使用 `malloc_device`，则需要显式拷贝到主机才能查看位于设备上的数据。

#### 缓冲区

针对上下文创建的 SYCL 缓冲区在底层映射到 Level Zero USM 分配。映射细节如下：

- 在集成设备（integrated device）上的分配在主机上进行，主机和设备无需拷贝即可访问。
- 对于包含同一根设备子设备（可能包括根设备本身）的上下文，其内存缓冲区在该根设备上分配。上下文中的所有设备都可以访问它们。与主机的同步由 SYCL 运行时执行，必要时通过 map/unmap 执行隐式拷贝。
- 对于包含来自不同根设备的设备的上下文，其内存缓冲区在主机上分配（并且所有设备均可访问）。

<!-- ==== PAGE 762 ==== -->


### 队列

SYCL 队列始终附加到可能的多设备上下文中的单个设备。以下示例场景按性能从高到低排列：

**场景一**

上下文中只有一个子设备，队列附加到该子设备（片）：

- 执行/可见性仅限于单个子设备。
- 这提供了每个片的最佳性能。

例如：

```
try {
  vector<device> SubDevices = ...;
  for (auto &D : SubDevices) {
    // Each queue is in its own context, no data sharing across them.
    auto Q = queue(D);
    Q.submit([&](handler& cgh) {...});
  }
}
```

**场景二**

上下文包含同一根设备的多个子设备（多片）：

- 队列附加到子设备，实现显式扩展（explicit scaling）。
- 为获得更好的性能，不应将根设备传入此上下文。

例如：

```
try {
  vector<device> SubDevices = ...;
  auto C = context(SubDevices);
  for (auto &D : SubDevices) {
    // All queues share the same context, data can be shared across queues.
    auto Q = queue(C, D);
    Q.submit([&](handler& cgh) {...});
  }
}
```

**场景三**

上下文中只有一个根设备，队列附加到该根设备：

- 工作通过驱动程序的隐式扩展（implicit scaling）自动分布到所有子设备/片。
- 这是启用多片硬件的最简单方式，但无法定位到特定片。

例如：

```
try {
  // The queue is attached to the root-device, driver distributes to sub-devices, if any.
  auto D = device(gpu_selector{});
  auto Q = queue(D);
  Q.submit([&](handler& cgh) {...});
}
```

**场景四**

上下文包含多个根设备（多显卡）：

- 约束最少的上下文，队列附加到不同的根设备。
- 提供最多的共享可能性，但代价是通过主机内存访问较慢或需要显式拷贝。
