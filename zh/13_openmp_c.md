# OpenMP* 支持（分卷 3：KMP_AFFINITY 续、内存空间与分配器、上下文、示例）

<!-- ==== PAGE 712 ==== -->
注意：在 Windows 上存在多个处理器组时，如果进程亲和性掩码等于单个处理器组（这是 Windows 上的默认情况），则 `norespect` 亲和性修饰符为默认值。否则，`respect` 亲和性修饰符为默认值。

对于前一个示例所用的同一系统，指定 `KMP_AFFINITY=verbose,compact`，启用英特尔® 超线程技术（Intel® HT Technology），并以初始亲和性掩码 {4,5,6,7}（每个核心上的线程上下文 1）调用库，将导致编译器把机器建模为禁用英特尔® 超线程技术的双核、双处理器系统。

```
KMP_AFFINITY: Initial OS proc set respected: 4-7
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 4 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 1 threads/core (4 total cores) 
KMP_AFFINITY: OS proc to physical thread map: 
KMP_AFFINITY: OS proc 4 maps to socket 0 core 0 thread 1 
KMP_AFFINITY: OS proc 6 maps to socket 0 core 1 thread 1 
KMP_AFFINITY: OS proc 5 maps to socket 3 core 0 thread 1 
KMP_AFFINITY: OS proc 7 maps to socket 3 core 1 thread 1 
KMP_AFFINITY: pid 41032 tid 41032 thread 0 bound to OS proc set 4 
KMP_AFFINITY: pid 41032 tid 41033 thread 1 bound to OS proc set 6 
KMP_AFFINITY: pid 41032 tid 41034 thread 2 bound to OS proc set 5 
KMP_AFFINITY: pid 41032 tid 41035 thread 3 bound to OS proc set 7 
```

由于机器上有四个可访问的线程上下文，默认情况下编译器为 OpenMP 并行结构创建了四个线程。

下图展示了当通过 `OMP_NUM_THREADS=8` 请求八个 OpenMP 线程时对应的机器拓扑图与线程放置情况。

当使用本地 cpuid 信息确定机器拓扑时，并不总能区分不支持英特尔® 超线程技术（Intel® HT Technology）的机器与支持该技术但已将其禁用的机器。因此，如果某一层的元素（节点）没有兄弟节点，编译器就不会在地图中包含该层，唯一的例外是包（package）层始终被建模。如前所述，即使机器中只有一个包，包层也始终会出现在拓扑图中。

```
modifier = norespect
```

不遵守进程的原始亲和性掩码。将 OpenMP 线程绑定到所有操作系统处理器。

<!-- ==== PAGE 713 ==== -->
在只支持 physical 和 logical 亲和性类型的早期 OpenMP 运行时库版本中，`norespect` 是默认值，且不被识别为修饰符。

在添加 compact 和 scatter 类型时，默认值被改为 respect；因此，在应用程序指定了部分初始线程亲和性掩码的情况下，使用较新编译器时线程绑定可能会发生变化。

```
modifier = nowarnings
```

不打印来自亲和性接口的警告消息。

```
modifier = warnings (Default)
```

打印来自亲和性接口的警告消息（默认值）。

```
modifier = noreset (Default)
```

每个最外层并行区域结束后不重置主线程的亲和性。此设置可在并行区域之间保持主线程的 OpenMP 亲和性设置。例如，如果 `KMP_AFFINITY=compact,granularity=core`，则主线程的亲和性在第一个并行区域被设置为第一个核心，并在线程的整个生命周期内保持不变，即使在串行区域期间也是如此。

```
modifier = reset
```

每个最外层并行区域结束后重置主线程的亲和性。此设置会在每个最外层并行区域结束后，将主线程的亲和性重置回 OpenMP 初始化之前的初始亲和性。

## 确定机器拓扑（Determine Machine Topology）

如果包具有 APIC（高级可编程中断控制器，Advanced Programmable Interrupt Controller），编译器将使用 cpuid 指令获取包 ID、核心 ID 和线程上下文 ID。在正常情况下，系统中的每个线程上下文在启动时都会被分配一个唯一的 APIC ID。编译器通过 cpuid 指令获取其他信息，这些信息与操作系统线程上下文的数量（机器上处理元素的总数）一起，决定如何将 APIC ID 分解为包 ID、核心 ID 和线程上下文 ID。

cpuid 指令有多种指定 APIC ID 的方法——叶 4 中的传统方法，以及叶 11 和叶 31 中的更现代方法。叶 4 中只有 256 个唯一 APIC ID 可用。叶 11 和叶 31 没有此限制。

通常，包上的所有核心 ID 和核心上的所有线程上下文 ID 都是连续的；但是，如上图所示，包 ID 的编号分配间隙很常见。

如果编译器无法通过任何其他方法确定机器拓扑，但操作系统支持亲和性，则会打印警告消息，并假定拓扑为扁平（flat）拓扑。例如，扁平拓扑假定操作系统进程 N 映射到包 N，并且每个核心只有一个线程上下文，每个包只有一个核心。

如果无法按上述方法准确确定机器拓扑，用户可以手动将 /proc/cpuinfo 复制到临时文件，纠正任何错误，并通过环境变量 `KMP_CPUINFO_FILE=<temp_filename>` 将机器拓扑指定给 OpenMP 运行时库，如「KMP_CPUINFO_FILE 和 /proc/cpuinfo」一节所述。

无论使用何种方法确定机器拓扑，如果机器上每个核心都只有一个线程上下文，则线程上下文层不会出现在拓扑图中。如果机器中每个包都只有一个核心，则核心层不会出现在机器拓扑图中。拓扑图不必是完整的树，因为不同的包可能包含不同数量的核心，不同的核心可能支持不同数量的线程上下文。

即使机器中只有一个包，包层也始终会出现在拓扑图中。

<!-- ==== PAGE 714 ==== -->
## KMP_CPUINFO_FILE 和 /proc/cpuinfo

英特尔® oneAPI DPC++/C++ Compiler 的 OpenMP 运行时库在 Linux 系统上可用于检测机器拓扑的方法之一是解析 /proc/cpuinfo 的内容。如果此文件（或映射到 Linux 文件系统中的设备）的内容不充分或有误，您可以考虑将其内容复制到可写的临时文件 `<temp_file>`，纠正或使用必要的信息对其进行扩展，并设置 `KMP_CPUINFO_FILE=<temp_file>`。

如果这样做，OpenMP 运行时库将读取 `KMP_CPUINFO_FILE` 所指向的 `<temp_file>` 位置，而不是 /proc/cpuinfo 中包含的信息，或尝试通过解码 APIC ID 来检测机器拓扑。也就是说，`<temp_file>` 中包含的信息将覆盖这些其他方法。您可以在 Windows 系统上使用 `KMP_CPUINFO_FILE` 接口，因为 Windows 上不存在 /proc/cpuinfo。

/proc/cpuinfo 或 `<temp_file>` 的内容应包含机器上每个处理元素的条目列表。每个处理器元素包含一个条目列表（每行一个描述性名称和值）。空白行分隔每个处理器元素的条目。仅使用以下字段从每个条目中确定机器拓扑，无论是在 `<temp_file>` 还是在 /proc/cpuinfo 中：

