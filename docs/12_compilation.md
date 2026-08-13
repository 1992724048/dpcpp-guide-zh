<!-- ==== PAGE 622 ==== -->


编译（Compilation）

| Pragma | 描述 | 与 GCC 兼容的 pragma |
| --- | --- | --- |
| weak | 将你输入的符号声明为弱符号（weak）。 | ✓ |

另请参阅
- Intel-specific Pragmas（Intel 专用 pragma）

### Zc compiler option

## 语法和语义错误（Syntactic and Semantic Errors）

编译器会将有关 C 或 C++ 的语法和语义误用信息以及出错的源代码行发送到 stderr。

这些错误消息会抑制包含错误的模块的目标代码生成并阻止链接，但允许解析继续进行以检测其他可能的错误。

以下是一些具有代表性的语法和语义消息：

```
expected ';' at end of declaration
unexpected type name 'b': expected expression
```

有关 Clang 诊断选项的列表，请参阅 Clang 中的 Diagnostic flags（诊断标志）。

# 编译（Compilation）

本节包含有关可能影响编译的功能的信息，例如环境变量以及配置文件的使用。

## 编译概述（Compilation Overview）

### 编译环境（Compilation Environment）

你可以通过组合以下方式来定制编译期间使用的环境：

- 配置文件（Configuration Files）
- 环境变量（Environment variables）
- 响应文件（Response Files）

你还可以通过为编译器添加额外的 include 目录来修改编译过程，以便在编译期间搜索这些目录。更多信息请参阅 Specify Compiler Files（指定编译器文件）。

### 默认编译器行为（Default Compiler Behavior）

Intel® oneAPI DPC++/C++ 编译器处理 C/C++ 和 SYCL 源文件。编译可分为以下几个主要阶段：

- 预处理（Preprocessing）
- 语义解析（Semantic parsing）
- 优化（Optimization）
- 代码生成（Code generation）
- 链接（Linking）

<!-- ==== PAGE 623 ==== -->


默认情况下，编译器执行前四个编译阶段，然后调用链接器执行链接阶段。默认链接器在 Linux 上为 ld，在 Windows 上为 link。

编译器的默认设置包括：

- 优化级别 O2（-O2）
- 浮点模型 = fast（-fp-model=fast）
- C 语言标准：C17
- C++ 语言标准：C++17
- C++ 运行时：
  - Linux：libstdc++，使用系统上安装的头文件和库
  - Windows：Microsoft Visual C++ (MSVC) 提供的头文件和库
- 启用 SVML 和特定接口以调用 Intel libirc 库

### 定制编译过程（Customize the Compilation Process）

Intel® oneAPI DPC++/C++ 编译器提供多种选项来定制编译。

#### 预处理（Preprocessing）

有多个选项可用于定制预处理。例如，你可以：

- 指定系统头文件和用户头文件的位置
- 指定宏（macros）
- 在预处理后停止编译过程
- 将预处理输出发送到 stdout

你可以选择使用自己的预处理器生成预处理文件，然后将其传递给编译器。

有关预处理选项的详细列表，请参阅 Preprocessor Options（预处理器选项）。

#### 编译（Compiling）

编译程序并非必须使用编译器选项，但可以使用它们来控制应用程序的不同方面，例如：

- 代码生成
- 优化
- 输出文件（类型、名称、位置）
- 链接属性
- 可执行文件的大小
- 可执行文件的速度

有关所有编译器选项的详细列表，请参阅 Compiler Options（编译器选项）。

#### 链接（Linking）

你可以使用 Intel 编译器调用链接器（默认方式）来执行链接阶段，也可以直接调用链接器。

> **注意：** 在 Linux 上，直接调用链接器需要明确了解需要链接哪些特定的系统和 Intel 库，因为它们需要直接传递给链接器。

要防止在编译时进行默认链接，请使用 -c（Linux）或 /c（Windows）选项。然后，你必须在编译命令行上显式传递生成的目标文件，编译器将创建最终二进制文件。

你可以向链接器传递选项以进一步控制链接阶段。更多信息请参阅 Pass Options to the Linker（向链接器传递选项）。

另请参阅
- Compiler Options（编译器选项）
- Specify Compiler Files（指定编译器文件）
- Preprocessor Options（预处理器选项）
- Pass Options to the Linker（向链接器传递选项）

## 支持的环境变量（Supported Environment Variables）

### 编译器编译时环境变量（Compiler Compile-Time Environment Variables）

下表显示了影响编译器的编译时环境变量：

<!-- ==== PAGE 624 ==== -->


| 编译时环境变量 | 描述 |
| --- | --- |
| CL (Windows*)<br>_CL_ (Windows) | 使用 CL 变量定义你最常使用的文件和选项。<br>**注意：** 你不能将 CL 环境变量设置为包含等号的字符串。你可以改用井号（#）。在此示例中，井号用作所分配字符串中等号（=）的替代：`SET CL=/Dtest#100` |
| ICXCFG | 指定使用 icx 调用编译器时用于定制编译的配置文件。用于替代默认配置文件。 |
| ICPXCFG | 指定使用 icpx 调用编译器时用于定制编译的配置文件。用于替代默认配置文件。 |
| __INTEL_PRE_CFLAGS<br>__INTEL_POST_CFLAGS | 指定要添加到编译命令行的一组编译器选项。<br>这是对编译器配置文件 icx.cfg 中已提供功能的扩展。<br>你可以使用 __INTEL_PRE_CFLAGS 在前缀位置插入命令行选项，或使用 __INTEL_POST_CFLAGS 在后缀位置插入命令行选项。命令行语法为：<br>`icx <PRE flags> <flags from configuration file> <flags from the compiler invocation> <POST flags>`<br>**注意：** 默认使用名为 icx.cfg（Linux* 或 Windows）或 icpx.cfg（Linux）的配置文件。该文件与编译器可执行文件位于同一目录。要使用其他位置的另一个配置文件，你可以使用 ICXCFG（Linux、Windows）或 ICPXCFG（Linux）环境变量来指定配置文件的目录和文件名。<br>驱动程序会发出警告，提示编译器因环境变量而覆盖了某个选项，但仅当你包含 -w3（Linux）或 /W5（Windows）选项时才会如此。 |

<!-- ==== PAGE 625 ==== -->


