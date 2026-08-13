<!-- ==== PAGE 738 ==== -->


消毒器（Sanitizers）

**CUDA API（SDK11.4）**

| CUDA API（SDK11.4） | 功能 | 子功能 |
| ---- | ---- | ---- |
| j1 | 数学函数 | 双精度数学函数 |
| jn | 数学函数 | 双精度数学函数 |
| y0 | 数学函数 | 双精度数学函数 |
| y1 | 数学函数 | 双精度数学函数 |
| yn | 数学函数 | 双精度数学函数 |
| cyl_bessel_i0f | 数学函数 | 单精度数学函数 |
| cyl_bessel_i1f | 数学函数 | 单精度数学函数 |
| j0f | 数学函数 | 单精度数学函数 |
| j1f | 数学函数 | 单精度数学函数 |
| jnf | 数学函数 | 单精度数学函数 |
| y0f | 数学函数 | 单精度数学函数 |
| y1f | 数学函数 | 单精度数学函数 |
| ynf | 数学函数 | 单精度数学函数 |
| h2rcp | 数学函数 | Half2 数学函数 |
| __ldcs | 数学函数 | 半精度转换与数据移动 |
| __ldcg | 数学函数 | 半精度转换与数据移动 |
| __ldca | 数学函数 | 半精度转换与数据移动 |
| __bfloat16_as_ushort | 数学函数 | Bfloat162 比较函数 |
| __double2half | 数学函数 | 半精度转换与数据移动 |

# 编译器消毒器（Compiler Sanitizers）

编译器 sanitizer 为您提供检测 bug 和/或错误的工具，包括缓冲区溢出、访问悬空指针、使用未初始化内存以及其他类型的未定义行为。编译器 sanitizer 可与 OpenMP* 和 SYCL* 配合使用。

<!-- ==== PAGE 739 ==== -->


## 系统要求（System Requirements）

- 平台支持：在 Linux* 上支持 CPU 设备和 Ponte Vecchio GPU。
- GPU 配置：此功能支持一张 Ponte Vecchio GPU 卡。对于 Intel® oneAPI Level Zero（Level Zero）运行时，请使用 ZE_AFFINITY_MASK=0 环境变量进行此配置。

## 限制（Limitations）

编译器 sanitizer 具有以下限制：

- 内核（kernel）执行是串行的。当启用设备端 ASan 时，并发执行会被强制转换为串行执行。
- 设备端 ASan 可能会导致私有内存使用量增加，从而降低内核可支持的最大工作组大小。在这种情况下，您可能会遇到 UR_RESULT_ERROR_INVALID_WORK_GROUP_SIZE 错误消息。要解决此问题，您需要减小 SYCL 本地工作组大小或 OpenMP 覆盖管理协议（OMP）团队。
- GPU 上的大量工作组可能会导致设备端 ASan 跳过对私有/本地内存的越界检查，以及设备端 MSan 跳过对私有/本地内存的未初始化使用检查。
- OpenMP（C/C++）仅支持在 GPU 设备上执行。

## 设备端编译器消毒器（Device-Side Compiler Sanitizers）

### 设备端 AddressSanitizer（Device-Side AddressSanitizer）

设备端 AddressSanitizer（ASan）为 OpenMP 和 SYCL* 设备代码支持下表中的错误检查。

| 功能 | OpenMP C/C++ | SYCL |
| ---- | ---- | ---- |
| bad-context | 不适用 | 支持 |
| bad-free | 不适用 | 支持 |
| double-free | 不适用 | 支持 |
| invalid argument | 支持 | 支持 |
| kernel filter | 不支持 | 支持 |
| memory leak | 支持 | 支持 |
| memory overhead statistics | 支持 | 支持 |
| misaligned access | 支持 | 支持 |
| multiple error reports | 支持 | 支持 |
| nullpointer access | 支持 | 支持 |
| out-of-bounds on device global | 支持 | 支持 |
| out-of-bounds on global unified shared memory (USM) | 支持 | 支持 |
| out-of-bounds on local | 支持 | 支持 |
| out-of-bounds on memory buffer | 不适用 | 支持 |
| out-of-bounds on private | 支持 | 支持 |

<!-- ==== PAGE 740 ==== -->


| use-after-free | 支持 | 支持 |