| 字段 | 说明 |
| ---- | ---- |
| `processor :` | 指定处理元素的 OS ID。OS ID 必须唯一。`processor` 和 `physical id` 字段是使用该接口唯一必需的两个字段。 |
| `physical id :` | 指定包 ID，即物理芯片 ID。每个包可包含多个核心。包层始终存在于编译器的 OpenMP 运行时库的机器拓扑模型中。 |
| `core id :` | 指定核心 ID。如果不存在，则默认为 0。如果机器上的每个包都只包含单个核心，则核心层不会出现在机器拓扑图中（即使某些核心 ID 字段非零）。 |
| `apicid :` | 指定线程 ID。如果不存在，则默认为 0。如果机器上的每个核心都只包含单个线程，则线程层不会出现在机器拓扑图中（即使某些线程 ID 字段非零）。 |
| `node_n id :` | 这是对 /proc/cpuinfo 正常内容的扩展，可用于在非一致内存访问（NUMA，Non-Uniform Memory Access）系统上指定内存互连不同层级的节点。支持任意多级 n。node_0 层最接近包层；多个包组成第 0 层的一个节点。多个第 0 层节点组成第 1 层的一个节点，依此类推。 |

每个条目必须完全按所示拼写，使用小写，后跟可选空白、冒号（:）、更多可选空白，然后是整数 ID。除所列字段外的其他字段将被忽略。

<!-- ==== PAGE 715 ==== -->
注意：在许多 Linux 变体上，/proc/cpuinfo 中通常缺少线程 ID 字段，而名为 siblings 的字段通常指定每个节点或每个包的线程数或节点数。但是，英特尔 OpenMP 运行时库会忽略名为 siblings 的字段，以便区分线程 ID 字段和 siblings 字段。当出现这种情况时，会打印警告消息 `Physical node/pkg/core/thread ids not unique`（除非指定的类型是 `nowarnings`）。

## Windows 处理器组（Windows Processor Groups）

在 64 位 Windows 操作系统上，可能存在多个处理器组以容纳超过 64 个处理器。每个组的大小有限制，最大值为 64 个处理器。

如果检测到多个处理器组，默认是将机器建模为 2 级树，其中第 0 级是组内的处理器，第 1 级是不同的组。线程被分配给一个组，直到绑定到该组的 OpenMP 线程数与组内的处理器数一样多。后续线程被分配给下一个组，依此类推。

默认情况下，线程可以在组内的所有处理器之间浮动，也就是说，granularity（粒度）等于组 `[granularity=group]`。您可以覆盖此绑定，并显式使用另一种亲和性类型，如 compact、scatter 等。如果这样做，粒度必须足够细，以防止线程被绑定到不同组中的多个处理器。

## 使用特定机器拓扑建模方法（KMP_TOPOLOGY_METHOD）

您可以设置 `KMP_TOPOLOGY_METHOD` 环境变量，以强制 OpenMP 使用特定的机器拓扑建模方法。

| 值 | 说明 |
| ---- | ---- |
| `cpuid_leaf31` | 按 cpuid 指令叶 31 的规定解码 APIC 标识符。 |
| `cpuid_leaf11` | 按 cpuid 指令叶 11 的规定解码 APIC 标识符。 |
| `cpuid_leaf4` | 按 cpuid 指令叶 4 的规定解码 APIC 标识符。 |
| `cpuinfo` | 如果未指定 `KMP_CPUINFO_FILE`，则强制 OpenMP 解析 /proc/cpuinfo 以确定拓扑（仅限 Linux）。如果按上述方式指定了 `KMP_CPUINFO_FILE`，则使用该文件（Windows 或 Linux）。 |
| `group` | 将机器建模为 2 级映射，第 0 级指定组中的不同处理器，第 1 级指定不同的组（仅限 64 位 Windows）。 |
| `flat` | 将机器建模为扁平的（线性）处理器列表。 |

<!-- ==== PAGE 716 ==== -->
| 值 | 说明 |
| ---- | ---- |
| `hwloc` | 按照 Portable Hardware Locality* (hwloc) 库的方式对机器建模。此模型最为详细，包括但不限于：NUMA 节点、包、核心、硬件线程、缓存和 Windows 处理器组。 |

## 显式指定 OS 处理器 ID（GOMP_CPU_AFFINITY、KMP_AFFINITY）

注意：您必须在第一个并行区域之前设置 `GOMP_CPU_AFFINITY` 或 `KMP_AFFINITY` 环境变量

- 第一个并行区域之前，
- 某些 API 调用之前，包括 `omp_get_max_threads()`、`omp_get_num_procs()` 以及任何亲和性 API 调用，如「低级亲和性 API（Low Level Affinity API）」所述。

除了允许库检测硬件拓扑并自动将 OpenMP 线程分配给处理元素之外，用户还可以通过使用操作系统（OS）处理器（proc）ID 列表来显式指定分配。但是，这需要了解 OS proc ID 代表哪些处理元素。

在 Linux 系统上，您可以使用 `GOMP_CPU_AFFINITY` 环境变量指定 OS 处理器 ID 列表。其语法与 libgomp 接受的语法相同（假设 `<proc_list>` 生成整个 `GOMP_CPU_AFFINITY` 环境字符串）：

| 值 | 说明 |
| ---- | ---- |
| `<proc_list> :=` | `<entry> \| <elem> , <list> \| <elem> <whitespace> <list>` |
| `<elem> :=` | `<proc_spec> \| <range>` |
| `<proc_spec> :=` | `<proc_id>` |
| `<range> :=` | `<proc_id> - <proc_id> \| <proc_id> - <proc_id> : <int>` |
| `<proc_id> :=` | `<positive_int>` |

此列表中指定的 OS 处理器随后按 OpenMP 全局线程 ID 的顺序分配给 OpenMP 线程。如果创建的 OpenMP 线程多于列表中的元素数，则分配按列表大小取模进行。也就是说，OpenMP 全局线程 ID n 绑定到列表元素 n mod `<list_size>`。

考虑前面提到的机器：一个未启用英特尔® 超线程技术（Intel® HT Technology）的双核、双包机器，其 OS proc ID 的分配方式与前面某个图示例中的方式相同。假设应用程序创建了六个 OpenMP 线程而不是 4 个（默认值），使机器过载。如果 `GOMP_CPU_AFFINITY=3,0-2`，则 OpenMP 线程的绑定如下下图所示，这与使用 gcc 编译并链接 libgomp 时应发生的情况一致：

<!-- ==== PAGE 717 ==== -->
相同的语法可用于在 `KMP_AFFINITY` 环境变量字符串的 `proclist=[<proc_list>]` 修饰符中指定 OS proc ID 列表。有一点小区别：为了与 gcc 的 OpenMP 运行时库 libgomp 具有严格相同的语义：`GOMP_CPU_AFFINITY` 环境变量隐含 `granularity=fine`。如果您在 `KMP_AFFINITY` 环境变量中指定 OS proc 列表而没有 `granularity=` 说明符，则默认粒度不会改变。也就是说，允许 OpenMP 线程在单个核心上的不同线程上下文之间浮动。因此，`GOMP_CPU_AFFINITY=<proc_list>` 是 `KMP_AFFINITY="granularity=fine,proclist=[<proc_list>],explicit"` 的别名。

在 `KMP_AFFINITY` 环境变量字符串中，语法被扩展以处理操作系统处理器 ID 集。用户可以在方括号中指定一组操作系统处理器 ID，OpenMP 线程可以在这些 ID 之间执行（"浮动"）：