| 编译时环境变量 | 描述 |
| --- | --- |
| PATH | 指定系统搜索二进制可执行文件的目录。<br>**注意：** 在 Windows 上，这也会影响动态链接库（DLL）的搜索。 |
| TMP<br>TMPDIR<br>TEMP | 指定临时文件的位置。如果这些变量均未指定、不可写或找不到，编译器会将临时文件存储在 /tmp（Linux）或当前目录（Windows）中。<br>编译器按以下顺序搜索这些变量：TMP、TMPDIR 和 TEMP。<br>**注意：** 在 Windows 上，无法从 Visual Studio* 设置这些环境变量。 |
| LD_LIBRARY_PATH（Linux） | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到系统搜索共享对象（.so 文件）的目录中。 |
| INCLUDE（Windows） | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到 C 和 C++ 编译的 include 路径列表中。 |
| LIB（Windows） | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到编译器和链接器使用的所有库的目录中。 |

#### GNU 环境变量与扩展（GNU Environment Variables and Extensions）

| 编译时环境变量 | 描述 |
| --- | --- |
| CPATH | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到 C 和 C++ 编译的用户 include 路径列表中。 |
| C_INCLUDE_PATH | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到 C 编译的系统 include 路径列表中。 |
| CPLUS_INCLUDE_PATH | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到 C++ 编译的系统 include 路径列表中。 |
| DEPENDENCIES_OUTPUT（Linux） | 指定如何基于编译器处理的非系统头文件为 make 输出依赖项。依赖项输出中会忽略系统头文件。 |
| GCC_EXEC_PREFIX（Linux） | 为链接器（ld）和汇编器（as）指定替代名称。 |
| LIBRARY_PATH（Linux） | 指定由 PATH_SEPARATOR 分隔的一系列目录路径，添加到编译器和链接器使用的所有库的目录中。 |
| SUNPRO_DEPENDENCIES（Linux） | 此变量与 DEPENDENCIES_OUTPUT 相同，区别在于不会忽略系统头文件。 |

<!-- ==== PAGE 626 ==== -->


> **注意：** 对于接受路径序列的环境变量，路径由平台相关的字符 PATH_SEPARATOR 分隔。分隔符在 Linux 上为冒号（:），在 Windows 上为分号（;）。

### 编译器运行时环境变量（Compiler Runtime Environment Variables）

下表总结了在运行时被识别的编译器环境变量：

| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| CL_CONFIG_CPU_EXPENSIVE_MEM_OPT | 0 | 一个位图，指示已启用的高代价内存优化。这些优化可能导致更多的即时（JIT）编译时间，但会带来一些性能收益。<br>**注意：** 目前只有最低有效位可用。<br>可用位：使用 0 表示 OpenCL™ 地址空间别名分析。 |
| CL_CONFIG_CPU_FORCE_LOCAL_MEM_SIZE | 32KB | 强制将 CPU 设备的 CL_DEVICE_LOCAL_MEM_SIZE 设为给定值。该值需带单位设置，例如：8MB、8192KB、8388608B。<br>**注意：** 你必须以足够的栈大小编译主机应用程序。建议将栈大小设置为本地内存大小的两倍，以覆盖可能的应用程序和 OpenCL™ Runtime 开销。 |
| CL_CONFIG_CPU_FORCE_PRIVATE_MEM_SIZE | 32KB | 强制将 CPU 设备的 CL_DEVICE_PRIVATE_MEM_SIZE 设为给定值。该值必须包含单位；例如：8MB、8192KB、8388608B。<br>**注意：** 你必须以足够的栈大小编译主机应用程序。 |
| CL_CONFIG_CPU_STREAMING_ALWAYS | FALSE | 控制是否使用非临时（non-temporal）指令。 |
| DPCPP_CPU_CU_AFFINITY | 未设置 | 将线程亲和性设置为 CPU。取值及含义如下：<br>• Close：线程按顺序固定到可用核心的 CPU 核心上。<br>• Spread：线程分散到可用核心上。<br>• Master：线程与主线程（master）放在相同的核心上。如果设置了 DPCPP_CPU_CU_AFFINITY，主线程也会被固定；否则主线程不会被固定。<br>此环境变量类似于 OpenMP* 使用的 OMP_PROC_BIND 变量。 |
| DPCPP_CPU_NUM_CUS | 未设置。由 Intel® oneAPI Threading Building Blocks（oneTBB）确定。 | 设置用于内核（kernel）执行的线程数。<br>为避免过度订阅（over subscription），DPCPP_CPU_NUM_CUS 的最大值应为硬件线程数。如果 DPCPP_CPU_NUM_CUS 为 1，则所有工作组（workgroup）由单个线程顺序执行，这对调试很有用。<br>此环境变量类似于 OpenMP 使用的 OMP_NUM_THREADS 变量。 |