**OpenMP**

编译您的 OpenMP C/C++ 应用程序，并在启用 ASan 的情况下执行（仅支持在 GPU 上执行），例如：

```
icpx -fiopenmp -fopenmp-targets=spir64 -Xarch_device -fsanitize=address -g -O2 -o demo demo.cpp
```

在 GPU 上运行：

```
export LIBOMPTARGET_PLUGIN=unified_runtime
export UR_ENABLE_LAYERS=UR_LAYER_ASAN
export ZE_AFFINITY_MASK=0
./demo
```

注意：为在 GPU 设备上进行 OpenMP 卸载（offload）而设置 ONEAPI_DEVICE_SELECTOR=level_zero:gpu 环境变量将导致错误。

**SYCL**

启用 ASan 编译 SYCL 示例：

```
icpx -fsycl -Xarch_device -fsanitize=address -g -O2 -o demo demo.cpp
```

在 CPU 上运行：

```
export ONEAPI_DEVICE_SELECTOR=opencl:cpu
./demo
```

在 GPU 上运行：

```
export ONEAPI_DEVICE_SELECTOR=level_zero:gpu
export ZE_AFFINITY_MASK=0
./demo
```

**编译器选项（Compiler Flags）**

| 选项 | 默认值 | 说明 |
| ---- | ---- | ---- |
| -mllvm -asan-spir-locals=0 \| 1 | 1 | 启用对本地内存的 ASan 检测。将该值设置为 0 可禁用此检查。请使用运行时选项：detect_locals。 |
| -mllvm -asan-spir-privates=0 \| 1 | 1 | 启用对私有内存的 ASan 检测。将该值设置为 0 可禁用此检查。请使用运行时选项：detect_privates。 |

**运行时选项（Runtime Flags）**

可以通过 UR_LAYER_ASAN_OPTIONS 环境变量将运行时选项传递给设备端 ASan，如下例所示：

```
UR_LAYER_ASAN_OPTIONS=redzone:32 ./demo
UR_LAYER_ASAN_OPTIONS="quarantine_size_mb:0; print_stats:1" ./demo
```

<!-- ==== PAGE 741 ==== -->


| 选项 | 默认值 | 说明 |
| ---- | ---- | ---- |
| detect_kernel_arguments | true | 启用运行时支持以检测无效的内核参数，例如使用来自不同上下文或设备的指针。 |
| detect_leaks | true | 启用内存泄漏检测。 |
| detect_locals | true | 启用运行时支持以检测本地内存（如共享本地内存（SLM））上的越界错误。 |
| detect_privates | true | 启用运行时支持以检测私有内存上的越界错误。 |
| halt_on_error | true | 在打印第一条错误报告后使程序崩溃。此选项仅在您的代码使用 -fsanitize-recover=address 编译选项编译时有效。 |
| print_stats | false | 在打印错误消息后打印内存开销统计信息。 |
| quarantine_size_mb | 0 | 用于检测释放后使用（use-after-free）错误的隔离区（quarantine）大小（以 MB 为单位）。较小的值可能会减少内存使用量，但会增加漏报的可能性。默认值为 0，表示 sanitizer 在继续检测释放后使用错误的同时，不采用隔离区来最小化漏报，从而降低内存开销。 |
| redzone | 16 | USM 堆对象周围红区（redzone）的最小大小（以字节为单位）。要求：redzone >= 16，且为 2 的幂。 |

注意：较大的红区大小可能有助于捕获偏移量较大的越界错误，但可能会耗尽您的设备内存。

<!-- ==== PAGE 742 ==== -->


### 设备端 MemorySanitizer（Device-Side MemorySanitizer）

设备端 MemorySanitizer（MSan）是 LLVM 中用于检测 C/C++ 代码中未初始化内存使用（UUM）的工具，从 2025.1 版本开始支持 OpenMP 和 SYCL 设备代码。要为此设备代码激活此功能，请在编译源代码时使用 -Xarch_device -fsanitize=memory 选项。此 SYCL 加速器扩展提供了设备端 MSan，专注于设备 USM 以解决常见用例。

2025.2 版本扩展了对本地和私有内存检查的支持。您可以通过配置以下编译器选项来启用此功能。

注意：本地和私有内存检查将增加运行时开销。

**OpenMP**