| 值 | 说明 |
| ---- | ---- |
| `<proc_list> :=` | `<proc_id> \| { <float_list> }` |
| `<float_list> :=` | `<proc_id> \| <proc_id> , <float_list>` |

这提供了与 `granularity=` 说明符类似的功能，但更加灵活。OpenMP 线程执行所在的 OS 处理器可以排除机器拓扑中附近的其他 OS 处理器，但包含其他较远的 OS 处理器。在前一个示例的基础上，我们可以通过使用 `KMP_AFFINITY="granularity=fine,proclist=[3,0,{1,2},{1,2}],explicit"` 允许 OpenMP 线程 2 和 3 在 OS 处理器 1 和 OS 处理器 2 之间"浮动"，如下下图所示：

<!-- ==== PAGE 718 ==== -->
如果还指定了 verbose，则应用程序执行时的输出将包括：

```
KMP_AFFINITY: Initial OS proc set respected: 0,1,2,3 
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 4 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 1 threads/core (4 total cores) 
KMP_AFFINITY: OS proc to physical thread map: 
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0 
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0 
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0 
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0 
KMP_AFFINITY: pid 41464 tid 41464 thread 0 bound to OS proc set 3 
KMP_AFFINITY: pid 41464 tid 41465 thread 1 bound to OS proc set 0 
KMP_AFFINITY: pid 41464 tid 41466 thread 2 bound to OS proc set 1,2 
KMP_AFFINITY: pid 41464 tid 41467 thread 3 bound to OS proc set 1,2 
KMP_AFFINITY: pid 41464 tid 41468 thread 4 bound to OS proc set 3 
KMP_AFFINITY: pid 41464 tid 41469 thread 5 bound to OS proc set 0
```

## 低级亲和性 API（Low Level Affinity API）

除了依赖用户在程序执行开始之前（或在到达第一个并行区域之前使用 `kmp_settings` 接口）通过设置环境变量来指定 OpenMP 线程与 OS proc 的绑定之外，每个 OpenMP 线程还可以确定其要在其上执行的期望 OS proc 集合，并通过 `kmp_set_affinity` API 调用来绑定到这些 OS proc。

<!-- ==== PAGE 719 ==== -->
警告：使用此亲和性接口时，您将完全控制线程运行所在的硬件资源。要做到这一点，您需要详细了解逻辑 CPU（操作系统控制的硬件线程枚举）如何映射到您所运行的特定机器的物理硬件。这种映射在不同机器上可能且很可能不同，因此您有可能将特定机器的信息硬编码到代码中，这可能导致您的代码在另一台机器上运行时显式地强制出错误的亲和性。而且，如果您关注到如此细节级别的优化，您的代码可能很有价值，因此很可能会迁移到另一台机器上。

此接口还可能允许您忽略程序启动机制（如消息传递接口（MPI，Message Passing Interface））设置的限制，该机制专门用于防止同一节点上的多个 OpenMP 进程使用相同的硬件线程。同样，这可能导致显式强制导致性能不佳的亲和性，OpenMP 运行时既不会阻止这种情况发生，也不会在发生时向您发出警告。这些是专家级接口，您必须谨慎使用。

因此，建议您尽可能使用更高级别的亲和性设置，因为它们更具可移植性，并且不需要这种低级知识。

C/C++ API 接口如下，其中类型名 `kmp_affinity_mask_t` 在 omp.h 中定义：

| 语法 | 说明 |
| ---- | ---- |
| `int kmp_set_affinity (kmp_affinity_mask_t *mask)` | 将当前 OpenMP 线程的亲和性掩码设置为 *mask，其中 *mask 是使用下面列出的 API 调用创建的 OS proc ID 集合，线程将仅在集合中的 OS proc 上执行。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_get_affinity (kmp_affinity_mask_t *mask)` | 检索当前 OpenMP 线程的亲和性掩码，并将其存储到 *mask 中，*mask 必须已通过调用 `kmp_create_affinity_mask()` 预先初始化。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_get_affinity_max_proc (void)` | 返回机器上最大的 OS proc ID 加 1。所有 OS proc ID 保证在 0（含）和 `kmp_get_affinity_max_proc()`（不含）之间。 |
| `void kmp_create_affinity_mask (kmp_affinity_mask_t *mask)` | 分配一个新的 OpenMP 线程亲和性掩码，并将 *mask 初始化为空的 OS proc 集合。实现可以自由地将 `kmp_affinity_mask_t` 对象用作集合本身、指向实际集合的指针，或者用作描述该集合的表中的索引。不要对实际表示形式做任何假设。 |
| `void kmp_destroy_affinity_mask (kmp_affinity_mask_t *mask)` | 释放 OpenMP 线程亲和性掩码。每次调用 `kmp_create_affinity_mask()`，都应有对应的 `kmp_destroy_affinity_mask()` 调用。 |

<!-- ==== PAGE 720 ==== -->
| 语法 | 说明 |
| ---- | ---- |
| `int kmp_set_affinity_mask_proc (int proc, kmp_affinity_mask_t *mask)` | 如果 OS proc ID proc 尚未在集合 *mask 中，则将其添加到集合。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_unset_affinity_mask_proc (int proc, kmp_affinity_mask_t *mask)` | 如果 OS proc ID proc 在集合 *mask 中，则将其移除。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_get_affinity_mask_proc (int proc, kmp_affinity_mask_t *mask)` | 如果 OS proc ID proc 在集合 *mask 中，则返回 1；如果不在，则返回 0。 |

一旦 OpenMP 线程通过成功调用 `kmp_set_affinity()` 设置了自身的亲和性掩码，则该线程将保持绑定到相应的 OS proc 集合，直到至少并行区域结束，除非通过后续对 `kmp_set_affinity()` 的调用进行重置。

在并行区域之间，亲和性掩码（以及相应的 OpenMP 线程与 OS proc 的绑定）可以被视为线程私有数据对象，并具有与 OpenMP 应用程序编程接口（Application Program Interface）中描述的相同的持久性。有关更多信息，请参阅 OpenMP API 规范（http://www.openmp.org），其一些相关部分如下所示：

为了使亲和性掩码和线程绑定在两个连续的活跃并行区域之间保持持久，必须满足以下所有三个条件：

- 两个并行区域都不嵌套在另一个显式并行区域内。
- 用于执行两个并行区域的线程数相同。
- 在执行两个并行区域时，外层任务区域中 dyn-var 内部控制变量的值在进入时均为 false。

因此，通过在程序开头创建一个其唯一目的是为每个线程设置亲和性掩码的并行区域，如果程序执行遵循上述来自 OpenMP 规范的三条规则，您就可以使用低级亲和性 API 调用模拟 `KMP_AFFINITY` 环境变量的行为。

以下示例展示了如何使用这些低级接口。此代码将执行线程绑定到指定的逻辑 CPU：

```c
// Force the executing thread to execute on logical CPU i
// Returns 1 on success, 0 on failure.
int forceAffinity(int i)
{
    kmp_affinity_mask_t mask;
    kmp_create_affinity_mask(&mask); 
    kmp_set_affinity_mask_proc(i, &mask); 
        
    return (kmp_set_affinity(&mask) == 0); 
}
```