<!-- ==== PAGE 627 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| DPCPP_CPU_PLACES | cores | 指定设置亲和性的位置（places）。取值为：{ sockets \| numa_domains \| cores \| threads }。<br>此环境变量类似于 OpenMP 使用的 OMP_PLACES 变量。<br>如果值为 numa_domains，则使用 oneTBB NUMA API。这类似于 OpenMP 5.1 规范中的 OMP_PLACES=numa_domains。oneTBB 任务竞技场（task arena）绑定到非一致内存访问（NUMA）节点，SYCL nd_range 均匀分布到任务竞技场。<br>将 DPCPP_CPU_PLACES 与 DPCPP_CPU_CU_AFFINITY 一起使用。 |
| DPCPP_CPU_SCHEDULE | dynamic | 指定调度器调度工作组的算法。目前，使用 OpenCL™ CPU 驱动程序时，Data Parallel C++（DPC++）使用 oneTBB 进行调度。该值选择 oneTBB 调度器使用的 partitioner。取值及含义如下：<br>• dynamic：oneTBB auto_partitioner。执行充分的分割以平衡负载。<br>• affinity：oneTBB affinity_partitioner。通过选择将子范围（subrange）映射到工作线程来改善 auto_partitioner 的缓存亲和性。<br>• static：oneTBB static_partitioner。尽可能均匀地将范围迭代分布到工作线程之间。oneTBB partitioner 依靠 grain-size（粒度）来控制分块。默认 grain-size 为 1，表示每个工作组都可以独立执行。 |
| GOMP_CPU_AFFINITY（Linux） | 亲和性已禁用 | Intel OpenMP 兼容库识别的 GNU 扩展。指定操作系统处理器 ID 列表。<br>你必须在第一个并行区域之前或某些 API 调用（包括 omp_get_max_threads()、omp_get_num_procs() 和任何亲和性 API 调用）之前设置此环境变量。有关此环境变量的详细信息，请参阅 Thread Affinity Interface（线程亲和性接口）。 |
| GOMP_STACKSIZE（Linux） | 请参阅 OMP_STACKSIZE 的描述 | Intel OpenMP 兼容库识别的 GNU 扩展。与 OMP_STACKSIZE 相同。KMP_STACKSIZE 覆盖 GOMP_STACKSIZE，而 GOMP_STACKSIZE 覆盖 OMP_STACKSIZE。 |
<!-- ==== PAGE 628 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| KMP_AFFINITY | noverbose,warnings,noreset,respect,granularity=core,none（Linux）<br>noverbose,warnings,noreset,norespect,granularity=group,compact,0,0（Windows，多处理器组） | 使运行时库能够将线程绑定到物理处理单元。<br>你必须在第一个并行区域或某些 API 调用（包括 omp_get_max_threads()、omp_get_num_procs() 和任何亲和性 API 调用）之前设置此环境变量。有关此环境变量的详细信息，请参阅 Thread Affinity Interface（线程亲和性接口）。<br>**注意：** 在具有多个处理器组的 Windows 上，当进程亲和性掩码等于单个处理器组（这是 Windows 上的默认设置）时，假定使用 norespect 亲和性修饰符。否则，使用 respect 亲和性修饰符。 |
| KMP_ALL_THREADS | 无强制限制 | 限制 OpenMP 程序中同时执行的线程数。如果达到此限制，且另一个原生操作系统线程遇到 OpenMP API 调用或结构，程序可能会以错误消息中止。<br>如果在 OpenMP 并行区域开始时达到此限制，可能会生成一次性警告消息，指示团队中的线程数已减少，但程序将继续执行。<br>此环境变量仅用于使用 [q 或 Q]openmp 编译器选项编译的程序。 |
| KMP_BLOCKTIME | 检测到 Intel® Hybrid Technology 时：0 毫秒<br>所有其他情况：200 毫秒 | 设置线程在完成并行区域执行后、进入睡眠之前应忙等（busy-wait）的时间。<br>使用可选字符后缀：us（微秒）或 ms（毫秒）来指定单位。<br>未指定字符后缀时，假定单位为毫秒。<br>指定 infinite 表示无限等待时间。<br>相关环境变量：KMP_LIBRARY 环境变量。 |
| KMP_CPUINFO_FILE | 无（None） | 指定包含机器拓扑描述文件的替代文件名。该文件必须与 /proc/cpuinfo 采用相同格式。 |
| KMP_DETERMINISTIC_REDUCTION | FALSE | 启用（TRUE）或禁用（FALSE）使用特定顺序的归约（reduction）操作来实现 OpenMP 并行区域的 reduction 子句。其效果是：对于给定数量的线程、给定的并行区域、给定的数据集和归约操作，为 OpenMP reduction 子句执行的浮点归约每次运行都会得到一致的浮点结果，因为舍入误差相同。<br>**注意：** 编译时，你必须设置以下选项以确保行为正确：<br>• Linux：-fp-model precise<br>• Windows：-fp:precise |