在启用 MSan 的情况下编译并运行 OpenMP C/C++ 代码：

1. 启用设备端 MSan 编译您的 OpenMP C/C++ 示例：

```
icpx -fiopenmp -fopenmp-targets=spir64 -Xarch_device -fsanitize=memory -g -o demo demo.cpp
```

2. 在 GPU 上运行您的示例：

```
export LIBOMPTARGET_PLUGIN=unified_runtime
export UR_ENABLE_LAYERS=UR_LAYER_MSAN
export ZE_AFFINITY_MASK=0
./demo
```

注意：为在 GPU 设备上进行 OpenMP 卸载（offload）而设置 ONEAPI_DEVICE_SELECTOR=level_zero:gpu 环境变量将导致错误。

**SYCL**

在启用 MSan 的情况下编译并运行 SYCL 代码：

1. 启用设备端 MSan 编译您的 SYCL 示例：

```
icpx -fsycl -Xarch_device -fsanitize=memory -g -o demo demo.cpp
```

2. 在 GPU 上运行您的示例：

```
export ZE_AFFINITY_MASK=0
export ONEAPI_DEVICE_SELECTOR=level_zero:gpu
./demo
```

3. 在 CPU 上运行您的示例：

```
export ONEAPI_DEVICE_SELECTOR=opencl:cpu
./demo
```

**编译器选项（Compiler Flags）**

| 选项 | 默认值 | 说明 |
| ---- | ---- | ---- |
| -mllvm -msan-spir-locals=0 \| 1 | 1 | 启用对本地内存的 MSan 检测。将该值设置为 0 可禁用此检查。 |
| -mllvm -msan-spir-privates=0 \| 1 | 1 | 启用对私有内存的 MSan 检测。将该值设置为 0 可禁用此检查。 |

<!-- ==== PAGE 743 ==== -->


**运行时选项（Runtime Flags）**

可以通过 UR_LAYER_MSAN_OPTIONS 环境变量将运行时选项传递给设备端 MSan，如下例所示：

```
UR_LAYER_MSAN_OPTIONS=recover:true ./demo
```

| 选项 | 默认值 | 说明 |
| ---- | ---- | ---- |
| recover | false | 检测到第一个错误后终止内核执行。如果其值为 true，则即使检测到错误，内核仍将继续执行。 |

### 设备端 ThreadSanitizer（Device-Side ThreadSanitizer）

设备端 ThreadSanitizer（TSan）是 LLVM 中用于检测 C/C++ 代码中数据竞争（data race）的工具，从 Intel® oneAPI DPC++/C++ 编译器 2025.2 版本开始支持 OpenMP 和 SYCL 设备代码。要为此设备代码激活此功能，请在编译源代码时使用 -Xarch_device -fsanitize=thread 选项，专注于设备 USM 以解决常见用例。

在启用 TSan 的情况下编译并运行 OpenMP 代码：

1. 启用设备端 TSan 编译您的 OpenMP C/C++ 示例：

```
icpx -fiopenmp -fopenmp-targets=spir64 -Xarch_device -fsanitize=thread -g -o demo demo.cpp
```

2. 在 GPU 上运行您的示例：

```
export LIBOMPTARGET_PLUGIN=unified_runtime
export UR_ENABLE_LAYERS=UR_LAYER_TSAN
export ZE_AFFINITY_MASK=0
./demo
```

注意：为在 GPU 设备上进行 OpenMP 卸载（offload）而设置 ONEAPI_DEVICE_SELECTOR=level_zero:gpu 环境变量将导致错误。

**SYCL**

在启用 TSan 的情况下编译并运行 OpenMP 代码：

1. 启用设备端 TSan 编译您的 SYCL 示例：

```
icpx -fsycl -Xarch_device -fsanitize=thread -g -o demo demo.cpp
```

2. 在 GPU 上运行您的示例：

```
export ZE_AFFINITY_MASK=0
export ONEAPI_DEVICE_SELECTOR=level_zero:gpu
./demo
```

3. 在 CPU 上运行您的示例：

```
export ONEAPI_DEVICE_SELECTOR=opencl:cpu
./demo
```

## 另请参阅（See Also）

- fiopenmp、Qiopenmp 编译器选项
- fopenmp 编译器选项
- fsycl 编译器选项