此程序片段在编写时已了解 OS proc ID 到目标机器物理处理元素的映射。在另一台机器上，或在安装了不同操作系统的同一台机器上，程序仍会运行，但 OpenMP 线程与物理处理元素的绑定可能会不同，并且您可能会显式地强制出糟糕的分布。

## OpenMP* 内存空间与分配器（Memory Spaces and Allocators）

为了存储和检索变量，OpenMP* 提供了称为内存空间（memory spaces）的内存。不同的内存空间具有不同的特性（traits）。变量的使用和访问方式决定了哪种内存空间适合分配该变量。

<!-- ==== PAGE 721 ==== -->
每个内存空间都有一个唯一的分配器（allocator），用于在该空间中分配和释放内存。分配器在连续空间中分配变量，该空间与内存空间中的任何其他分配都不重叠。具有不同特性的多个内存空间可以映射到单个内存资源。

分配器的行为受您指定的分配器特性影响。分配器特性、其可能的值及其默认值如下表所示：

| 分配器特性（Allocator Trait） | 可指定的值 | 默认值 |
| ---- | ---- | ---- |
| `access` | all、cgroup、pteam、thread | All |
| `alignment` | 值为 2 的幂的正整数，指定字节数 | 1 字节 |
| `fallback` | abort_fb、allocator_fb、default_mem_fb、null_fb | default_mem_fb |
| `fb_data` | 分配器句柄 | None |
| `partition` | blocked、environment、interleaved、nearest | environment |
| `pinned` | true、false | false |
| `pool_size` | 正整数 | 实现定义 |
| `sync_hint` | contended、uncontended、private、serialized | contended |

`access` 特性指定所分配内存的可访问性。以下是为 `access` 可以指定的值：

- `all` — 此值表示所分配的内存必须可由发生内存分配的设备中的所有线程访问。这是默认设置。
- `cgroup` — 此值表示所分配的内存必须可由与请求分配的线程处于同一竞争组（contention group）的所有线程访问。不属于同一竞争组的线程访问所分配的内存会导致未定义行为。
- `pteam` — 此值表示所分配的内存可由与请求分配的线程绑定到同一并行区域的所有线程访问。未与分配内存的线程绑定到同一并行区域的线程访问该内存会导致未定义行为。
- `thread`

<!-- ==== PAGE 722 ==== -->
此值表示所分配的内存仅可由分配它的线程访问。另一个线程尝试分配该内存会导致未定义行为。

`alignment` 特性指定所分配的变量将如何对齐。变量将至少按为此特性指定的值进行字节对齐。默认设置为 1 字节。对齐也可能受到指定对齐要求的指令（directives）和 OpenMP 运行时分配器例程的影响。

`fallback` 特性指示分配器在无法满足分配请求时的行为。以下是为 `fallback` 可以指定的值：

- `abort_fb` — 此值表示如果分配请求失败，程序将终止。
- `allocator_fb` — 如果指定此值且分配请求失败，则将由 `fb_data` 特性指定的分配器尝试分配。
- `default_mem_fb` — 此值表示失败的分配请求将在 `omp_default_mem_space` 内存空间中重试。`omp_default_mem_space` 分配器的所有特性都应设置为默认特性值，但 `fallback` 特性应设置为 `null_fb`。这是默认设置。
- `null_fb` — 此值表示分配请求失败时分配器返回零值。

`fb_data` 特性允许您指定一个备用分配器，在请求的分配器无法满足分配请求时使用。失败分配器的 `fallback` 特性必须设置为 `allocator_fb`，才能使用由 `fb_data` 特性指定的分配器。

`partition` 特性描述所分配的内存在分配器内存空间所表示的存储资源上的划分方式。以下是为 `partition` 可以指定的值：

- `blocked` — 此值表示所分配的内存被划分为大小大致相等的内存块，每个存储资源对应一个块。
- `environment` — 此值表示所分配内存的放置位置由运行时执行环境决定。这是默认设置。
- `interleaved` — 此值表示所分配的内存以轮询（round-robin）方式分布在存储资源上。
- `nearest` — 此值表示所分配的内存将被放置在离请求分配的线程最近的存储资源中。

如果 `pinned` 特性的值为 true，则分配器确保由分配器进行的每次分配都将保持在存储资源中分配时的同一位置，直到被释放。默认设置为 false。

`pool_size` 的值是在没有任何分配时分配器可用的存储总字节数。以下情况会影响 `pool_size`：

- 如果 `access` 特性的值为 all，则 `pool_size` 的值是所有可以访问该分配器的线程的所有分配的上限。
- 如果分配器的 `access` 特性的值为 cgroup，则 `pool_size` 的值是同一竞争组内线程所进行分配的上限。
- 对于 `access` 特性值为 pteam 的分配器，`pool_size` 的值是同一并行团队内所进行分配的上限。
- 如果 `access` 特性的值为 thread，则 `pool_size` 的值是使用该分配器的每个线程所进行分配的上限。
- 分配请求的空间大于 `pool_size` 的值会导致分配器不满足该分配请求。

<!-- ==== PAGE 723 ==== -->
`sync_hint` 特性描述多个线程可以访问分配器的方式。以下是为 `sync_hint` 可以指定的值：

- `contended` 或 `uncontended` — 值 contended 表示预计会有许多线程同时发出分配请求，而值 uncontended 表示预计只有少数线程会同时进行分配。默认设置为 contended。
- `private` — 此值表示所有分配请求都将来自同一个线程。如果不是这种情况却指定 private，并且两个或更多线程通过同一个分配器发出分配请求，则会导致未定义行为。
- `serialized` — 此值表示在给定时间内只有一个线程会请求分配。如果两个线程同时通过 `sync_hint` 值为 serialized 的分配器请求分配，则行为未定义。

OpenMP 中有五个预定义的内存空间：

- 系统默认内存被称为 `omp_default_mem_space`。
- 大容量内存被称为 `omp_large_cap_mem_space`。
- 高带宽内存被称为 `omp_high_bw_mem_space`。
- 低延迟内存被称为 `omp_low_lat_mem_space`。
- 为常量值的最优存储而设计的内存被称为 `omp_const_mem_space`。它可以用编译时常量表达式初始化，或通过使用 `firstprivate` 子句初始化。写入 `omp_const_mem_space` 中的变量会导致未定义行为。

还有三个额外的预定义内存空间，它们是 OpenMP 标准的扩展：

- `omp_target_host_mem_space` 是设备可访问的主机内存。
- `omp_target_shared_mem_space` 是可以在主机与设备之间迁移的内存。
- `omp_target_device_mem_space` 是设备可访问的内存。

下表显示了预定义的内存分配器、它们关联的内存空间以及它们拥有的非默认内存特性值。

注意：ifx 不识别表中列出的被实现/系统定义为实现的分配器名称。`omp_large_cap_mem_space`、`omp_low_lat_mem_space`、`omp_high_bw_mem_space` 和 `omp_const_mem_space` 与指定 `omp_default_mem_space` 具有相同的效果。

| 分配器名称 | 关联的内存空间 | 非默认特性值 |
| ---- | ---- | ---- |
| `omp_default_mem_alloc` | `omp_default_mem_space` | fallback=null_fb |
| `omp_large_cap_mem_alloc` | `omp_large_cap_mem_space` | none |
| `omp_low_lat_mem_alloc` | `omp_low_lat_mem_space` | none |
| `omp_high_bw_mem_alloc` | `omp_high_bw_mem_space` | none |
| `omp_const_mem_alloc` | `omp_const_mem_space` | none |
| `omp_cgroup_mem_alloc` | 实现/系统定义 | access=cgroup |
| `omp_pteam_mem_alloc` | 实现/系统定义 | access=pteam |