<!-- ==== PAGE 629 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| KMP_DYNAMIC_MODE | Thread Composability Manager 库可用时：tcm<br>所有其他情况：thread_limit | 当 OMP_DYNAMIC=TRUE 时，选择用于确定并行区域所用线程数的方法。可能的值：<br>• tcm：从 Thread Composability Manager（线程可组合性管理器）请求线程。<br>• load_balance：尽量避免使用超过机器上可用执行单元的线程数。<br>• thread_limit：尽量避免使用超过机器上总执行单元的线程数。 |
| KMP_HIDDEN_HELPER_AFFINITY（Linux） | noverbose,warnings,granularity=core,none | 使运行时库能够将隐藏辅助线程（hidden helper thread）绑定到物理处理单元。<br>你必须在第一个隐藏辅助任务、并行区域或某些 API 调用（包括 omp_get_max_threads()、omp_get_num_procs() 和任何亲和性 API 调用）之前设置此环境变量。有关此环境变量的详细信息，请参阅 Thread Affinity Interface（线程亲和性接口）。<br>此环境变量的语法与 KMP_AFFINITY 等效，区别在于此环境变量不支持 reset/noreset 和 respect/norespect 修饰符。 |
| KMP_HOT_TEAMS_MAX_LEVEL | 1 | 设置线程团队保持 hot（热）状态的最大嵌套级别。<br>**注意：** hot team 是经过优化以便后续并行区域更快复用的线程团队。在 hot team 中，线程保持就绪状态以执行下一个并行区域；与此相反，cold team（冷团队）在每个并行区域之后被释放，其线程进入公共线程池。<br>对于 2 及以上的值，应启用嵌套并行（nested parallelism）。 |
| KMP_HOT_TEAMS_MODE | 0 | 指定当 hot team 中的线程数减少时的运行时行为。<br>可能的值：<br>• 0：多余线程被释放并放入公共线程池。<br>• 1：多余线程保留在团队中作为储备，以便在后续并行区域中更快地复用。 |
<!-- ==== PAGE 630 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| KMP_HW_SUBSET | 如果省略，默认值为使用所有可用的硬件资源。 | 为硬件拓扑层次结构指定可用硬件资源的子集。<br>该子集按从上到下、每个上层单元中的单元数来指定。例如，它可以指定与 OpenMP 应用程序一起使用的插槽（socket，顶层单元）数量、每个插槽的核心数以及每个核心的线程数。它是编写复杂的显式亲和性设置或受限进程亲和性掩码的便捷替代方案。<br>你还可以指定偏移值来设置使用哪些资源。可用时，你可以指定属性（attribute）来选择不同的资源子集。<br>当 KMP_TOPOLOGY_METHOD=hwloc 时，可以使用扩展语法。根据检测到的资源，你可能能够指定其他资源，例如 NUMA 节点和共享某些缓存级别的硬件资源组。<br>**基本语法注意事项**<br>`[:][num_units]ID[@offset][:attribute] [,[num_units]ID[@offset][:attribute]...]`<br>• 可以在语法开头指定可选冒号（:）以指定显式硬件子集。默认为隐式硬件子集。<br>• num_units 可以是正整数（请求精确数量的资源），也可以是星号（*，表示使用该层的所有可用资源，例如使用每个插槽的所有核心）。如果未指定 num_units，则假定为星号（*）语义。<br>• ID 是以下受支持 ID 之一。ID 不区分大小写：<br>　• C：num_units 指定每个裸片（die，如果有）或每个插槽的请求核心数。<br>　• D：num_units 指定每个插槽的请求裸片数。<br>　• S：num_units 指定请求的插槽数。<br>　• T：num_units 指定每个核心的请求硬件线程数。<br>• offset 是要跳过的单元数（可选）。<br>• attribute 是用于区分特定层资源的属性（可选）。<br>这仅适用于具有 Intel® Hybrid Technology 的机器上的核心层。用户可用的属性有：<br>　• 核心类型（Core type）：intel_atom 或 intel_core<br>　• 核心效率（Core efficiency）：指定为 effnum，其中 num 是 0 到机器拓扑中检测到的核心效率数减一之间的数字。例如：eff0。效率数字越大，核心性能越高。核心效率的数量可能多于核心类型，可通过设置 KMP_AFFINITY=verbose 查看。<br>**注意：** 硬件缓存可以指定为一个单元，例如 L2 表示 L2 缓存，或 LL 表示最后一级缓存（last level cache）。<br>**使用 KMP_TOPOLOGY_METHOD=hwloc 的扩展语法注意事项**<br>如果检测到，可以指定其他 ID。例如：<br>• N：num_units 指定每个上层单元（例如：每个插槽）的请求 NUMA 节点数。<br>• TI：num_units 指定每个上层单元（例如：每个 NUMA 节点）使用的请求瓦片（tile）数。<br>当在 KMP_HW_SUBSET 中指定任何 numa 或 tile 单元时，KMP_TOPOLOGY_METHOD 会自动设置为 hwloc，因此无需显式设置它。<br>对于显式硬件子集，如果子集中省略了运行时检测到的一个或多个拓扑层，则会忽略这些拓扑层。子集中仅使用显式指定的拓扑层。<br>对于隐式硬件子集，意味着插槽、核心和线程拓扑类型应包含在子集中。其他拓扑层不会隐式包含，如果未在子集中指定则会被忽略。由于插槽、核心和线程拓扑类型始终包含在隐式硬件子集中，因此当它们被省略时，假定应使用该类型的所有可用资源。隐式硬件子集是默认设置。<br>运行时库会打印警告，并且在以下情况下忽略 KMP_HW_SUBSET 的设置：<br>• 指定了资源，但所选的拓扑检测方法不支持检测该资源，和/或<br>• 资源被指定了两次。如果属性可以区分该资源，则此条件存在例外。<br>• 属性在不可用、未在机器拓扑中检测到或相互冲突时被使用。<br>如果 OpenMP 亲和性被设置为禁用，此变量不生效。 |

<!-- ==== PAGE 631 ==== -->


**隐式硬件子集示例：**

- `2s,4c,2t`：使用前 2 个插槽（s0 和 s1）、每个插槽的前 4 个核心（c0 - c3）以及每个核心的前 2 个线程。
- `2s@2,4c@8,2t`：跳过前 2 个插槽（s0 和 s1）并使用接下来的 2 个插槽（s2-s3），跳过前 8 个核心（c0-c7）并在每个插槽上使用接下来的 4 个核心（c8-c11），并且每个核心使用前 2 个线程。

<!-- ==== PAGE 632 ==== -->


- `5C@1,3T`：使用所有可用插槽，跳过第一个核心并使用接下来的 5 个核心，并且每个核心使用前 3 个线程。
- `1T`：使用所有插槽上的所有核心，每个核心 1 个线程。
- `1s, 1d, 1n, 1c, 1t`：使用 1 个插槽、每个插槽 1 个裸片、每个裸片 1 个 NUMA 节点、每个 NUMA mode 1 个核心、每个核心 1 个线程，最终使用单个硬件线程。
- `4c:intel_atom,5c:intel_core`：使用所有可用插槽，并在每个插槽上使用前 4 个 Intel Atom® 处理器核心和前 5 个 Intel® Core™ 处理器核心。
- `2c:eff0,3c:eff1`：使用所有可用插槽，并在每个插槽上使用前 2 个效率为 0 的核心和前 3 个效率为 1 的核心。

**显式硬件子集示例：**

- `:2s,6t`：精确使用前两个插槽，每个插槽 6 个线程。
- `:1t@7`：跳过前 7 个线程（t0-t6），精确使用一个线程（t7）。
- `:5c,1t`：精确使用前 5 个核心（c0-c4）和每个核心上的第一个线程。

要查看设置的结果，你可以在 KMP_AFFINITY 环境变量中指定 verbose 修饰符。

OpenMP 运行时库将把应用 KMP_HW_SUBSET 设置前后所发现硬件拓扑的信息输出到 stderr 流。

`KMP_HW_SUBSET=1N,1L2,1L1,1T` 会向 stderr 输出各种 verbose 信息，包括以下关于应用 KMP_HW_SUBSET 前后所发现硬件拓扑的行：

- `Info #191: KMP_AFFINITY: 1 socket x 4 NUMA domains/socket x 8 tiles/NUMA domain x 2 cores/tile x 4 threads/core. (64 total cores)`
- `Info #191: KMP_HW_SUBSET 1 socket x 1 NUMA domain/socket x 1 tile/NUMA domain x 1 core/tile x 1 thread/core (1 total cores)`

| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| KMP_INHERIT_FP_CONTROL | TRUE | 启用（TRUE）或禁用（FALSE）在每个并行区域开始时将主线程的浮点控制设置复制到 OpenMP 工作线程的浮点控制设置。 |
| KMP_LIBRARY | throughput | 选择 OpenMP 运行时库的执行模式。此变量的取值为 serial、turnaround 或 throughput。 |
| KMP_PLACE_THREADS | n/a | 已弃用；请改用 KMP_HW_SUBSET。 |
| KMP_SETTINGS | FALSE | 启用（TRUE）或禁用（FALSE）在程序执行期间打印 OpenMP 运行时库环境变量。将打印两个变量列表：<br>• 用户定义的环境变量设置。<br>• OpenMP 运行时库使用的变量的有效值。 |
<!-- ==== PAGE 633 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| KMP_STACKSIZE | 4m | 设置为每个 OpenMP 线程分配的字节数，用作其私有栈。<br>推荐大小为 16m。<br>使用可选后缀来指定字节单位或指定单位：<br>• B（bytes，字节）<br>• G（Gigabytes，千兆字节）<br>• K（Kilobytes，千字节）<br>• M（Megabytes，兆字节）<br>• T（Terabytes，太字节）<br>如果指定的值不带后缀，则假定字节单位为 K（千字节）。<br>KMP_STACKSIZE 覆盖 GOMP_STACKSIZE，而 GOMP_STACKSIZE 覆盖 OMP_STACKSIZE。 |
| KMP_TOPOLOGY_METHOD | all | 强制 OpenMP 使用特定的机器拓扑建模方法。可能的值有：<br>• all：让 OpenMP 根据平台以及可能的其他环境变量设置选择最合适的拓扑方法。<br>• cpuid_leaf31：按 cpuid 指令的 leaf 31 规定解码 APIC 标识符。<br>• cpuid_leaf11：按 cpuid 指令的 leaf 11 规定解码 APIC 标识符。<br>• cpuid_leaf4：按 cpuid 指令的 leaf 4 规定解码 APIC 标识符。<br>• cpuinfo：如果未指定 KMP_CPUINFO_FILE，则强制 OpenMP 解析 /proc/cpuinfo 来确定拓扑（仅限 Linux）。如果按上述方式指定了 KMP_CPUINFO_FILE，OpenMP 会使用它。<br>• group（仅限 Windows）：将机器建模为 2 级映射，级别 0 指定组中的不同处理器，级别 1 指定不同的组。<br>　**注意：** 对 group 的支持现已弃用，将在未来的版本中移除。请改用 all。<br>• flat：将机器建模为处理器的扁平（线性）列表。<br>• hwloc：像 hwloc 库那样对机器建模。此模型最详细，包括但不限于：NUMA 节点、封装（package）、核心、硬件线程、缓存和 Windows 处理器组。 |

<!-- ==== PAGE 634 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| KMP_USER_LEVEL_MWAIT | FALSE | 启用（TRUE）或禁用（FALSE）使用用户级 mwait 作为将等待线程置入睡眠的替代方案（如果可用，通过 ring3 或 WAITPKG）。 |
| KMP_VERSION | FALSE | 启用（TRUE）或禁用（FALSE）在程序执行期间打印 OpenMP 运行时库版本信息。 |
| KMP_WARNINGS | TRUE | 启用（TRUE）或禁用（FALSE）在程序执行期间显示来自 OpenMP 运行时库的警告。 |
| LIBOMPTARGET_DEBUG | 0 | 控制是否显示来自卸载（offload）运行时的调试信息。可能的值：<br>• 0：禁用。<br>• 1：显示插件操作的基本调试信息，例如设备检测、内核编译、内存复制操作、内核调用以及其他依赖插件的操作。<br>• 2：除了值 1 显示的信息外，还显示调用了哪些 GPU 运行时 API 函数以及使用了哪些参数。 |
| LIBOMPTARGET_DEVICES | DEVICE | 控制如果设备支持子设备，如何向用户暴露子设备或子-子设备。可能的值：<br>• DEVICE \| device：仅将顶级设备报告为 OpenMP 设备，并且支持 subdevice 子句。<br>• SUBDEVICE \| subdevice：仅将第一级子设备报告为 OpenMP 设备，使用 subdevice 子句时程序中止。<br>• SUBSUBDEVICE \| subsubdevice：仅将第二级子设备报告为 OpenMP 设备，使用 subdevice 子句时程序中止。 |
| LIBOMPTARGET_DEVICETYPE | GPU | 选择 target 区域卸载到的设备类型。可能的值：<br>• GPU \| gpu：使用 GPU 设备。<br>• CPU \| cpu：使用 CPU 设备。<br>卸载插件对设备类型的支持：<br>• Level Zero 卸载插件仅支持 GPU 类型。<br>• OpenCL™ 卸载插件同时支持 GPU 和 CPU 类型。<br>• X86_64 卸载插件忽略此变量。 |
| LIBOMPTARGET_DYNAMIC_MEMORY_SIZE | 1 | 设置预分配内存的大小（以 MB 为单位），用于满足设备上的内核内（in-kernel）malloc 调用。<br>可能的值：非负整数。 |
| LIBOMPTARGET_INFO | 0 | 控制是否显示来自卸载运行时的基本卸载信息。可能的值：<br>• 0：禁用。<br>• 1：在进入 OpenMP 设备内核时打印所有数据参数。<br>• 2：指示映射地址何时已存在于设备映射表中。<br>• 4：如果目标卸载失败，转储设备指针映射的内容。<br>• 8：指示设备映射表中的条目何时被更改。<br>• 32：指示数据何时被复制到设备或从设备复制。 |

