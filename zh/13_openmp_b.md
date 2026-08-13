<!-- ==== PAGE 689 ==== -->

## 内存管理例程（Memory Management Routines）

| 函数 | 描述 |
| --- | --- |
| omp_allocator_handle_t omp_init_allocator(omp_memspace_handle_t memspace, int ntraits, const omp_alloctrait_t traits[]) | 创建一个与 memspace 内存空间关联的新分配器，并返回其句柄。 |
| void omp_destroy_allocator(omp_allocator_handle_t allocator) | 释放用于实现该分配器句柄的所有资源。 |
| void omp_set_default_allocator(omp_allocator_handle_t allocator) | 将默认内存分配器设置为供未指定分配器的分配调用、allocate 指令和 allocate 子句使用。 |
| omp_allocator_handle_t omp_get_default_allocator(void) | 返回默认内存分配器的句柄，供未指定分配器的分配调用、allocate 指令和 allocate 子句使用。 |
| void *omp_alloc(size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求分配 size 字节的内存。 |
| void *omp_aligned_alloc(size_t alignment, size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求分配 size 字节的内存。由 omp_aligned_alloc 分配的内存将按 malloc 要求的对齐、分配器的对齐特性（alignment trait）和对齐参数值三者中的最大值进行字节对齐。 |
| void omp_free(void *ptr, omp_allocator_handle_t allocator) | 释放 ptr 指向的内存。ptr 参数必须由 OpenMP 分配例程返回。 |
| void *omp_calloc(size_t nmemb, size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求为包含 nmemb 个元素、每个元素 size 字节的数组分配内存。 |
| void *omp_aligned_calloc(size_t alignment, size_t nmemb, size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求为包含 nmemb 个元素、每个元素 size 字节的数组分配内存。由 omp_aligned_calloc 分配的内存将按 malloc 要求的对齐、分配器的对齐特性和对齐参数值三者中的最大值进行字节对齐。 |
| void *omp_realloc(void *ptr, size_t size, omp_allocator_handle_t allocator, omp_allocator_handle_t free_allocator) | 释放 ptr 指向的内存，并从指定的内存分配器请求分配 size 字节的新内存。成功后，它返回指向已分配内存的指针，且新对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |

<!-- ==== PAGE 690 ==== -->

## 工具控制例程（Tool Control Routines）

| 函数 | 描述 |
| --- | --- |
| int omp_control_tool(int command, int modifier, void *arg) | 使程序能够向活动工具传递命令。 |

## 环境显示例程（Environment Display Routines）

| 函数 | 描述 |
| --- | --- |
| void omp_display_env(int verbose) | 显示 OpenMP 版本号以及与这些环境变量关联的 ICV 的初始值。 |

## 可在 GPU 上使用的设备运行时例程（Device Runtime Routines Available on GPU）

以下设备运行时例程在 CPU 和 GPU 上均可用。

- omp_get_device_num
- omp_get_max_threads
- omp_get_num_devices
- omp_get_num_procs
- omp_get_num_teams
- omp_get_num_threads
- omp_get_team_num
- omp_get_team_size
- omp_get_thread_limit
- omp_get_thread_num
- omp_in_parallel
- omp_is_initial_device

另请参阅
- Intel 对 OpenMP* 的扩展例程（Intel Extension Routines to OpenMP*）

<!-- ==== PAGE 691 ==== -->

## Intel® 编译器对 OpenMP* 的扩展例程（Intel® Compiler Extension Routines to OpenMP*）

Intel® 编译器实现以下例程组，作为对 OpenMP* 运行时库的扩展：

- 获取和设置执行环境
- 获取和设置并行线程的栈大小
- 内存分配
- 获取和设置吞吐量执行模式下线程的休眠时间
- 目标内存分配

本节所述的 Intel® 扩展例程可用于低级调优，以验证库代码和应用程序是否按预期运行。这些例程通常不被其他符合 OpenMP 标准的编译器识别，这可能导致在其他编译器中链接阶段失败。要执行这些 OpenMP 例程，请使用 /Qopenmp-stubs（Windows*）或 -qopenmp-stubs（Linux*）选项。

在大多数情况下，可以使用环境变量代替扩展库例程。例如，可以使用 OMP_STACKSIZE 环境变量而不是 kmp_set_stacksize_s() 库例程来设置并行线程的栈大小。

**注意：** 对 Intel 扩展例程的运行时调用优先于相应的环境变量设置。

### 执行环境（Execution Environment）

| 函数 | 描述 |
| --- | --- |
| void kmp_set_defaults(char const *) | 设置 OpenMP 环境变量，定义为参数中以 "\|" 分隔的变量列表。 |
| void kmp_set_library_throughput(void) | 将执行模式设置为吞吐量（throughput），这是默认模式。允许应用程序确定运行时环境。适用于多用户环境。 |
| void kmp_set_library_turnaround(void) | 将执行模式设置为周转（turnaround）。适用于专用并行（单用户）环境。 |
| void kmp_set_library_serial(void) | 将执行模式设置为串行（serial）。 |
| void kmp_set_library(int) | 设置由传递给函数的值指示的执行模式。有效值为：<br>• 1：串行模式。<br>• 2：周转模式。<br>• 3：吞吐量模式。<br>在执行第一个并行区域之前调用此例程。 |
| int kmp_get_library(void) | 返回与当前执行模式对应的值：<br>• 1：串行模式。<br>• 2：周转模式。<br>• 3：吞吐量模式。 |

### 栈大小（Stack Size）

| 函数 | 描述 |
| --- | --- |
| size_t kmp_get_stacksize_s(void) | 返回将为每个并行线程分配用作其私有栈的字节数。该值可以在第一个并行区域之前通过 kmp_set_stacksize_s() 例程或通过 KMP_STACKSIZE 环境变量更改。 |
| int kmp_get_stacksize(void) | 仅为向后兼容而提供。请使用 kmp_get_stacksize_s() 例程以兼容不同系列的 Intel 处理器。 |
| void kmp_set_stacksize_s(size_tsize) | 将为每个并行线程分配用作其私有栈的字节数设置为 size。该值也可以通过 KMP_STACKSIZE 环境变量设置。为了使 kmp_set_stacksize_s() 生效，必须在程序中第一个（动态执行的）并行区域开始之前调用它。 |
| void kmp_set_stacksize(int size) | 仅为向后兼容而提供。请使用 kmp_set_stacksize_s() 以兼容不同系列的 Intel® 处理器。 |

<!-- ==== PAGE 692 ==== -->

### 内存分配（Memory Allocation）

Intel® 编译器实现一组内存分配例程作为对 OpenMP 运行时库的扩展，使线程能够从每个线程本地的堆中分配内存。这些例程包括：kmp_malloc()、kmp_calloc() 和 kmp_realloc()。

由这些例程分配的内存也必须由 kmp_free() 例程释放。虽然你可以在一个线程中分配内存，然后在另一个线程中释放该内存，但这种操作模式会带来轻微的性能损失。

| 函数 | 描述 |
| --- | --- |
| void* kmp_malloc(size_t size) | 从线程本地堆分配 size 字节的内存块。 |
| void* kmp_calloc(size_t nelem, size_t elsize) | 从线程本地堆分配包含 nelem 个元素、每个元素大小为 elsize 的数组。 |
| void* kmp_realloc(void* ptr, size_t size) | 从线程本地堆重新分配地址为 ptr、大小为 size 字节的内存块。 |
| void* kmp_free(void* ptr) | 从线程本地堆释放地址为 ptr 的内存块。<br>该内存必须先前已使用 kmp_malloc()、kmp_calloc() 或 kmp_realloc() 分配。 |

### 线程休眠时间（Thread Sleep Time）

在吞吐量 OpenMP* 支持库中，线程在并行区域结束时等待新的并行工作，然后在指定时间段之后休眠。此时间间隔可以通过 KMP_BLOCKTIME 环境变量或 kmp_set_blocktime() 函数设置。

| 函数 | 描述 |
| --- | --- |
| int kmp_get_blocktime(void) | 返回线程在完成并行区域的执行后、休眠前应等待的毫秒数，该值由 KMP_BLOCKTIME 环境变量或 kmp_set_blocktime() 设置。 |
| void kmp_set_blocktime(int msec) | 设置线程在完成并行区域的执行后、休眠前应等待的毫秒数。此例程影响调用线程以及由调用线程形成的任何 OpenMP 团队线程的阻塞时间（block time）设置。该例程不影响任何其他线程的阻塞时间。 |

<!-- ==== PAGE 693 ==== -->

### 目标内存分配（Target Memory Allocation）

| 函数 | 描述 |
| --- | --- |
| void *omp_target_alloc_host(size_t size, int device_num) | 返回在主机内存中分配的、长度为 size 字节的存储位置的地址。同一指针可用于在主机和所有受支持的设备上访问该内存。如果分配不成功，则返回空指针。 |
| void *omp_target_alloc_device(size_t size, int device_num) | 返回长度为 size 字节的存储分配的地址。设备分配由 device_num 指定的设备拥有，位于该设备的设备内存中（如果存在）。通常，该分配只能由该设备访问，但可以复制到其他设备或主机分配的内存中。如果分配不成功，则返回空指针。 |
| void *omp_target_alloc_shared(size_t size, int device_num) | 返回长度为 size 字节的存储分配的地址。同一指针可用于在主机和指定设备上访问该内存。共享分配由主机和指定设备共享，并设计为在主机和设备之间迁移。如果分配不成功，则返回空指针。 |
| void *ompx_target_realloc(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存只能由指定设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_realloc_host(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存可由主机和所有受支持的设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_realloc_device(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存只能由指定设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_realloc_shared(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存可由主机和指定设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_aligned_alloc(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存只能由指定设备访问。 |
| void *ompx_target_aligned_alloc_host(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存可由主机和所有受支持的设备访问。 |
| void *ompx_target_aligned_alloc_device(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存只能由指定设备访问。 |
| void *ompx_target_aligned_alloc_shared(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存可由主机和指定设备访问。 |
| void *ompx_target_aligned_alloc_shared_with_hint(size_t align, size_t size, int access_hint, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐、并带有指定 access_hint 的设备内存。返回的内存可由主机和指定设备访问。access_hint 允许使用以下命名常量：<br>• ompx_mem_hint_read_mostly<br>• ompx_mem_hint_prefer_device<br>• ompx_mem_hint_non_atomic_mostly<br>• ompx_mem_hint_cached<br>• ompx_mem_hint_uncached |

<!-- ==== PAGE 694 ==== -->

### 目标卸载（Target Offload）

| 函数 | 描述 |
| --- | --- |
| int ompx_get_device_info(int devce_num, int info_id, size_t info_size, void *info_value, size_t *info_size_ret) | 返回 device_num 设备上 info_id 所请求的设备信息，结果放入返回参数 info_value 中。当 info_value 为 NULL 且 info_size 为 0 时，该函数在 info_size_ret 中返回所请求信息的正确大小。如果查询成功，函数返回零，否则返回非零值。以下列表显示了 info_id 允许的命名常量、它们预期的数据类型以及信息的简短描述。如果所请求的设备信息在后端不可用，该函数将失败并返回非零值：<br>• ompx_devinfo_ccs_id：int32_t：如果设备支持，则为计算命令流（CCS）ID。<br>• ompx_devinfo_eu_simd_width：uint32_t：物理 EU SIMD 宽度。<br>• ompx_devinfo_eus_per_subslice：uint32_t：每个子片（sub-slice）的 EU 数量。<br>• ompx_devinfo_global_mem_cache_size：uint64_t：缓存大小（字节）。<br>• ompx_devinfo_global_mem_size：uint64_t：设备可用的总内存大小（字节）。<br>• ompx_devinfo_local_mem_size：uint32_t：每个组的最大共享本地内存（字节）。<br>• ompx_devinfo_max_clock_frequency：uint32_t：最大时钟频率（MHz）。<br>• ompx_devinfo_max_mem_alloc_size：size_t：最大内存分配大小（字节）。<br>• ompx_devinfo_name：char *：设备名称。<br>• ompx_devinfo_num_eus：uint32_t：EU 总数。<br>• ompx_devinfo_num_slices：uint32_t：片（slice）的数量。<br>• ompx_devinfo_num_threads_per_eu：uint32_t：每个 EU 的线程数。<br>• ompx_devinfo_pci_id：uint32_t：来自 PCI 配置的设备 ID。<br>• ompx_devinfo_plugin_name：char *：卸载后端（offload backend）的名称。<br>• ompx_devinfo_subslices_per_slice：uint32_t：每个片的子片数量。<br>• ompx_devinfo_tile_id：int32_t：如果设备支持，则为瓦片（tile）ID。 |
| int ompx_get_num_subdevices(int device_num, int level) | 返回指定设备 ID（device_num）在给定级别（level）上支持的子设备（subdevice）数量。 |
| int ompx_target_register_host_pointer(void *ptr, size_t size, int device_num) | 注册指定的主机指针 ptr，以便在 ptr 与为 device_num 分配的设备指针之间进行高效的内存复制。如果成功，函数返回非零值，否则返回零。<br>**注意：** 此功能仅适用于 Linux。 |
| void ompx_target_unregister_host_pointer(void *ptr, int device_num) | 注销指定的主机指针 ptr。<br>**注意：** 此功能仅适用于 Linux。 |
| int ompx_target_prefetch_shared_mem(size_t num_ptrs, void **ptrs, size_t *sizes, int device_num) | 在设备 device_num 上预取指针列表（num_ptrs 和 ptrs）中指定的共享内存。如果成功，函数返回零，否则返回非零值。 |
| int ompx_get_device_from_ptr(const void *ptr) | 返回指定设备指针 ptr 分配所在的 OpenMP 设备编号。如果成功，函数返回有效的 OpenMP 设备编号，否则返回负数。 |

另请参阅
- openmp-stubs、Qopenmp-stubs 编译器选项
- OpenMP* 运行时库例程（OpenMP* Runtime Library Routines）
- OpenMP* 支持库（OpenMP* Support Libraries）

<!-- ==== PAGE 695 ==== -->

## OpenMP* 支持库（OpenMP* Support Libraries）

Intel® oneAPI DPC++/C++ 编译器为 OpenMP* 提供支持库。有几种库：

- 性能（Performance）：支持并行的 OpenMP 执行。
- 桩（Stubs）：支持 OpenMP 应用程序的串行执行。

每种库在 Linux* 操作系统上均可用于动态链接和静态链接。在 Windows* 操作系统上仅支持动态链接。

### 性能库（Performance Libraries）

要使用这些库，请指定 /Qopenmp（Windows*）或 -qopenmp（Linux*）选项。

使用 OpenMP 的选项适用于 Intel® 和非 Intel 微处理器，但这些选项在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。可能在 Intel® 微处理器上与非 Intel 微处理器上表现不同的主要、用户可见的 OpenMP 构造和功能列表包括：锁（内部和用户可见）、SINGLE 构造、屏障（显式和隐式）、并行循环调度、归约（reduction）、内存分配以及线程亲和性和绑定。

| 操作系统 | 动态链接 | 静态链接 |
| --- | --- | --- |
| Linux | libiomp5.so | libiomp5.a |
| Windows | libiomp5md.lib、libiomp5md.dll | 无 |

OpenMP 支持库中的许多例程在 Intel® 微处理器上比在非 Intel 微处理器上优化程度更高。

### 桩库（Stubs Libraries）

要使用这些库，请指定 /Qopenmp-stubs（Windows*）或 -qopenmp-stubs（Linux*）选项。这些选项允许你以串行模式编译 OpenMP 应用程序，并为 OpenMP 例程和扩展的 Intel 专用例程提供桩（stub）。

| 操作系统 | 动态链接 | 静态链接 |
| --- | --- | --- |
| Linux | libiompstubs5.so | libiompstubs5.a |
| Windows | libiompstubs5md.lib、libiompstubs5md.dll | 无 |

<!-- ==== PAGE 696 ==== -->

### 执行模式（Execution Modes）

编译器使你能够在运行时指定的不同执行模式下运行应用程序；这些库支持周转（turnaround）、吞吐量（throughput）和串行（serial）模式。使用 KMP_LIBRARY 环境变量在运行时选择模式。

| 模式 | 描述 |
| --- | --- |
| throughput（默认） | 吞吐量模式允许程序让出给其他正在运行的程序，并调整资源使用，以便在动态环境中高效执行。<br>在并行机器负载不恒定或作业流不可预测的多用户环境中，设计并调整为吞吐量可能更好。这可以最大限度地缩短同时运行多个作业的总时间。在此模式下，工作线程在等待更多并行工作时让出给其他线程。<br>完成并行区域的执行后，线程等待新的并行工作可用。经过一定时间后，它们停止等待并休眠。在更多并行工作可用之前，休眠允许处理器和资源被并行区域之间可能执行的非 OpenMP 线程代码或其他应用程序用于其他工作。<br>休眠前等待的时间量由 KMP_BLOCKTIME 环境变量或 kmp_set_blocktime() 函数设置。<br>如果你的应用程序包含在并行区域之间执行的非 OpenMP 线程代码，较小的 blocktime 值可能会提供更好的整体性能。如果线程仅保留用于 OpenMP 执行，则较大的 blocktime 值可能更合适，但可能会损害其他并发运行的 OpenMP 或线程应用程序。 |
| turnaround | 周转模式旨在保持并行计算中涉及的所有处理器处于活动状态，从而最小化单个作业的执行时间。在此模式下，工作线程主动等待更多并行工作，而不让出给其他线程（尽管它们仍受 KMP_BLOCKTIME 控制）。<br>在专用（批处理或单用户）并行环境中，所有处理器在整个运行期间都独占分配给程序，持续有效地使用所有处理器最为重要。<br>**注意：** 避免过度分配系统资源。如果指定了太多线程，或运行时可用处理器太少，就可能出现这种情况。<br>如果系统资源过度分配，此模式将导致性能不佳。如果发生这种情况，请使用吞吐量模式。 |
| serial | 串行模式强制并行应用程序作为单个线程运行。 |

另请参阅
- qopenmp、Qopenmp 编译器选项
- qopenmp-stubs、Qopenmp-stubs 编译器选项
- 受支持的环境变量（Supported Environment Variables）

<!-- ==== PAGE 697 ==== -->

### 使用 OpenMP* 库（Use the OpenMP* Libraries）

本节介绍从命令行设置和使用 OpenMP* 库所需的步骤。在 Windows 系统上，你还可以在 Microsoft Visual Studio* 开发环境中构建使用 OpenMP 库编译的应用程序。

有关 OpenMP 库使用的选项和库列表，请参阅 OpenMP 支持库（OpenMP Support Libraries）。

#### 设置环境（Set Up Environment）

设置你的环境以访问编译器，确保在链接期间可以获得相应的 OpenMP 库。

**Linux**

在 Linux 系统上，你可以 source 相应的脚本文件（setvars 文件）。

**Windows**

在 Windows 系统上，你可以执行相应的批处理（.bat）文件，或使用编译器程序文件夹中随附的、已设置好环境的命令行窗口。

在编译期间，确保编译时使用的 omp.h 版本是该编译器提供的版本。例如，使用 GCC 编译时，请使用 GCC 提供的 omp.h。

**注意：** 请注意，使用 GCC 或 Microsoft 编译器时，你可能无意中使用不适当的头文件或模块文件。为避免这种情况，请将头文件或模块文件复制到单独的目录中，并使用 -I 选项将其放入适当的包含路径。

如果程序使用的数据结构或类包含在 omp.h 文件中定义的数据类型成员，则使用这些数据结构的源文件都应使用相同的 omp.h 文件编译。

<!-- ==== PAGE 698 ==== -->

#### Linux 示例（Linux Examples）

本节展示在 Linux 上从命令行使用 Intel® oneAPI DPC++/C++ 编译器使用 OpenMP 的几个示例。

##### 编译并链接 OpenMP 库（Compile and Link OpenMP Libraries）

你可以使用 -qopenmp 选项通过一条命令编译应用程序并链接 Intel OpenMP 库。例如：

```
icpx -qopenmp hello.cpp
```

默认情况下，Intel® oneAPI DPC++/C++ 编译器对 OpenMP 库执行动态链接。要执行静态链接（不推荐），请添加选项 -qopenmp-link=static。选项 -qopenmp-link 控制链接器在 Linux 系统上使用静态还是动态 OpenMP 库（默认为 -qopenmp-link=dynamic）。有关动态和静态 OpenMP 库的更多信息，请参阅 OpenMP 支持库（OpenMP Support Libraries）。

##### 链接使用 GCC 或 Intel® oneAPI DPC++/C++ 编译器编译的 OpenMP 目标文件（Link OpenMP Object Files Compiled with GCC or Intel® oneAPI DPC++/C++ Compiler）

你可以将 icx/icpx 编译器与 gcc/g++ 编译器一起使用来编译应用程序的各个部分，并创建随后可以链接的目标文件（对象级互操作性）。

使用 gcc 或 g++ 编译器将应用程序与 Intel oneAPI DPC++/C++ 编译器 OpenMP 兼容库链接时，需要指定以下内容：

- 使用 -l 选项指定 Intel OpenMP 库名称
- 使用 -l 选项指定 Linux pthread 库
- 使用 -L 选项指定安装 Intel oneAPI DPC++/C++ 编译器的 Intel 库的路径

例如：

1. 使用 gcc 编译 foo.c 和 bar.c，并使用 -fopenmp 选项启用 OpenMP 支持：

```
gcc -fopenmp -c foo.c bar.c
```

选项 -c 在此步骤中防止链接。

2. 使用 gcc 编译器将应用程序目标代码与 Intel OpenMP 库链接：

```
gcc foo.o bar.o -liomp5 -lpthread -L<install_dir>/lib
```

其中 <install_dir> 是已安装 Intel OpenMP 库的位置。

或者，你可以使用 Intel oneAPI DPC++/C++ 编译器链接应用程序，这样就不需要指定 gcc -liomp5 选项、-L 选项和 -lpthread 选项。

例如：

1. 使用 gcc 编译 foo.c，并使用 gcc -fopenmp 选项启用 OpenMP：

```
gcc -fopenmp -c foo.c
```

<!-- ==== PAGE 699 ==== -->

2. 使用 icx 编译 bar.c，并使用 -qopenmp 选项启用 OpenMP：

```
icx -qopenmp -c bar.c
```

3. 使用 icx 编译器将生成的应用程序目标代码与 Intel OpenMP 库链接：

```
icx -qopenmp foo.o bar.o
```

##### 链接混合 C/C++ 与 Fortran 目标文件（Link Mixed C/C++ and Fortran Object Files）

你可以混用 C/C++ 和 Fortran 目标文件，并使用 GNU、GCC 或 Intel oneAPI DPC++/C++ 编译器链接 Intel OpenMP 库。

此示例展示使用 Intel oneAPI DPC++/C++ 编译器链接的混合 C 和 Fortran 源文件。考虑混合源文件 ibar.c、gbar.c 和 foo.f，其中主程序包含在 ibar.c 中：

1. 使用 icx 编译器编译 ibar.c：

```
icx -qopenmp -c ibar.c
```

2. 使用 gcc 编译器编译 gbar.c：

```
gcc -fopenmp -c gbar.c
```

3. 使用 ifx 编译器编译 foo.f：

```
ifx -qopenmp -c foo.f
```

4. 使用 icx 编译器链接生成的目标文件：

```
icx -qopenmp foo.o ibar.o gbar.o
```

如果主程序包含在 Fortran 文件 foo.f 中，则链接步骤必须由 ifx 编译器执行。

**注意：** 不要混用（Intel 编译器）创建的目标文件与 GNU Fortran 编译器（gfortran）创建的目标文件；相反，应使用 ifx 重新编译所有 Fortran 源文件，或使用 GNU Fortran 编译器重新编译所有 Fortran 源文件。GNU Fortran 编译器仅适用于 Linux 操作系统。

使用 GNU gfortran 编译器将应用程序与 Intel oneAPI DPC++/C++ 编译器 OpenMP 兼容库链接时，需要指定以下内容：

- 使用 -l 选项指定 Intel® OpenMP 兼容库名称和 Intel®irc 库
- 使用 -l 选项指定 Linux pthread 库
- 使用 -L 选项指定安装 Intel oneAPI DPC++/C++ 编译器的 Intel® 库的路径

不需要在链接行上指定 -fopenmp 选项。

<!-- ==== PAGE 700 ==== -->

例如，考虑混合源文件 ibar.c、gbar.c 和 foo.f：

1. 使用 icx 编译器编译 ibar.c：

```
icx -qopenmp -c ibar.c
```

2. 使用 GCC 编译器编译 gbar.c：

```
gcc -fopenmp -c gbar.c
```

3. 使用 gfortran 编译器编译 foo.f：

```
gfortran -fopenmp -c foo.f
```

4. 使用 gfortran 编译器将应用程序目标代码与 Intel OpenMP 库链接。链接命令中不需要指定 -fopenmp 选项：

组件目录布局示例：

```
gfortran foo.o ibar.o gbar.o -lirc -liomp5 -lpthread -lc -L<install_dir>/lib
```

统一目录布局示例：

```
gfortran foo.o ibar.o gbar.o -lirc -liomp5 -lpthread -lc -L<install_dir>/<toolkit_version>/lib
```

其中 <install_dir> 是已安装 Intel OpenMP 库的位置。

或者，你可以使用 Intel oneAPI DPC++/C++ 编译器链接应用程序目标代码，但需要在链接步骤中使用 -l 选项传递多个 gfortran 库。

此示例展示使用 icx 编译器链接的混合 C 和 GNU Fortran 源文件。考虑混合源文件 ibar.c 和 foo.f：

1. 使用 icx 编译器编译 C 源文件：

```
icx -qopenmp -c ibar.c
```

2. 使用 gfortran 编译 GNU Fortran 源文件：

```
gfortran -fopenmp -c foo.f
```

3. 使用 icx 链接生成的目标文件，并使用 -l 选项传递所需的 gfortran 库：

```
icx -qopenmp foo.o ibar.o -lgfortran -L<install_dir_of_gfortran_libraries>
```

<!-- ==== PAGE 701 ==== -->

#### Windows 示例（Windows Examples）

本节展示在 Windows 上从命令行使用 Intel® C++ 编译器使用 OpenMP 的几个示例。

##### 编译并链接 OpenMP 库（Compile and Link OpenMP Libraries）

你可以使用 /Qopenmp 选项通过一条命令编译应用程序并链接兼容库。默认情况下，Intel oneAPI DPC++/C++ 编译器对 OpenMP 库执行动态链接。

例如，要使用 Intel® C++ 编译器编译源文件 hello.cpp 并链接兼容库：

```
icx /MD /Qopenmp hello.cpp
```

使用 Microsoft Visual C++ 编译器时，应使用 Intel® OpenMP 兼容库链接。你需要避免链接 Microsoft OpenMP 运行时库（vcomp），并使用 /link 选项显式传递 Intel® OpenMP 兼容库名称作为链接器选项。例如：

```
cl /MD /openmp hello.cpp /link /nodefaultlib:vcomp libiomp5md.lib
```

##### 混用 Visual C++ 编译器或 Intel oneAPI DPC++/C++ 编译器编译的 OpenMP 目标文件（Mix OpenMP Object Files Compiled with Visual C++ Compiler or Intel oneAPI DPC++/C++ Compiler）

你可以将 Intel oneAPI DPC++/C++ 编译器与 Visual C++ 编译器一起使用来编译应用程序的各个部分，并创建随后可以链接的目标文件（对象级互操作性）。

例如：

1. 使用 Visual C++ 编译器编译 f1.c 和 f2.c，并使用 /openmp 选项启用 OpenMP 支持：

```
cl /MD /openmp /c f1.c f2.c
```

/c 在此步骤中防止链接。

2. 使用 icx 编译器编译 f3.c 和 f4.c，并使用 /Qopenmp 选项启用 OpenMP 支持：

```
icx /MD /Qopenmp /c f3.c f4.c
```

<!-- ==== PAGE 702 ==== -->

3. 使用 icx 编译器将生成的应用程序目标代码与 Intel C++ 编译器 OpenMP 库链接：

```
icx /MD /Qopenmp f1.obj f2.obj f3.obj f4.obj /Feapp /link /nodefaultlib:vcomp
```

/Fe 指定生成的可执行文件名。

或者，使用 Visual C++ 链接器将应用程序目标代码与兼容库 libiomp5md.lib 链接：

```
link f1.obj f2.obj f3.obj f4.obj /out:app.exe /nodefaultlib:vcomp libiomp5md.lib
```

##### 从 Visual Studio 使用 Intel OpenMP 库（Use Intel OpenMP Libraries from Visual Studio）

在 Windows 上运行时，你可以在 Visual C++ Visual Studio 开发环境中进行某些更改，以使用 Intel oneAPI DPC++/C++ 编译器和 Visual C++ 创建使用 Intel OpenMP 库的应用程序。

设置项目属性页（Property Pages）以指示 Intel OpenMP 运行时库位置：

1. 从主菜单打开项目的属性页：项目 > 属性（Project > Properties）（或右键单击项目名称并选择属性（Properties））。
2. 选择配置属性 > 链接器 > 常规 > 附加库目录（Configuration Properties > Linker > General > Additional Library Directories）。
3. 输入 Intel® 提供的编译器库的路径。例如：

```
<Intel_compiler_installation_path>\<version>\lib
```

在运行时使 Intel OpenMP 动态运行时库可访问；你必须指定相应的路径：

1. 从主菜单打开项目的属性页：项目 > 属性（Project > Properties）（或右键单击项目名称并选择属性（Properties））。
2. 选择配置属性 > 调试 > 环境（Configuration Properties > Debugging > Environment）。
3. 输入 Intel® 提供的编译器库的路径。例如：

```
C:\Program Files (x86)\Common Files\intel\Shared Libraries
```

将 Intel OpenMP 运行时库名称添加到链接器选项，并排除默认的 Microsoft OpenMP 运行时库：

1. 从主菜单打开项目的属性页：项目 > 属性（Project > Properties）（或右键单击项目名称并选择属性（Properties））。
2. 选择配置属性 > 链接器 > 命令行 > 附加选项（Configuration Properties > Linker > Command Line > Additional Options）。
3. 输入 OpenMP 库名称和 Visual C++ 链接器选项 /nodefaultlib:vcomp libiomp5md.lib。

另请参阅
- qopenmp、Qopenmp 编译器选项
- 使用 IPO（Using IPO）
- OpenMP 支持库（OpenMP Support Libraries）
- qopenmp-link、Qopenmp-link 编译器选项

<!-- ==== PAGE 703 ==== -->

## 线程亲和性接口（Thread Affinity Interface）

Intel® 运行时库能够将 OpenMP* 线程绑定到物理处理单元。该接口使用 KMP_AFFINITY 环境变量控制。根据系统（机器）拓扑、应用程序和操作系统的不同，线程亲和性可能对应用程序速度产生巨大影响。

线程亲和性将某些线程（虚拟执行单元）的执行限制在多处理器计算机中物理处理单元的子集上。根据机器的拓扑，线程亲和性可能对程序的执行速度产生巨大影响。

线程亲和性在 Windows* 系统以及内核支持线程亲和性的 Linux* 系统版本上受支持。

Intel OpenMP 运行时库能够将 OpenMP 线程绑定到物理处理单元。有三种类型的接口可用于指定此绑定，统称为 Intel OpenMP 线程亲和性接口（Intel OpenMP Thread Affinity Interface）：

- 高级亲和性接口（high-level affinity interface）使用环境变量确定机器拓扑，并根据 OpenMP 线程在机器中的物理位置将其分配给处理器。此接口完全由 KMP_AFFINITY 环境变量控制。
- 中级亲和性接口（mid-level affinity interface）使用环境变量显式指定哪些处理器（以整数 ID 标记）绑定到 OpenMP 线程。此接口与 GCC* GOMP_CPU_AFFINITY 环境变量兼容，但也可以使用 KMP_AFFINITY 环境变量调用。GOMP_CPU_AFFINITY 环境变量仅在 Linux 系统上受支持，但 Windows 或 Linux 系统上的用户可以使用 KMP_AFFINITY 环境变量提供的类似功能。
- 低级亲和性接口（low-level affinity interface）使用 API 使 OpenMP 线程能够调用 OpenMP 运行时库，以显式指定它们要在其上运行的处理器集合。此接口在性质上类似于 Linux 系统上的 sched_setaffinity 及相关函数，或 Windows 系统上的 SetThreadAffinityMask 及相关函数。

此外，你可以指定 KMP_AFFINITY 环境变量的某些选项以影响低级 API 接口的行为。例如，你可以将 KMP_AFFINITY 的亲和性类型设置为 disabled，这会禁用低级亲和性接口；或者你可以使用 KMP_AFFINITY 或 GOMP_CPU_AFFINITY 环境变量设置初始亲和性掩码，然后通过低级 API 接口检索该掩码。

本节使用以下术语：

- 机器上处理元素的总数称为操作系统线程上下文（OS thread context）的数量。
- 每个处理元素称为操作系统处理器（Operating System processor，OS proc）。
- 每个 OS 处理器都有一个与之关联的唯一整数标识符，称为 OS proc ID。
- 术语封装（package）指单核或多核处理器芯片。
- 术语 OpenMP 全局线程 ID（Global Thread ID，GTID）指唯一标识 Intel OpenMP 运行时库已知的所有线程的整数。首先初始化库的线程被赋予 GTID 0。在正常情况下，所有其他线程都由库创建，且没有嵌套并行时，将创建 nthreads-var - 1 个新线程，其 GTID 范围为 1 到 ntheads-var - 1，每个线程的 GTID 等于函数 omp_get_thread_num() 返回的 OpenMP 线程编号。

高级和中级接口严重依赖此概念。因此，它们在包含嵌套并行的程序中的实用性有限。低级接口不使用 GTID 概念，可用于包含任意数量并行级别的程序。

某些环境变量在 Intel® 微处理器和非 Intel 微处理器上均可用，但在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。

### KMP_AFFINITY 环境变量（The KMP_AFFINITY Environment Variable）

**注意：** 必须在第一个并行区域之前，或某些 API 调用（包括 omp_get_max_threads()、omp_get_num_procs() 以及下文低级亲和性 API（Low Level Affinity API）中所述的任何亲和性 API 调用）之前设置 KMP_AFFINITY 环境变量。

KMP_AFFINITY 环境变量使用以下一般语法：

```
KMP_AFFINITY=[<modifier>,...]<type>[,<permute>][,<offset>]
```

例如，要列出机器拓扑映射，请指定 KMP_AFFINITY=verbose,none，使用 verbose 修饰符和 none 类型。

下表描述了支持的特定参数。

| 参数 | 默认值 | 描述 |
| --- | --- | --- |
| modifier | noverbose、respect、granularity=core | 可选。由关键字和说明符组成的字符串。<br>• granularity=<specifier> 接受以下说明符：fine、thread、core、tile、die、module、l1_cache、l2_cache、l3_cache、node（也可使用 numa_domain）、group 和 socket<br>• norespect<br>• noverbose<br>• nowarnings<br>• noreset<br>• proclist={<proc-list>}<br>• respect<br>• verbose<br>• warnings<br>• reset<br><proc-list> 的语法在中级亲和性接口（mid-level affinity interface）中说明。<br>注意：在具有多个处理器组的 Windows 系统上，当进程亲和性掩码等于单个处理器组（Windows 上的默认设置）时，假定使用 norespect 亲和性修饰符。否则，使用 respect 亲和性修饰符。 |
| type | none | 必需字符串。指示要使用的线程亲和性。<br>• balanced<br>• compact<br>• disabled<br>• explicit<br>• none<br>• scatter<br>• logical（已弃用；改用 compact，但不带任何 permute 值）<br>• physical（已弃用；改用 scatter，可能带 offset 值）<br>logical 和 physical 类型已弃用，但为向后兼容仍受支持。 |
| permute | 0 | 可选。正整数。对 explicit、none 或 disabled 类型值无效。 |
| offset | 0 | 可选。正整数。对 explicit、none 或 disabled 类型值无效。 |

<!-- ==== PAGE 704 ==== -->

### 亲和性类型（Affinity Types）

类型（type）是唯一必需的参数。

**type = none（默认）**

不将 OpenMP 线程绑定到特定的线程上下文；但是，如果操作系统支持亲和性，编译器仍使用 OpenMP 线程亲和性接口确定机器拓扑。指定 KMP_AFFINITY=verbose,none 以列出机器拓扑映射。

**type = balanced**

将线程放置到单独的核上，直到所有核都至少有一个线程，类似于 scatter 类型。但是，当运行时必须在同一核上使用多个硬件线程上下文时，balanced 类型确保 OpenMP 线程编号彼此接近，而 scatter 不会这样做。此亲和性类型仅在单插槽系统上受 CPU 支持。

**注意：** OpenMP* 环境变量 OMP_PROC_BIND=spread 类似于 KMP_AFFINITY=balanced，并且在所有平台上都可用，包括多插槽 CPU 系统。

**type = compact**

指定 compact 会将 OpenMP 线程 <n>+1 分配给尽可能靠近放置第 <n> 个 OpenMP 线程的线程上下文的空闲线程上下文。例如，在拓扑映射中，节点离根越近，该节点在排序线程时的重要性就越大。

**type = disabled**

指定 disabled 会完全禁用线程亲和性接口。这迫使 OpenMP 运行时库的行为如同操作系统不支持亲和性接口一样。这包括低级 API 接口，例如 kmp_set_affinity 和 kmp_get_affinity，它们不起作用并将返回非零错误代码。

**type = explicit**

指定 explicit 会将 OpenMP 线程分配给通过使用 proclist= 修饰符显式指定的 OS proc ID 列表，此修饰符是此亲和性类型所必需的。请参阅显式指定 OS 处理器 ID（GOMP_CPU_AFFINITY、KMP_AFFINITY）。

**type = scatter**

指定 scatter 会将线程尽可能均匀地分布在整个系统上。scatter 与 compact 相反；因此在机器拓扑映射中排序时，节点的叶子最重要。

**已弃用的类型：logical 和 physical**

类型 logical 和 physical 已弃用，并可能在未来的版本中不再受支持。两者都为向后兼容提供支持。

对于 logical 和 physical 亲和性类型，单个尾随整数被解释为 offset（偏移）说明符，而不是 permute（置换）说明符。相比之下，对于 compact 和 scatter 类型，单个尾随整数被解释为 permute 说明符。

- 指定 logical 会将 OpenMP 线程分配到连续的逻辑处理器，这些处理器也称为硬件线程上下文。该类型等同于 compact，但不允许使用 permute 说明符。因此，KMP_AFFINITY=logical,n 等同于 KMP_AFFINITY=compact,0,n（无论是否存在 granularity=fine 修饰符，此等同关系均成立）。
- 指定 physical 会将线程分配到连续的物理处理器（核）。对于每个核只有一个线程上下文的系统，该类型等同于 logical。对于每个核存在多个线程上下文的系统，physical 等同于 permute 说明符为 1 的 compact；即 KMP_AFFINITY=physical,n 等同于 KMP_AFFINITY=compact,1,n（无论是否存在 granularity=fine 修饰符，此等同关系均成立）。

这种等同关系意味着当编译器对映射进行排序时，应将机器拓扑映射的最内层级别置换到最外层，大概就是线程上下文级别。此类型不支持 permute 说明符。

#### compact 与 scatter 类型示例（Examples of Types compact and scatter）

下图说明了具有两个处理器的机器的拓扑，每个处理器有两个核；此外，每个核都启用了 Intel® 超线程技术（Intel® Hyper-Threading Technology，Intel® HT Technology）。

下图还说明了在指定 KMP_AFFINITY=granularity=fine,compact 时 OpenMP 线程到硬件线程上下文的绑定。

<!-- ==== PAGE 705 ==== -->

在如上图所示的同一系统上指定 scatter，OpenMP 线程将被分配如下图所示的线程上下文，该图显示了指定 KMP_AFFINITY=granularity=fine,scatter 的结果。

#### permute 与 offset 组合（permute and offset Combinations）

对于 compact 和 scatter，都允许使用 permute 和 offset；但是，如果你只指定一个整数，编译器会将该值解释为 permute 说明符。permute 和 offset 的默认值都为 0。

permute 说明符控制在对机器拓扑映射排序时哪些级别最重要。permute 的值强制映射使指定数量的最重要级别变为最不重要，并反转重要性顺序。树的根节点不被视为排序操作的单独级别。

offset 说明符指示线程分配的起始位置。

下图说明了指定 KMP_AFFINITY=granularity=fine,compact,0,5 的结果。

考虑上一个示例中的硬件配置，运行一个在循环连续迭代之间表现出数据共享的 OpenMP 应用程序。因此，我们希望连续的线程绑定在一起，就像使用 KMP_AFFINITY=compact 那样，以便最大限度地减少通信开销、缓存行失效开销和页面抖动。

<!-- ==== PAGE 706 ==== -->

现在，假设应用程序还有若干并行区域没有使用所有可用的 OpenMP 线程。由于线程通常在未与同一核上另一个活动线程竞争资源的核上执行得更快，你可能希望避免将多个线程绑定到同一个核，而让其他核闲置。下图说明了使用 KMP_AFFINITY=granularity=fine,compact,1,0 作为设置的策略。

OpenMP 线程 n+1 绑定到尽可能靠近 OpenMP 线程 n 的线程上下文，但在不同的核上。一旦每个核都分配了一个 OpenMP 线程，后续的 OpenMP 线程按相同顺序分配给可用的核，但分配在不同的线程上下文上。

#### 亲和性类型的修饰符值（Modifier Values for Affinity Types）

修饰符是位于 type 之前的可选参数。如果你不指定修饰符，将自动使用 noverbose、respect 和 granularity=core 修饰符。

修饰符按从左到右的顺序解释，并且可能冲突。冲突的修饰符之后的修饰符被忽略。例如，指定 KMP_AFFINITY=verbose,noverbose,scatter 因此等同于设置 KMP_AFFINITY=verbose,scatter。

**modifier = noverbose（默认）**

不打印详细消息。

**modifier = verbose**

打印有关所支持亲和性的消息。这些消息包括关于封装数量、每个封装中的核数、每个核的线程上下文数以及 OpenMP 线程到物理线程上下文的绑定的信息。

关于将 OpenMP 线程绑定到物理线程上下文的信息以硬件线程上下文与操作系统（OS）处理器（proc）ID 之间映射的形式间接显示。每个 OpenMP 线程的亲和性掩码打印为一组 OS 处理器 ID。

例如，在具有两个处理器且禁用 Intel® 超线程技术（Intel® HT Technology）的双核系统上指定 KMP_AFFINITY=verbose,scatter，程序执行时会得到类似于以下的输出列表：

```
...
KMP_AFFINITY: Initial OS proc set respected: 0,1,2,3
KMP_AFFINITY: affinity capable, using hwloc.
KMP_AFFINITY: 4 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 1 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0
KMP_AFFINITY: pid 79739 tid 79739 thread 0 bound to OS proc set 0
KMP_AFFINITY: pid 79739 tid 79740 thread 2 bound to OS proc set 2
KMP_AFFINITY: pid 79739 tid 79741 thread 3 bound to OS proc set 3
KMP_AFFINITY: pid 79739 tid 79742 thread 1 bound to OS proc set 1
```

<!-- ==== PAGE 707 ==== -->

verbose 修饰符生成几条标准的一般性消息。下表总结了如何解读这些消息。

| 消息字符串 | 描述 |
| --- | --- |
| "affinity capable" | 指示所有组件（编译器、操作系统和硬件）都支持亲和性，因此可以进行线程绑定。 |
| "decoding x2APIC ids" | 指示通过将线程绑定到每个操作系统处理器并解码 cpuid 指令的输出来发现机器拓扑。 |
| "using hwloc" | 指示使用 Portable Hardware Locality* (hwloc) 库确定机器拓扑。 |
| "using /proc/cpuinfo" | 仅限 Linux。指示正在使用 cpuinfo 确定机器拓扑。 |
| "using flat" | 假定操作系统处理器 ID 等同于物理封装 ID。如果其他方法均无效，则使用此方法确定机器拓扑，但可能无法准确检测实际的机器拓扑。 |
| "uniform topology" | 机器拓扑映射是一个完整的树，任何级别都没有缺失的叶子。 |

接下来打印从操作系统处理器到线程上下文 ID 的映射。除非亲和性类型为 none，否则接下来打印 OpenMP 线程上下文 ID 的绑定。有关更多信息，请参阅确定机器拓扑（Determining Machine Topology）。

**modifier = granularity**

在启用 Intel® 超线程技术（Intel® HT Technology）的 Intel 处理器系统上，将 OpenMP 线程绑定到特定的封装和核通常会带来性能提升；但是，将每个 OpenMP 线程绑定到特定核上的特定线程上下文通常没有好处。

粒度（granularity）描述 OpenMP 线程允许在拓扑映射中浮动的最低级别。此修饰符支持以下附加说明符。

| 说明符 | 描述 |
| --- | --- |
| core | 默认。允许绑定到某个核的所有 OpenMP 线程在不同的线程上下文之间浮动。 |
| fine 或 thread | 最细的粒度级别。使每个 OpenMP 线程绑定到单个线程上下文。这两个说明符功能等效。 |
| tile、die、module、node（也可使用 numa_domain）、group、l1_cache、l2_cache、l3_cache、socket | 允许绑定到指定资源的所有 OpenMP 线程在代表该资源的硬件线程上下文之间浮动。例如，granularity=socket 允许绑定到某个插槽的所有 OpenMP 线程在代表该插槽的硬件线程之间移动。<br>注意：仅在机器拓扑中检测到 Intel® 混合技术（Intel® Hybrid Technology）时可用：core_type 或 core_efficiency |

<!-- ==== PAGE 708 ==== -->

在上一节中相同的双核双处理器系统上指定 KMP_AFFINITY=verbose,granularity=core,compact，但启用 Intel® 超线程技术（Intel® HT Technology），程序执行时会得到类似于以下的输出列表：

```
KMP_AFFINITY: Initial OS proc set respected: 0-7
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 8 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockects x 2 cores/socket x 2 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0
KMP_AFFINITY: OS proc 4 maps to socket 0 core 0 thread 1
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0
KMP_AFFINITY: OS proc 6 maps to socket 0 core 1 thread 1
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0
KMP_AFFINITY: OS proc 5 maps to socket 3 core 0 thread 1
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0
KMP_AFFINITY: OS proc 7 maps to socket 3 core 1 thread 1
KMP_AFFINITY: pid 40880 tid 40880 thread 0 bound to OS proc set 0,4
KMP_AFFINITY: pid 40880 tid 40881 thread 1 bound to OS proc set 0,4
KMP_AFFINITY: pid 40880 tid 40882 thread 2 bound to OS proc set 2,6
KMP_AFFINITY: pid 40880 tid 40883 thread 3 bound to OS proc set 2,6
KMP_AFFINITY: pid 40880 tid 40884 thread 4 bound to OS proc set 1,5
KMP_AFFINITY: pid 40880 tid 40885 thread 5 bound to OS proc set 1,5
KMP_AFFINITY: pid 40880 tid 40886 thread 6 bound to OS proc set 3,7
KMP_AFFINITY: pid 40880 tid 40887 thread 7 bound to OS proc set 3,7
```

上面的输出列表中显示了每个 OpenMP 线程的亲和性掩码，即该 OpenMP 线程绑定到的操作系统处理器集合。

<!-- ==== PAGE 709 ==== -->

下图说明了上述输出列表的机器拓扑映射以及 OpenMP 线程绑定。

相比之下，指定 KMP_AFFINITY=verbose,granularity=fine,compact 或 KMP_AFFINITY=verbose,granularity=thread,compact，程序执行时会将每个 OpenMP 线程绑定到单个硬件线程上下文：

```
KMP_AFFINITY: Initial OS proc set respected: 0-7
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 8 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 2 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0
KMP_AFFINITY: OS proc 4 maps to socket 0 core 0 thread 1
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0
KMP_AFFINITY: OS proc 6 maps to socket 0 core 1 thread 1
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0
KMP_AFFINITY: OS proc 5 maps to socket 3 core 0 thread 1
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0
KMP_AFFINITY: OS proc 7 maps to socket 3 core 1 thread 1
KMP_AFFINITY: pid 40895 tid 40895 thread 0 bound to OS proc set 0
KMP_AFFINITY: pid 40895 tid 40896 thread 1 bound to OS proc set 4
KMP_AFFINITY: pid 40895 tid 40897 thread 2 bound to OS proc set 2
KMP_AFFINITY: pid 40895 tid 40898 thread 3 bound to OS proc set 6
KMP_AFFINITY: pid 40895 tid 40899 thread 4 bound to OS proc set 1
KMP_AFFINITY: pid 40895 tid 40900 thread 5 bound to OS proc set 5
KMP_AFFINITY: pid 40895 tid 40901 thread 6 bound to OS proc set 3
KMP_AFFINITY: pid 40895 tid 40902 thread 7 bound to OS proc set 7
```

此示例的 OpenMP 到硬件上下文绑定已在第一个示例中说明。

指定 granularity=fine 将始终使每个 OpenMP 线程绑定到单个 OS 处理器。这等同于 granularity=thread，目前是最细的粒度级别。

<!-- ==== PAGE 710 ==== -->

**modifier = respect（默认）**

遵循进程的原始亲和性掩码，或者更具体地说，遵循初始化 OpenMP 运行时库的线程当前的亲和性掩码。Linux 和 Windows 上的行为不同：

- Linux：遵循初始化 OpenMP 运行时库的线程的亲和性掩码。
- Windows：遵循进程的原始亲和性掩码。

**注意：** 在具有多个处理器组的 Windows 系统上，当进程亲和性掩码等于单个处理器组（Windows 上的默认设置）时，norespect 亲和性修饰符是默认值。否则，respect 亲和性修饰符是默认值。

<!-- ==== PAGE 711 ==== -->

在之前示例中使用的同一系统上指定 KMP_AFFINITY=verbose,compact，并启用 Intel® 超线程技术（Intel® HT Technology），且以初始亲和性掩码 {4,5,6,7}（每个核上的线程上下文 1）调用库，会使编译器将机器建模为禁用 Intel® HT Technology 的双核双处理器系统。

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

因为机器上可访问的线程上下文有四个，默认情况下编译器为 OpenMP 并行构造创建了四个线程。

下图说明了在通过 OMP_NUM_THREADS=8 请求八个 OpenMP 线程的情况下，对应的机器拓扑映射和线程放置。

<!-- ==== PAGE 712 ==== -->

当使用本地 cpuid 信息确定机器拓扑时，并不总能区分不支持 Intel® 超线程技术（Intel® HT Technology）的机器和支持但已禁用的机器。因此，如果某一级别的元素（节点）没有兄弟节点，编译器不会在映射中包含该级别，但封装级别始终会被建模。如前所述，即使机器中只有一个封装，封装级别也始终会出现在拓扑映射中。

**modifier = norespect**

不遵循进程的原始亲和性掩码。将 OpenMP 线程绑定到所有操作系统处理器。