<!-- ==== PAGE 724 ==== -->
| 分配器名称 | 关联的内存空间 | 非默认特性值 |
| ---- | ---- | ---- |
| `omp_thread_mem_alloc` | 实现/系统定义 | access=thread |
| `omp_target_host_mem_alloc` | `omp_target_host_mem_space` | none |
| `omp_target_shared_mem_alloc` | `omp_target_shared_mem_space` | none |
| `omp_target_device_mem_alloc` | `omp_target_device_mem_space` | none |

另请参阅
- OpenMP* 运行时库例程

## OpenMP* 上下文（Contexts）

在 OpenMP* 程序的每个点上，都存在一个描述以下特性的 OpenMP 上下文：程序各部分执行所在的设备、实现支持的功能（例如目标指令集）、活跃的 OpenMP 结构以及可用的动态值。

存在多种特性集（trait sets）：construct、dynamic、device、implementation 和 target_device。特性的类别决定了用于匹配该特性的上下文选择器（context selector）的语法。

至少，必须为每个设备以及所有目标设备特性集定义以下特性：

### construct 特性集

这是程序中该点之前所有封闭结构的 pragma 名称集，直到 `omp target` 结构为止。每个封闭的指令名称都是一个特性。复合和组合结构作为不同的结构添加到特性集中，其嵌套顺序由结构指定的顺序相同。

实现是否将 `omp dispatch` 结构添加到特性集中是由实现定义的。如果添加了 dispatch 特性，则仅为代码的目标调用添加该特性。结构按 c1, … cN 排序，其中 c1 是最外层嵌套结构，cN 是最内层嵌套结构。在程序中未包含在 `omp target` 结构中的点上，按所示顺序应用以下规则：

1. 具有 `omp declare simd` 编译指令的过程，会为生成的 omp simd 版本将 omp simd 特性作为构造特性 c1 添加，使特性集的大小增加 1。
2. 由 `omp declare variant` 编译指令生成的过程的函数变体，会将构造 c1 到 cM 作为 c1, … cM 添加到其构造特性集的开头，使其构造特性集大小增加 M。
3. 对于为目标区域生成的过程版本，`omp target` 特性作为 c1 添加到设备例程的开头，使其构造特性集大小增加 1。

子句列表特性（clause list trait）omp simd 定义的属性与 `omp declare simd` 编译指令中接受的子句匹配，具有与子句相同的名称和语义。omp simd 特性至少定义 simdlen 属性，以及 inbranch 或 notinbranch 属性中的任一个。除 omp simd 之外的构造特性是非属性特性。

### device 特性集

这是定义程序中该点编译器所针对设备特征的集合。实现支持的每个目标设备都存在一个目标设备集，其中包括指定该设备特征的特性。必须为 device 和 target_device 特性集定义以下特性：

- `kind`（kind-name-list）特性指示设备的种类。定义的 kind-name 值如下：

<!-- ==== PAGE 725 ==== -->
- `any`：这与未指定 kind 选择器具有相同的效果
- `host`：这表示该设备是主机设备
- `nohost`：这表示该设备不是主机设备
- OpenMP 附加定义（Additional Definitions）文档中定义的附加值
- `arch`（architecture-name-list）指定设备支持的实现定义的架构。
- `isa`（isa-name-list）列出设备支持的实现定义的指令集架构。
- `vendor`（vendor-name-list）是 OpenMP 附加定义文档中定义的支持的 vendor-name 值。
- target_device 集还必须包含 `device_num` 特性，该特性指定设备的设备编号。

device 和目标设备特性中的 arch、isa、kind 和 vendor 特性是名称列表特性（name-list traits）。

### implementation 特性集

这是包含描述程序中该点 OpenMP 实现支持功能的特性的集合。可以定义以下特性：

- `extension`（extension-name-list）：列出对 OpenMP 规范的实现特定扩展。扩展名称由实现定义。
- `vendor`（vendor-name-list）。
- `requires`（requires-clause-list）特性：这是一个子句列表特性，其属性是程序中该点之前已在 `requires` 编译指令中指定的子句，包括任何实现定义的隐式要求。

vendor 和 extension 实现集特性是名称列表特性。

实现可以定义附加的 device、target_device 和 implementation 特性。这些附加特性是扩展特性。

程序在执行过程中任何点的动态属性由动态特性集指定。数据状态特性（data state trait）是一个动态特性，指程序在运行时可以访问的完整数据状态。

## OpenMP* 上下文选择器（Context Selectors）

上下文选择器定义可以匹配 OpenMP* 上下文的属性。OpenMP 定义了不同的选择器集，每个集包含一个或多个不同的选择器。

| 语法 | 说明 |
| ---- | ---- |
| `context-selector` | 即 `trait-set-selector` [, `trait-set-selector` [, . . . ]] |
| `trait-set-selector` | 即 `trait-set-selector-name`= {`trait-selector` [, `trait-selector` [, . . .]]} |
| `trait-set-selector-name` | 即 construct、device、implementation、target_device 或 user。 |
| `trait-selector` | 即 `trait-set-selector-name` [ ( [`trait-score` : ] `trait-property` [, `trait-property` [, . . .]] ) ] |
| `trait-score` | 即 score (`score-expression`) |
| `score-expression` | 即值为非负的标量整数常量表达式（scalar-integer-constant-expression）。 |
| `trait-property` | 即 `trait-property-name`、`trait-property-clause`、`trait-property-expression` 或 `trait-property-extension` |

注意：花括号是必需语法的一部分。

<!-- ==== PAGE 726 ==== -->
| 语法 | 说明 |
| ---- | ---- |
| `trait-property-name` | 即 kind、isa、arch 或 vendor，或默认字符常量（default-character-constant）。 |
| `trait-property-clause` | 即如 OpenMP 5.2 规范中定义的子句（clause）。 |
| `trait-property-expression` | 即标量表达式（scalar-expression）或标量整数表达式（scalar-integer-expression）。 |
| `trait-property-extension` | 即 `trait-property-name`，或 `identifier` ( `trait-property-extension` [, `trait-property-extension` [, . . .]] )，或常量整数表达式（constant-integer-expression）。 |

对于是名称列表特性的 trait-selector（device 和 target_device 特性集中的 kind、isa 和 arch），指定的 trait-property 应为 `trait-property-name`。对于这些 trait-selector，必须至少指定一个 trait-property。

对于与子句列表特性相对应的 trait-selector（construct 特性集中的 simd 特性，或 implementation 特性集中的 requires 子句），trait-property 应为 `trait-property-clause`。`trait-property-clause` 语法与匹配的 OpenMP 子句相同。requires 选择器必须至少指定一个 trait-property。

construct 上下文选择器集指定应在 OpenMP 上下文中处于活跃状态的构造特性。可以在 construct 上下文选择器中指定的 trait-selector 是上下文匹配结构的 OpenMP 指令名称。

对于 construct trait-selector 集中的 simd trait-selector-name 的 trait-property，其 `trait-property-clause` 的语法是 `omp declare simd` 编译指令的有效子句的语法，并带有该子句的相同限制。