<!-- ==== PAGE 635 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| LIBOMPTARGET_LEVEL_ZERO_COMMAND_MODE | async | 当通过设置 LIBOMPTARGET_LEVEL_ZERO_USE_IMMEDIATE_COMMAND_LIST=all 完全启用立即命令列表（immediate command list）时，确定 target 区域中每个命令的执行方式。<br>此变量对集成设备（integrated device）没有影响。<br>可能的值：<br>• sync：主机等待当前提交的命令完成。<br>• async：主机不等待命令完成，同步在需要时稍后进行。<br>• async_ordered：与 async 相同，但命令执行是有序的。 |
| LIBOMPTARGET_LEVEL_ZERO_COMPILATION_OPTIONS | n/a | 在构建原生 target 程序二进制文件时传递额外的构建选项。<br>可能的值：有效的 Level Zero 模块构建选项。 |
| LIBOMPTARGET_LEVEL_ZERO_DEFAULT_TARGET_MEM | DEVICE | 选择 omp_target_alloc 例程返回的内存类型。可能的值：<br>• DEVICE \| device：返回的内存类型为设备类型。设备拥有内存，数据移动是显式的。<br>• SHARED \| shared：返回的内存类型为共享类型。主机和设备共享内存所有权，数据移动是隐式的。<br>• HOST \| host：返回的内存类型为主机类型。主机拥有内存，数据移动是隐式的。 |
<!-- ==== PAGE 636 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| LIBOMPTARGET_LEVEL_ZERO_MEMORY_POOL | 相当于 device,1,4,256,host,1,4,256,shared,8,4,256 | 控制内存池配置。可能的值：<br>• 0：禁用内存池的使用。<br>• `<PoolInfoList>=<PoolInfo>[,<PoolInfoList>]`<br>• `<PoolInfo>=<MemType>[,<AllocMax>[,<Capacity>[,<PoolSize>]]]`<br>• <MemType> 为 all、device、host 或 shared<br>• <AllocMax> 为正整数或空<br>• <Capacity> 为正整数或空<br>• <PoolSize> 为正整数或空<br><PoolInfoList> 控制可复用内存池的配置方式。内存池是一系列内存块的列表，可以从单个块中提供至少 <Capacity> 次、大小不超过 <AllocMax> 的分配，总大小不超过 <PoolSize>。<br>当 <PoolInfoList> 仅包含 {device, host, shared} 配置的子集时，未指定的内存类型使用默认配置，并且可以通过为该内存类型的 <AllocMax> 指定 0 来禁用特定内存类型的内存池。<br>示例：<br>• `all,2,8,1024`：为所有内存类型启用内存池，可从从 Level Zero 分配的单个块中分配最多八个 2MB 块，允许的总池大小为 1GB。<br>• `device,1,4,512`：为设备内存类型启用内存池，可从从 Level Zero 分配的单个块中分配最多四个 1MB 块，允许的总池大小为 512MB。默认配置控制其他内存类型的分配。 |
| LIBOMPTARGET_LEVEL_ZERO_STAGING_BUFFER_SIZE | 16 | 设置暂存缓冲区（staging buffer）大小（以 KB 为单位）。暂存缓冲区用于主机与设备之间的复制操作，作为两步复制操作的临时存储。该缓冲区仅用于独立设备（discrete device）。<br>可能的值：非负整数，其中 0 禁用暂存缓冲区的使用。 |
| LIBOMPTARGET_LEVEL_ZERO_USE_COPY_ENGINE | all | 控制如果设备支持复制引擎（copy engine），如何使用复制引擎进行数据传输。可能的值：<br>• 0 \| F \| f：禁用复制引擎的使用。<br>• main：仅启用主复制引擎（如果设备支持）。<br>• link：仅启用链路复制引擎（如果设备支持）。<br>• all：启用所有复制引擎（如果设备支持）。 |
| LIBOMPTARGET_LEVEL_ZERO_USE_IMMEDIATE_COMMAND_LIST | Xe HPC 设备：all<br>所有其他情况：0 | 启用或禁用使用立即命令列表进行计算和/或内存复制操作。可能的值：<br>• 0 \| F \| f：禁用。<br>• compute：仅对计算启用。<br>• copy：仅对复制操作启用。<br>• all：对计算和复制操作都启用。 |
| LIBOMPTARGET_OPENCL_COMPILATION_OPTIONS | n/a | 在从 SPIR-V* target 映像编译 target 程序时传递额外的编译选项。<br>可能的值：有效的 OpenCL™ 编译选项。 |
| LIBOMPTARGET_OPENCL_LINKING_OPTIONS | n/a | 在链接 target 程序时传递额外的链接选项。<br>可能的值：有效的 OpenCL™ 链接选项。 |
| LIBOMPTARGET_PLUGIN | LEVEL_ZERO | 指定卸载 target 区域时使用哪个卸载插件。可能的值：<br>• LEVEL_ZERO \| LEVEL0 \| level_zero \| level0：使用 Intel® oneAPI Level Zero（Level Zero）卸载插件。<br>• OPENCL \| opencl：使用 OpenCL™ 卸载插件。<br>• X86_64 \| x86_64：使用 X86_64 插件。 |
| LIBOMPTARGET_PLUGIN_PROFILE | Disabled（禁用） | 启用基本插件性能分析（profiling），并在程序结束时显示结果。<br>语法：`<Value>[,usec]`，其中 `<Value>=1 \| T \| t`<br>如果附加了 ,usec，报告时间的单位为微秒；否则为毫秒。 |

<!-- ==== PAGE 637 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OCL_ICD_ENABLE_TRACE | FALSE | 启用（TRUE）或禁用（FALSE）OpenCL™ Installable Client Driver（ICD）加载器中的跟踪机制。可能的值有：<br>• `OCL_ICD_ENABLE_TRACE=T`<br>• `OCL_ICD_ENABLE_TRACE=1`<br>• `OCL_ICD_ENABLE_TRACE=True` |
| OMP_AFFINITY_FORMAT | 'OMP: pid %P tid %i thread %n bound to OS proc set {%A}' | 定义显示 OpenMP 线程亲和性信息时的格式。可能的值是包含以下可用格式字段的任何字符串：<br>• %t 或 %{team_num}：omp_get_team_num() 返回的值<br>• %T 或 %{num_teams}：omp_get_num_teams() 返回的值<br>• %L 或 %{nesting_level}：omp_get_level() 返回的值<br>• %n 或 %{thread_num}：omp_get_thread_num() 返回的值<br>• %a 或 %{ancestor_tnum}：omp_get_ancestor_thread_num(omp_get_level() – 1) 返回的值<br>• %H 或 %{host}：主机设备名称<br>• %P 或 %{process_id}：进程 ID<br>• %i 或 %{native_thread_id}：平台上的原生线程 ID<br>• %A 或 %{thread_affinity}：线程可能执行的处理器 ID 列表 |
| OMP_ALLOCATOR | omp_default_mem_alloc | 指定未指定分配器（allocator）的分配调用、指令和子句的默认分配器。<br>语法：`<PredefinedMemAllocator> \| <PredefinedMemSpace> \| <PredefinedMemSpace>:<Traits>`<br><PredefinedMemAllocator> 和 <PredefinedMemSpace> 支持的值：<br>• omp_default_mem_alloc<br>• omp_default_mem_space<br>如果 libmemkind 可用且系统支持它，则支持其他值：<br>• omp_high_bw_mem_alloc<br>• omp_high_bw_mem_space<br>• omp_large_cap_mem_alloc<br>• omp_large_cap_mem_space<br>更多信息请参阅 OpenMP 规范。 |
<!-- ==== PAGE 638 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_CANCELLATION | FALSE | 激活指定类型的最内层封闭区域的取消（cancellation）。如果设置为 TRUE，则启用 cancel 结构和取消点的效果并激活取消。如果设置为 FALSE，则禁用取消，cancel 结构和取消点将被有效忽略。<br>**注意：** 内部屏障（barrier）代码的工作方式会根据是否启用取消而有所不同。屏障代码应反复检查全局标志以确定取消是否已被触发。如果线程观察到取消，它应提前离开屏障并返回 1（可能唤醒其他线程）。否则，它应以返回值 0 离开屏障。<br>启用（TRUE）或禁用（FALSE）指定类型的最内层封闭区域的取消。<br>示例：OMP_CANCELLATION=TRUE |
| OMP_DEBUG | DISABLED | 控制 OpenMP 运行时是否收集 OMPD 库支持工具可能需要的信息。<br>可能的值：ENABLED 或 DISABLED。<br>**注意：** 仅支持主机 OpenMP 运行时。 |
| OMP_DEFAULT_DEVICE | n/a | 设置将在 target 区域中使用的设备。OpenMP 例程 omp_set_default_device 或 target pragma 中的 device 子句可以覆盖此变量。<br>如果不存在具有指定设备编号的设备，则代码在主机上执行。如果未设置此环境变量，则使用设备编号 0。 |
| OMP_DISPLAY_AFFINITY | FALSE | 指示运行时在进入第一个并行区域时以及 OMP_AFFINITY_FORMAT 条目中列出的格式说明符可访问的信息发生任何变化时，显示并行区域中所有 OpenMP 线程的格式化亲和性信息。<br>可能的值：TRUE 或 FALSE |
| OMP_DISPLAY_ENV | FALSE | 启用（TRUE）或禁用（FALSE）向 stderr 打印 OpenMP 版本号以及与 OpenMP 环境变量关联的值。<br>可能的值是 TRUE、FALSE 或 VERBOSE。<br>示例：OMP_DISPLAY_ENV=TRUE |