device 和 implementation 选择器集定义应在 OpenMP 上下文的特性集中处于活跃状态的特性。target_device 选择器集指定应由 `device_num` 选择器标识的设备的目标设备特性集中处于活跃状态的特性。如果为 target_device 指定了 `device_num` 选择器，则只能指定一个 trait-property-expression。

device 和 target_device 选择器集的 kind 选择器可以指定 host、nohost 或 any。如果指定了 any，则 host 和 nohost 都不能出现在同一个选择器中。

`atomic_default_mem_order` 可以指定为 implementation 特性集的选择器。在这种情况下，只能出现单个 trait-property，并且它必须是 `omp requires` 编译指令中 `atomic_default_mem_order` 子句的有效参数之一的标识符。

requires 选择器也可以指定为 implementation 集的选择器。在这种情况下，其语法与 `omp requires` 编译指令的有效子句相同，并且适用相同的限制。

user 选择器定义了一个条件选择器，指定附加的用户定义条件。条件选择器必须包含一个 trait-property-expression，它是一个逻辑表达式；它必须求值为 true，选择器才为真。如果表达式不是常量表达式，则该选择器是动态的；否则，它是静态的。

上下文选择器的动态部分是它的 user 选择器集（如果它不是静态的）和它的 target_device 选择器集。上下文选择器的所有其他部分都是静态的。

在 `omp declare variant` 编译指令的 match 子句中，以下是上下文选择器表达式的规则：

- 对基函数形参的引用是对与该形参关联的实际参数的引用。
- 否则，上下文选择器表达式中对变量或函数的引用是对在出现上下文选择器的编译指令作用域内可访问的变量或函数的引用。

除 construct 选择器集外，每个 trait-property 只能指定一次。每个 trait-set-selector-name 在上下文选择器中只能出现一次。给定的 trait-selector-name 在上下文选择器中只能出现一次。

不能为 construct、device 或 target_device trait 选择器集指定 trait-score。

<!-- ==== PAGE 727 ==== -->
为 `device_num` 指定的表达式必须求值为非负整数值，且小于或等于调用 `omp_get_num_devices ()` 返回的值。

另请参阅
- OpenMP* 上下文
- 评分与匹配上下文选择器

## 评分与匹配上下文选择器（Score and Match Context Selectors）

如果满足以下条件，则 OpenMP* 上下文与上下文选择器兼容：

- user 特性集中指定的所有条件都求值为 true。
- implementation、device 和 construct 集定义的所有特性和特性属性在上下文对应的特性集中都处于活跃状态。
- target_device 集定义的所有特性和特性属性在对应于 `device_num` 选择器的设备的目标设备特性集中都处于活跃状态。
- 选择器的 construct 集中的选择器指定的结构排序与上下文的 construct 特性集相同。
- 对于上下文选择器中的每个选择器，指定的属性是上下文对应特性属性集的一个子集。
- 实现不会忽略任何指定的实现定义选择器。

以下附加规则适用于将某些 simd 选择器属性与 simd 特性匹配：

- 如果 n 是 m 的倍数，则选择器的 `aligned (list :n)` 属性与上下文的 `aligned (list :m)` 特性匹配。
- 如果 m 是 n 的倍数，则选择器中指定的 `simdlen (n)` 属性与上下文的 `simdlen (m)` 属性匹配。

以下算法用于为兼容的上下文选择器评分：

- 指定了 trait-score 的 trait-selector 被赋予 trait-score 表达式的值。
- 每个与上下文中的构造特性匹配的指定构造 trait-selector 被赋予值 2p-1，其中 p 是对应特性 cp 在上下文选择器指定的上下文特性集中的位置。如果与 construct 选择器集对应的特性在上下文中出现多次，则使用包含所有选择器且顺序相同的最高值上下文特性子集。
- 如果指定，kind、arch 和 isa 选择器分别被赋予值 2n、2n+1 和 2n+2，其中 n 是 construct 集中的特性数。
- 其他选择器被赋予零值。
- 赋予实现定义选择器的值由实现定义。
- 严格是另一个上下文选择器子集的上下文选择器得分为零。对于其他选择器，其最终值是所指定选择器的值之和加 1。

另请参阅
- OpenMP* 上下文
- OpenMP* 上下文选择器

## OpenMP* 卸载 SPMD/SIMT 和 SIMD 模型（Offloading SPMD/SIMT and SIMD Models）

对于英特尔 GPU，OpenMP 内核（kernel）生成支持两种编程模型：SPMD（单程序多数据，Single Program Multiple Data）和 SIMD（单指令多数据，Single Instruction Multiple Data）。主要区别在于：

- 数据并行性：SPMD 主要利用数据并行性，多个线程同时操作不同的数据元素。另一方面，SIMD 侧重于对多个数据元素执行相同的操作。
- 粒度：SPMD 通常以较粗的粒度运行，每个线程可能处理整体计算的很大一部分。SIMD 以较细的粒度运行，处理单个指令和向量化的数据元素。
- 语法：虽然 SPMD 和 SIMD 都可以使用 OpenMP 指令实现，但它们的具体指令（例如，SPMD 用 parallel for，SIMD 用 simd）反映了各自模型的特征。

OpenMP SPMD（也称为 SIMT（单指令多线程，Single Instruction Multiple Threads））模型是一种常见的 GPU 编程模型。对于以下代码片段，在内核级别，Loop-A 及其整个循环体被 SIMD8、SIMD16 或 SIMD32 向量化（例如，编译器为具有原生 SIMD8 硬件支持的英特尔® ARC GPU 生成 SIMD8、SIMD16 或 SIMD32 内核）。对于具有原生 SIMD16 硬件支持的英特尔® GPU Max 系列，Loop-A 及其整个循环体被 SIMD16 或 SIMD32 向量化；也就是说，编译器为 SIMT16 或 SIMT32 线程执行生成 SIMD16 或 SIMD32 内核。

```c
#pragma omp target teams distribute parallel for  // Loop-A is vectorized with SIMD8, SIMD16, or 
SIMD32 based on the HW width of the GPU SIMD hardware unit.
for (int a = 0; a < M; a++) {  
    code 1;
    for (int b = 0; b < N; b++) {  
        code 2;
   for (int c = 0; c < K; c++) {  
        code 3;
    code 4;
}
```

<!-- ==== PAGE 728 ==== -->
OpenMP 卸载 SPMD 模型是 OpenMP 卸载的默认模型，通过编译器选项 `-fiopenmp -fopenmp-targets=spir64` 启用。编译器生成 SIMD8、SIMD16 或 SIMD32 内核，如为外层 Loop-A 提供 8 路、16 路或 32 路 SIMT 并行支持。

OpenMP SIMD 模型是一种常见的 CPU 编程模型。英特尔 GPU 在其执行单元中具有 SIMD 引擎，这允许编译器从采用外层并行、内层 simd（outer-parallel-inner-simd）方案的良好调优 CPU 代码无缝过渡，生成显式 SIMD 代码。对于以下片段，Loop-A 及其整个循环体在内核级别不会被向量化（例如，编译器为线程执行生成 SIMD1 内核）。

```c
#pragma omp target teams distribute parallel for   // SIMD1 kernel is generated for Loop-A
for (int a = 0; a < M; a++) {  
    code 1;
    #pragma omp simd simdlen(32)                // Loop-B is vectorized with SIMD32 in the kernel
    for (int b = 0; b < N; b++) {  
        code 2;
    #pragma omp simd simdlen(8)                  // Loop-C is vectorized with SIMD8 in the 
kernel   
    for (int c = 0; c < K; c++) {  
        code 3;
    code 4;
}
```

OpenMP 卸载 SIMD 模型由编译器选项 `-fiopenmp -fopenmp-targets=spir64 -fopenmp-target-simd` 控制；它使编译器能够生成 SIMD1 内核，并在内核内部为 OpenMP SIMD 循环包含显式 SIMD 代码。该模型允许在目标区域（或内核）内的 OpenMP SIMD 循环的寄存器分配和 SIMD 宽度控制方面具有更大的灵活性。

另请参阅
- `fiopenmp, Qiopenmp` 编译器选项
- `fopenmp-target-simd, Qopenmp-target-simd` 编译器选项
- `fopenmp-targets, Qopenmp-targets` 编译器选项

## OpenMP* 高级问题（Advanced Issues）

本主题讨论如何使用 OpenMP* 库函数和环境变量，并讨论一些使用 OpenMP 提升性能的指导原则。

OpenMP 提供了特定的函数调用和环境变量。请参阅以下主题以回顾本主题中使用的主要函数和环境变量：

- OpenMP 运行时库例程
- OpenMP 环境变量

要使用这些函数调用，请包含 omp.h 头文件。此文件在编译器安装期间安装在 INCLUDE 目录中，并使用 `/Qopenmp`（Windows*）或 `-qopenmp`（Linux*）选项编译应用程序。

<!-- ==== PAGE 729 ==== -->
以下示例演示了如何使用 OpenMP 函数打印字母表，并说明了几个重要概念：

1. 当使用函数而不是编译指令（pragma）时，必须重写代码；重写可能意味着额外的调试、测试和维护工作。
2. 在没有 OpenMP 支持的情况下编译变得困难。
3. 很容易引入简单的错误，如示例所示的循环中，当线程数不是 26 的倍数时无法打印字母表中的所有字母。
4. 如果不创建自己的工作队列算法，您会失去调整循环调度的能力，而这需要付出大量额外努力。您会受限于自己的调度方式，很可能如示例所示是静态调度。

```c
#include <stdio.h>
#include <omp.h>
int main(void) {
    int i;
    omp_set_num_threads(4);
    
    #pragma omp parallel private(i)
    {
        // OMP_NUM_THREADS is not a multiple of 26,
        // which can be considered a bug in this code.
        int LettersPerThread = 26 / omp_get_num_threads();
        int ThisThreadNum = omp_get_thread_num();
        int StartLetter = 'a'+ThisThreadNum*LettersPerThread;
        int EndLetter = 'a'+ThisThreadNum*LettersPerThread+LettersPerThread;
        
        for (i=StartLetter; i<EndLetter; i++) { printf("%c", i); }
    }
    printf("\n");
    return 0;
}
```

调试多线程应用程序是一个复杂的过程，因为调试器会改变运行时性能，这可能会掩盖竞争条件。甚至打印语句也可能掩盖问题，因为它们使用同步和操作系统函数。OpenMP 本身也增加了一些复杂性，因为它通过区分私有变量和共享变量引入了额外的结构，并插入了额外的代码。支持 OpenMP 的调试器可以帮助您检查变量并单步执行线程化代码。您可以使用英特尔® Inspector 以分析方式检测许多难以发现的线程错误。有时，排除法可以帮助识别问题，而无需借助复杂的调试工具。

注意：英特尔® Inspector 已被弃用。有关更多信息，请参阅英特尔® Inspector 生命周期终止公告（End of Life Announcement）。

请记住，大多数错误都是竞争条件。大多数竞争条件是由共享变量引起的，这些变量实际上应该声明为私有。首先查看并行区域内的变量，并确保在必要时将变量声明为私有。接下来，检查在并行结构内调用的函数。默认情况下，在栈上声明的变量是私有的，但 C/C++ 关键字 static 会将变量更改为放置在全局堆上，因此对于 OpenMP 循环而言是共享的。

<!-- ==== PAGE 730 ==== -->
`default(none)` 子句可用于帮助查找那些难以发现的变量。如果指定了 `default(none)`，则每个变量都必须使用数据共享属性子句进行声明。例如：

```c
#pragma omp parallel for default(none) private(x,y) shared(a,b)
```

另一个常见错误是使用未初始化的变量。请记住，私有变量在进入并行结构时没有初始值。仅在必要时使用 `firstprivate` 和 `lastprivate` 子句初始化它们，因为这样做会增加额外的开销。

如果仍然找不到错误，请考虑缩小范围的可能性。尝试二分查找。使用并行结构上的 `if(0)` 强制并行部分重新串行化，或完全注释掉编译指令。另一种方法是将并行区域的大块强制为临界区。选择您认为包含错误的代码区域，并将其放入临界区。尝试找到一段代码，它在临界区内时突然正常工作，而不在临界区内时失败。现在查看变量，看看错误是否明显。如果仍然不起作用，请尝试通过设置编译器特定的环境变量 `KMP_LIBRARY=serial` 使整个程序以串行方式运行。

如果代码仍然无法工作，并且您没有使用任何 OpenMP API 函数调用，请在不使用 `/Qopenmp`（Windows）或 `-qopenmp`（Linux）选项的情况下编译，以确保串行版本正常工作。如果您正在使用 OpenMP API 函数调用，请使用 `/Qopenmp-stubs`（Windows）或 `-qopenmp-stubs`（Linux）选项。

### 性能（Performance）

OpenMP 多线程应用程序的性能在很大程度上取决于以下因素：

- 单线程代码的底层性能。
- CPU 利用率、空闲线程和负载均衡。
- 应用程序中由多个线程并行执行的部分所占的百分比。
- 线程之间的同步和通信量。
- 创建、管理、销毁和同步线程所需的开销，这因称为 fork-join 转换的单线程到并行或并行到单线程转换的数量而变得更糟。
- 共享资源（如内存、总线带宽和 CPU 执行单元）的性能限制。
- 由共享内存或伪共享（falsely shared）内存引起的内存冲突。

性能总是始于正确构建的并行算法或应用程序。例如，将冒泡排序并行化，即使是用手工优化的汇编语言编写的，也不是一个好的起点。请记住可扩展性；创建一个在 2 个 CPU 上运行良好的程序不如创建一个在 n 个 CPU 上运行良好的程序高效。使用 OpenMP，线程数由编译器选择，因此无论线程数多少都能良好工作的程序是非常可取的。生产者/消费者架构很少高效，因为它们是为两个线程专门设计的。

一旦算法就绪，请确保代码在目标英特尔® 架构上高效运行；单线程版本可能会带来很大帮助。关闭 `/Qopenmp`（Windows）或 `-qopenmp`（Linux）选项以生成单线程版本，或使用 `/Qopenmp-stubs`（Windows）或 `-qopenmp-stubs`（Linux）选项构建，并通过常规的优化流程运行单线程版本。

一旦您获得了单线程性能，就可以生成多线程版本并开始进行一些分析。

优化实际上是耐心、实验和实践的结合。制作模仿您的应用程序使用计算机资源方式的小测试程序，以了解哪些事情比其他事情更快。一定要尝试代码并行部分的不同调度子句。如果并行区域的开销相对于计算时间很大，您可能需要使用 if 子句来串行执行该部分。