<!-- ==== PAGE 639 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_DYNAMIC | 环境变量 TCM_ENABLE=1 且 Thread Composability Manager 库可用时：TRUE<br>所有其他情况：FALSE | 启用（TRUE）或禁用（FALSE）线程数的动态调整。<br>示例：OMP_DYNAMIC=TRUE |
| OMP_MAX_ACTIVE_LEVELS | 1 | 程序的最大并行嵌套级别数。<br>可能的值：非负整数。 |
| OMP_MAX_TASK_PRIORITY | 0 | 通过设置初始值来控制任务优先级的使用。<br>可能的值：非负整数。 |
| OMP_NESTED | n/a | 已弃用；请改用 OMP_MAX_ACTIVE_LEVELS。 |
| OMP_NUM_TEAMS | 1 | 通过设置 nteams-var ICV 来设置 teams 结构创建的团队最大数量。<br>可能的值：正整数。 |
| OMP_NUM_THREADS | 程序执行所在操作系统可见的处理器数量。 | 如果应用程序中未指定其他值，则设置 OpenMP 并行区域使用的最大线程数。<br>该值可以是单个整数或数字抽象名称，在这种情况下，它为所有并行区域指定线程数。该值也可以是正整数和/或数字抽象名称的逗号分隔列表，在这种情况下，每个值指定嵌套级别上某个并行区域的线程数。<br>列表中的第一个位置表示最外层的并行嵌套级别，第二个位置表示下一个内层并行嵌套级别，依此类推。任何级别的值都可以从列表中省略。如果某个嵌套级别没有值，则应使用逗号分隔。如果省略列表中的第一个值，则表示在最外层使用线程的正常默认值。如果省略任何其他级别的值，则该级别的线程数继承自上一级别。<br>有关数字抽象名称的进一步信息，请参阅 OMP_PLACES 中的注意（NOTE）。<br>此环境变量适用于 [q 或 Q]openmp 选项。<br>语法：`OMP_NUM_THREADS=value[,value]*` |

<!-- ==== PAGE 640 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_PLACES | n/a | 指定显式有序的位置（place）列表，可以是描述一组位置的抽象名称，也可以是由非负整数描述的显式位置列表。也可以使用排除运算符 "!" 来排除紧随运算符之后的数字或位置。<br>对于显式列表，每个非负整数对应一个由操作系统定义的唯一逻辑处理器编号。在 Intel® 架构处理器上，这些非负整数对应唯一的硬件线程。可以将这些非负整数的集合视为操作系统亲和性掩码。<br>可以使用 `<lower-bound> : <length> : <stride>` 表示法指定区间，以表示以下数字列表：<br>`"<lower-bound>, <lower-bound> + <stride>, ..., <lower-bound> +(<length>-1)*<stride>."`<br>省略 <stride> 时，假定步长为 1（unit stride）。区间可以指定位置内的数字和位置序列。<br>**# EXPLICIT LIST EXAMPLE（显式列表示例）**<br>`setenv OMP_PLACES "{0,1,2,3},{4,5,6,7},{8,9,10,11},{12,13,14,15}"`<br>`setenv OMP_PLACES "{0:4},{4:4},{8:4},{12:4}"`<br>`setenv OMP_PLACES "{0:4}:4:4"`<br>对于基于显式列表的值，如果所有数值对平台均无效，则忽略 OMP_PLACES 的值，并将其设置为表示初始线程可用所有硬件资源的单个位置。如果只有部分数值无效而部分有效，则忽略无效值并使用有效值。<br>运行时环境可识别下面列出的抽象名称：<br>• threads：每个位置对应目标机器上的单个硬件线程。<br>• cores：每个位置对应目标机器上的单个核心（具有一个或多个硬件线程）。<br>• ll_caches：每个位置对应设备上共享最后一级缓存的一组核心。<br>• numa_domains：每个位置对应一组核心，这些核心在设备上最近的内存是相同的内存，且与核心的距离相似。<br>• sockets：每个位置对应目标机器上的单个插槽（由一个或多个核心组成）。<br>根据运行时环境和机器拓扑，以下抽象名称也可能提供某些拓扑层：<br>• dice：每个位置对应目标机器上的单个裸片（die，由一个或多个核心组成）。<br>• modules：每个位置对应目标机器上的单个模块（由一个或多个核心组成）。<br>• tiles：每个位置对应目标机器上的单个瓦片（tile，由一个或多个核心组成）。 |

<!-- ==== PAGE 641 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_PLACES | n/a | • l1_caches：每个位置对应目标机器上的单个 L1 缓存（由一个或多个核心组成）。<br>• l2_caches：每个位置对应目标机器上的单个 L2 缓存（由一个或多个核心组成）。<br>• l3_caches：每个位置对应目标机器上的单个 L3 缓存（由一个或多个核心组成）。<br>如果机器拓扑中可用 Intel® Hybrid Technology，则以下抽象名称也可能提供带属性的某些拓扑层：<br>• cores:&lt;attribute&gt;：其中 &lt;attribute&gt; 可以是以下之一：<br>　• 核心类型（Core type）：intel_atom 或 intel_core<br>　• 核心效率（Core efficiency）：指定为 effnum，其中 num 是 0 到机器拓扑中检测到的核心效率数减一之间的数字。示例：<br>　`OMP_PLACES=cores:intel_core`<br>　`OMP_PLACES=cores:eff1`<br>对于基于抽象名称的值，机器上的资源会排序，使连续资源（例如连续的核心）彼此靠近。当请求的位置数 N 少于可用数量时，运行时使用有序资源列表中的前 N 个位置。例如，在可用核心更多时请求 4 个核心，则使用前 4 个核心。当请求的位置数多于可用数量时，将使用所有位置。<br>抽象名称可以附加括号中的正数，以表示要创建的位置列表的长度，即 abstract_name(num-places)。此外，可以指定可选的 stride 参数，通过 abstract_name(num-places:stride) 生成带步长的列表。<br>**# ABSTRACT NAMES EXAMPLE（抽象名称示例）**<br># Set to list of all available threads.<br>`setenv OMP_PLACES threads`<br># Set to list of first four threads.<br>`setenv OMP_PLACES threads(4)`<br># Set to list of four threads, beginning with the first thread and then skipping every other thread.<br>`setenv OMP_PLACES threads(4:2)`<br>**注意：** 可以通过在上述抽象名称之一前面加上 n_ 来为某些其他 OpenMP 环境变量的值构成数字抽象名称。例如，有效的数字抽象名称是 n_cores 或 n_sockets。<br>在其他 OpenMP 环境变量中指定时，数字抽象名称会被替换为指定资源的数量。例如，如果机器上检测到 8 个核心，则 n_cores 将被替换为值 8。<br>这仅适用于明确提及支持数字抽象名称的 OpenMP 环境变量。 |

<!-- ==== PAGE 642 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_PROC_BIND | FALSE | 设置在相应嵌套级别的并行区域使用的线程亲和性策略。启用（TRUE）或禁用（FALSE）线程到处理器上下文的绑定。如果启用，这与指定 KMP_AFFINITY=scatter 相同。如果禁用，这与指定 KMP_AFFINITY=none 相同。<br>可能的值：<br>• TRUE<br>• FALSE<br>• 逗号分隔的列表，每个元素是以下值之一：<br>　• PRIMARY<br>　• MASTER（已弃用）<br>　• CLOSE<br>　• SPREAD<br>如果设置为 FALSE，执行环境可以在 OpenMP 位置之间移动 OpenMP 线程，线程亲和性被禁用，并行结构上的 proc_bind 子句被忽略。否则，执行环境不应在 OpenMP 位置之间移动 OpenMP 线程，线程亲和性被启用，初始线程绑定到 OpenMP 位置列表中的第一个位置。<br>如果设置为 PRIMARY，所有线程都绑定到与主线程相同的位置。如果设置为 CLOSE，线程绑定到连续的位置，靠近主线程绑定的位置。如果设置为 SPREAD，主线程的分区被细分，线程绑定到单个位置的连续子分区。<br>**注意：**<br>KMP_AFFINITY 优先于 GOMP_CPU_AFFINITY 和 OMP_PROC_BIND。<br>GOMP_CPU_AFFINITY 优先于 OMP_PROC_BIND。 |

<!-- ==== PAGE 643 ==== -->


| 环境变量 | 默认值 | 描述 |
| --- | --- | --- |
| OMP_SCHEDULE | static，未指定块大小（chunk size） | 设置运行时调度类型和可选的块大小。<br>示例语法：`OMP_SCHEDULE="[modifier:]kind[,chunk_size]"`，其中<br>• modifier 是 monotonic 或 nonmonotonic 之一<br>• kind 是 static、dynamic、guided 或 auto 之一<br>• chunk_size 是正整数 |
| OMP_STACKSIZE | 4M | 设置为每个 OpenMP 线程分配的字节数，用作该线程的私有栈。推荐大小为 16M。<br>使用可选后缀指定字节单位：<br>• B（bytes，字节）<br>• G（Gigabytes，千兆字节）<br>• K（Kilobytes，千字节）<br>• M（Megabytes，兆字节）<br>• T（Terabytes，太字节）<br>如果指定的值不带后缀，则假定字节单位为 K（千字节）。<br>此变量不影响用户程序创建的原生操作系统线程，也不影响执行 OpenMP 程序顺序部分的线程。<br>kmp_{set,get}_stacksize_s() 例程设置/获取该值。<br>必须在创建第一个并行区域之前从顺序部分调用 kmp_set_stacksize_s() 例程。否则，调用 kmp_set_stacksize_s() 将没有效果。<br>相关环境变量：KMP_STACKSIZE（覆盖 OMP_STACKSIZE）。<br>语法：`OMP_STACKSIZE=value` |
| OMP_TARGET_OFFLOAD | DEFAULT | 控制卸载 target 区域时的程序行为。<br>可能的值：<br>• MANDATORY：如果遇到设备结构或设备内存例程且设备不可用或不支持，则终止程序执行。<br>• DISABLED：禁用向设备的 target 卸载，执行在主机上进行。<br>• DEFAULT：如果设备可用且受支持，则启用 target 卸载。 |
| OMP_TEAMS_THREAD_LIMIT | &lt;NumberOfProcessors&gt; / &lt;nteams-var ICV&gt; | 设置 teams 结构创建的每个团队中使用的 OpenMP 线程最大数量。<br>可能的值：正整数或数字抽象名称。有关数字抽象名称的进一步信息，请参阅 OMP_PLACES 中的注意（NOTE）。 |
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