另请参阅
- OpenMP* 运行时库例程
- 使用 OpenMP* 进行工作共享
- `qopenmp, Qopenmp`
- `qopenmp-stubs, Qopenmp-stubs`

## OpenMP* 实现定义行为（Implementation-Defined Behaviors）

本主题总结了在 OpenMP* API 规范中描述为实现定义的一些行为。有关完整列表，请参阅 OpenMP API 规范。

注意：下文中提到的内部控制变量（ICV，Internal Control Variables）在 OpenMP API 规范中有讨论。

<!-- ==== PAGE 731 ==== -->
| 名称 | 说明 |
| ---- | ---- |
| single 结构 | 第一个遇到 single 结构的线程执行结构化块。 |
| teams 结构 | 如果未指定 `num_teams` 子句，则创建的团队数等于 1。 |
| dist_schedule 子句、distribute 结构 | 如果未指定 `dist_schedule` 子句，则 distribute 结构的调度方式为 static。 |
| omp_set_num_threads 例程 | 如果参数不是正整数，则英特尔 OpenMP 实现将当前任务的 nthreads-var ICV 的第一个元素设置为 1。 |
| omp_set_max_active_levels 例程 | 如果参数是负整数，则忽略此调用并使用最后一次有效的设置。 |
| omp_get_max_active_levels 例程 | 从任何显式并行区域内调用时，omp_get_max_active_levels 区域的绑定线程集以及（如果需要）绑定区域是当前任务区域。 |
| OMP_SCHEDULE 环境变量 | 如果变量的值不符合指定格式，则 run-sched-var ICV 的值被设置为 static。 |
| OMP_NUM_THREADS 环境变量 | 如果环境变量中指定列表的任何值为负，则忽略整个列表。如果列表的任何值为零，则将该值设置为 1。 |
| OMP_PROC_BIND 环境变量 | 如果值不是 true、false 或由逗号分隔的 master（已弃用）、primary、close 或 spread 列表，则英特尔 OpenMP 实现将 bind-var ICV 的值设置为 false。 |
| OMP_DYNAMIC 环境变量 | 如果值既不是 true 也不是 false，则实现将 dyn-var ICV 的值设置为 false。 |
| OMP_NESTED 环境变量 | 如果值既不是 true 也不是 false，则实现将 nest-var ICV 的值设置为 false。 |
| OMP_STACKSIZE 环境变量 | 如果值不符合指定格式或实现无法提供指定大小的栈，则英特尔 OpenMP 实现将 stacksize-var ICV 的值设置为默认大小，根据架构不同指定为 1MB 到 4MB。在 Linux* 上，实现可以将 stacksize-var ICV 的值设置为最高 256MB，同时遵守操作系统的栈大小限制。 |

<!-- ==== PAGE 732 ==== -->
| 名称 | 说明 |
| ---- | ---- |
| OMP_MAX_ACTIVE_LEVELS 环境变量 | 如果值为负整数或大于实现可以支持的并行层级数，则英特尔 OpenMP 实现将 max-active-levels-var ICV 的值设置为 1。 |
| OMP_THREAD_LIMIT 环境变量 | 如果请求的值大于实现可以支持的线程数，或者值为负整数，则英特尔 OpenMP 实现将 thread-limit-var ICV 的值设置为特定平台上支持的最大线程数。如果请求的值为零，则实现将 thread-limit-var ICV 的值设置为 1。 |
| 运行时库定义 | 英特尔 OpenMP 实现同时提供包含文件 omp.h 和 omp-tools.h。 |

## OpenMP* 示例（Examples）

以下示例展示了如何使用 OpenMP* 功能。

### 一个简单的差分算子（A Simple Difference Operator）

此示例展示了一个简单的并行循环，其中每个迭代中的工作量不同。使用动态调度来改善负载均衡。

for 编译指令带有 nowait 子句，因为在并行区域结束时存在隐式屏障。因此，不必在 for 区域结束时也设置屏障。

```c
void for1(float a[], float b[], int n) {
  int i, j;
  #pragma omp parallel shared(a,b,n) 
  {
   #pragma omp for schedule(dynamic,1) private (i,j) nowait
    for (i = 1; i < n; i++)
       for (j = 0; j < i; j++)
         b[j + n*i] = (a[j + n*i] + a[j + n*(i-1)]) / 2.0;
  } 
}
```

<!-- ==== PAGE 733 ==== -->
### 两个差分算子：for 循环版本

此示例使用两个并行循环融合以减少 fork/join 开销。第一个 for 编译指令带有 nowait 子句，因为第二个循环中使用的所有数据与第一个循环中使用的所有数据不同。

```c
void for2(float a[], float b[], float c[], float d[], int n, int m) {
  int i, j;
  #pragma omp parallel shared(a,b,c,d,n,m) private(i,j) 
  {
    #pragma omp for schedule(dynamic,1) nowait
    for (i = 1; i < n; i++)
      for (j = 0; j < i; j++)
        b[j + n*i] = ( a[j + n*i] + a[j + n*(i-1)] )/2.0;
    #pragma omp for schedule(dynamic,1) nowait
    for (i = 1; i < m; i++)
      for (j = 0; j < i; j++)
        d[j + m*i] = ( c[j + m*i] + c[j + m*(i-1)] )/2.0;
  } 
}
```

### 两个差分算子：sections 版本

此示例演示了 sections 编译指令的使用。逻辑与前一个 for 编译指令示例相同，但它使用 sections 编译指令而不是 for 编译指令。这里的加速比限制为 2，因为只有两个工作单元，而在上面的示例中有 (n-1) + (m-1) 个工作单元。

```c
void sections1(float a[], float b[], float c[], float d[], int n, int m) {
  int i, j;
  #pragma omp parallel shared(a,b,c,d,n,m) private(i,j) 
  {
    #pragma omp sections nowait 
    {
      #pragma omp section
       for (i = 1; i < n; i++)
         for (j = 0; j < i; j++)
           b[j + n*i] = ( a[j + n*i] + a[j + n*(i-1)] )/2.0;
      #pragma omp section
       for (i = 1; i < m; i++)
         for (j = 0; j < i; j++)
           d[j + m*i] = ( c[j + m*i] + c[j + m*(i-1)] )/2.0;
     }
   } 
}
```

### 更新共享标量（Update a Shared Scalar）

此示例演示了如何使用 single 结构更新共享数组 a 的一个元素。第一个循环后的可选 nowait 被省略，因为在进入 single 结构之前有必要在循环结束时等待，以避免竞争条件。

```c
void sp_1a(float a[], float b[], int n) {
  int i;
  #pragma omp parallel shared(a,b,n) private(i) 
  {
    #pragma omp for
      for (i = 0; i < n; i++)
        a[i] = 1.0 / a[i];
      #pragma omp single
        a[0] = MIN( a[0], 1.0 );
      #pragma omp for nowait
      for (i = 0; i < n; i++)
      b[i] = b[i] / a[i];
   } 
}
```

### 更多示例（More Samples）

英特尔® oneAPI DPC++/C++ Compiler 的其他 OpenMP 代码示例可在 oneAPI Samples GitHub* 存储库中获得。另请参阅 OpenMP 网站上提供的 OpenMP API Examples 文档。
