<!-- ==== PAGE 96 ==== -->

**说明：**

指定 -qmkl-ilp64 时默认进行动态链接。要以静态方式链接 oneMKL，必须指定：

```text
-qmkl-ilp64 -static-intel
```

编译器驱动程序（compiler driver）必须将库名称显式添加到链接命令中。您必须使用选项 -qmkl-ilp64 执行链接，以引入依赖库。

**Windows：**

指定 /Qmkl-ilp64 时默认进行静态链接。要以动态方式链接 oneMKL，必须指定：

```text
/Qmkl-ilp64 /MD
```

此选项会向编译后的代码添加指令（directive），链接器无需编译器驱动程序进一步输入即可读取这些指令。您无需指定单独的链接命令。

**IDE 等效项：**
- Visual Studio：Visual Studio: Intel Libraries for oneAPI > Use ILP64 interfaces
- Eclipse：Eclipse: Use Intel® oneAPI Math Kernel Library > Use ILP64 interfaces

**替代选项：** 无

**另请参阅：**
- qmkl compiler option
- static-intel compiler option
- MD compiler option

---

### qmkl-sycl-impl, Qmkl-sycl-impl

允许您链接到一个或多个特定的 Intel® oneAPI 数学内核库（Math Kernel Library，oneMKL）SYCL 库。

**语法：**

```text
Linux OS:
-qmkl-sycl-impl=arg[, arg,...]

Windows OS:
/Qmkl-sycl-impl:arg[, arg,...]
```

**参数：** `arg` 告知编译器要链接的 oneMKL SYCL 特定库。可能的值有：

- `blas` — 链接到 BLAS SYCL 库。
- `dft` — 链接到离散傅里叶变换（Discrete Fourier Transform，DFT）SYCL 库。
- `lapack` — 链接到 LAPACK SYCL 库。

<!-- ==== PAGE 97 ==== -->

- `rng` — 链接到随机数生成器（Random Number Generator，RNG）SYCL 库。
- `sparse` — 链接到稀疏 BLAS（Sparse BLAS）SYCL 库。
- `stats` — 链接到汇总统计（Summary Statistic）SYCL 库。
- `vm` — 链接到向量数学（Vector Mathematics，VM）SYCL 库。

**默认值：** OFF — 您必须指定此选项才能链接到特定的 oneMKL SYCL 库。

**说明：**

此选项允许您链接到一个或多个特定的 oneMKL SYCL 库。

不支持静态链接。

> 注意：使用此选项时，还必须同时指定选项 -fsycl 和 -qmkl（Linux）或 /Qmkl（Windows）。

有关可用 SYCL 驱动程序的信息，请参阅 Invoke the Compiler（调用编译器）。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例：

```text
icpx -fsycl -qmkl -qmkl-sycl-impl=blas file.cpp    // Linux
icx /fsycl /Qmkl /Qmkl-sycl-impl:blas file.cpp     // Windows
```

如果不同时指定选项 -fsycl 和 [q 或 Q]mkl，您将看到一条诊断警告（diagnostic warning）。例如，以下命令在 Linux 系统上会产生此类诊断信息：

```text
icpx -qmkl -qmkl-sycl-impl=blas file.cpp
icpx -fsycl -qmkl-sycl-impl=blas file.cpp
```

**另请参阅：**
- qmkl, Qmkl compiler option

---

### qopt-assume-no-loop-carried-dep, Qopt-assume-no-loop-carried-dep

允许您为循环设置性能调优级别。

**语法：**

```text
Linux OS:
-qopt-assume-no-loop-carried-dep[=n]
```

<!-- ==== PAGE 98 ==== -->

```text
Windows OS:
/Qopt-assume-no-loop-carried-dep[=n]
```

**参数：** `n` 是对循环携带依赖（loop-carried dependency）的处理方式。可能的值有：

- `0` — 编译器不假定不存在循环携带依赖。如果未指定此选项，这是默认行为。
- `1` — 告知编译器假定最内层循环不存在循环携带依赖。如果使用此选项但未指定 n，这是默认行为。
- `2` — 告知编译器假定所有循环层级都不存在循环携带依赖。

**默认值：** [q 或 Q]opt-assume-no-loop-carried-dep=0 — 编译器不假定不存在循环携带依赖。

**说明：**

此选项允许您为循环设置性能调优级别。

它对 C/C++ 应用程序和基准测试（benchmark）很有用，因为在这些程序中指针和参数可能存在别名（aliasing）。这是因为当您指定级别 1 或级别 2 时，更多的循环将被向量化（vectorization）或受益于循环变换（loop transformation）。

此选项应用于文件中的所有循环。它不适用于循环之外的代码。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下循环因数据依赖而不会被向量化。指定 [q 或 Q]opt-assume-no-loop-carried-dep=1 可告知编译器假定此循环中不会发生数据依赖，从而允许对该循环进行向量化：

```cpp
void sub(float *A, float *B, int *M) {
    for (int i = 0; i < 10000; i++) {
        A[i] += B[M[i]] + 1;
    }
}
```

<!-- ==== PAGE 99 ==== -->

在以下示例中，此矩阵乘法内核（kernel）因所有循环嵌套中的依赖而不会被优化。指定 [q 或 Q]opt-assume-no-loop-carried-dep=2 将产生分块（blocking）、展开合并（unroll and jam）和向量化等循环变换：

```cpp
void matmul(double *a, double *b, double *c) {
    int i, j, k;
    int n = 1024;
    for (i = 0; i < 1024; i++) {
        for (j = 0; j < 1024; j++) {
            for (k = 0; k < 1024; k++) {
                c[i * n + j] += a[i * n + k] * b[k * n + j];
            }
        }
    }
}
```

---

### qopt-dword-index-for-array-of-structs, Qopt-dword-index-for-array-of-structs

允许编译器使用双字（dword）索引来访问不超过指定字节数的结构体数组（array of structs）的元素。

**语法：**

```text
Linux OS:
-qopt-dword-index-for-array-of-structs[=val]

Windows OS:
/Qopt-dword-index-for-array-of-structs[:value]
```

**参数：** `val` 为 16 或 32。如果未指定 val，编译器将使用双字索引访问不超过 16 字节的结构体数组元素。

**默认值：** OFF — 编译器仅在能够确定这样做安全时才使用双字索引。

**说明：**

此选项允许编译器使用双字索引访问不超过 val 字节的结构体数组的元素。

相关数组应包含不超过 INT_MAX / sizeof(element) 个元素。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例：

```text
icx -qopt-dword-index-for-array-of-structs t.c
```

<!-- ==== PAGE 100 ==== -->

---

### qopt-dynamic-align, Qopt-dynamic-align

启用或禁用动态数据对齐（dynamic data alignment）优化。

**语法：**

```text
Linux OS:
-qopt-dynamic-align
-qno-opt-dynamic-align

Windows OS:
/Qopt-dynamic-align
/Qopt-dynamic-align-
```

**参数：** 无

**默认值：** -qno-opt-dynamic-align 或 /Qopt-dynamic-align- — 编译器不生成动态依赖于对齐的代码。

**说明：**

此选项启用或禁用动态数据对齐优化。

如果指定 -qno-opt-dynamic-align 或 /Qopt-dynamic-align-，编译器不会生成动态依赖于对齐的代码。它不会基于数据位置进行任何优化，结果将取决于数据值本身。

当您指定 [q 或 Q]opt-dynamic-align 时，编译器可能会基于输入数据的动态对齐实现条件优化。这些动态对齐优化可能会对具有相同值的对齐和未对齐数据产生不同的逐位（bitwise）结果。

动态对齐优化可以提高某些向量化代码的性能，尤其是长循环计数（trip count）的循环，但代价是代码大小和编译时间增加。禁用此类优化可以提高其他一些向量化代码的性能。它还可能会提高结果的逐位可重现性（bitwise reproducibility），将数据位置从可能的差异来源中排除。

**IDE 等效项：** 无

**替代选项：** 无

---

### qopt-for-throughput, Qopt-for-throughput

根据程序是以单作业（single-job）还是多作业（multi-job）模式运行，决定编译器如何针对吞吐量（throughput）进行优化。

**语法：**

```text
Linux OS:
-qopt-for-throughput=value
```

<!-- ==== PAGE 101 ==== -->

```text
Windows OS:
/Qopt-for-throughput:value
```

**参数：** `value` 为 "multi-job" 或 "single-job" 之一。

**默认值：** OFF — 如果未指定此选项，编译器将不针对吞吐量性能进行优化。

**说明：**

此选项决定是否对以单作业运行或以多作业环境运行的程序执行吞吐量性能优化。

编译器可以对单作业与多作业的内存优化进行不同的调优。例如，循环分块（loop tiling）和预取（prefetch）的成本模型（cost model）在单作业与多作业情况下是不同的。当单作业运行时，可用内存更多，调优方式也会不同。

**IDE 等效项：** 无

**替代选项：** 无

---

### qopt-mem-layout-trans, Qopt-mem-layout-trans

控制编译器执行的内存布局变换（memory layout transformation）级别。

**语法：**

```text
Linux OS:
-qopt-mem-layout-trans[=n]
-qno-opt-mem-layout-trans

Windows OS:
/Qopt-mem-layout-trans[:n]
/Qopt-mem-layout-trans-
```

**参数：** `n` 是内存布局变换的级别。可能的值有：

- `0` — 禁用内存布局变换。这与指定 -qno-opt-mem-layout-trans（Linux*）或 /Qopt-mem-layout-trans-（Windows*）相同。
- `1` — 启用基本的内存布局变换。

<!-- ==== PAGE 102 ==== -->

- `2` — 启用更多的内存布局变换。这与指定不带参数的 [q 或 Q]opt-mem-layout-trans 相同。
- `3` — 启用更多内存布局变换，如对一段代码区域的结构体执行复制进/复制出（copy-in/copy-out）。此设置仅应在目标系统每核物理内存超过 4GB 时使用。
- `4` — 启用更激进的内存布局变换。此设置仅应在目标系统每核物理内存超过 4GB 时使用。

**默认值：** -qopt-mem-layout-trans=0 或 /Qopt-mem-layout-trans:0 — 不执行任何内存布局变换。

**说明：**

此选项控制编译器执行的内存布局变换级别。此选项可以提高缓存复用（cache reuse）和缓存局部性（cache locality）。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：** 无

**替代选项：** 无

---

### qopt-multiple-gather-scatter-by-shuffles, Qopt-multiple-gather-scatter-by-shuffles

启用或禁用针对多个相邻的收集/散开（gather/scatter）型向量内存引用的优化。

**语法：**

```text
Linux OS:
-qopt-multiple-gather-scatter-by-shuffles
-qno-opt-multiple-gather-scatter-by-shuffles

Windows OS:
/Qopt-multiple-gather-scatter-by-shuffles
/Qopt-multiple-gather-scatter-by-shuffles-
```

**参数：** 无

**默认值：** 因情况而异（varies）— 未指定此选项时，编译器使用默认启发式（heuristic）策略进行优化。

<!-- ==== PAGE 103 ==== -->

**说明：**

此选项控制针对多个相邻的收集/散开型向量内存引用的优化。此优化提示对于性能调优很有用。它尝试使用混洗（shuffle）指令生成更优的软件序列。

如果指定此选项，编译器将应用优化启发式策略。如果指定 -qno-opt-multiple-gather-scatter-by-shuffles 或 /Qopt-multiple-gather-scatter-by-shuffles-，编译器将不应用该优化。

> 注意：优化会受到优化编译器选项的影响，如 [Q]x、-march（Linux*）和 /arch（Windows*）。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- x, Qx compiler option
- march compiler option
- arch compiler option

---

### qopt-prefetch, Qopt-prefetch

启用或禁用预取插入（prefetch insertion）优化。

**语法：**

```text
Linux OS:
-qopt-prefetch[=n]
-qno-opt-prefetch

Windows OS:
/Qopt-prefetch[:n]
/Qopt-prefetch-
```

<!-- ==== PAGE 104 ==== -->

**参数：** `n` 是所需的软件预取（software prefetching）优化级别。可能的值有：

- `0` — 禁用软件预取。这与指定 -qno-opt-prefetch（Linux*）或 /Qopt-prefetch-（Windows*）相同。
- `1 到 5` — 启用不同级别的软件预取。如果未为 n 指定值，默认值为 -qopt-prefetch=2 或 /Qopt-prefetch:2。使用较小的值可减少预取量。

**默认值：** 因情况而异 — 默认值可能因某些选项设置而改变。

如果显式或隐式指定选项 -qno-opt-prefetch（或 /Qopt-prefetch-），或指定选项 O0 或 O1，则禁用预取插入优化。

如果显式或隐式指定选项 O2 或更高，默认值为选项 -qopt-prefetch=2（或 /Qopt-prefetch:2）。

**说明：**

此选项启用或禁用预取插入优化。预取的目标是通过向处理器提供关于何时应将数据加载到缓存（cache）中的提示来减少缓存未命中（cache miss）。

指定较高的优化级别时，此选项会启用预取。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- qopt-prefetch-distance, Qopt-prefetch-distance compiler option

---

### qopt-prefetch-distance, Qopt-prefetch-distance

指定编译器在循环内生成的预取所使用的预取距离（prefetch distance）。

**语法：**

```text
Linux OS:
-qopt-prefetch-distance=n

Windows OS:
/Qopt-prefetch-distance:n
```

<!-- ==== PAGE 105 ==== -->

**参数：** `n` 是以（可能已向量化的）迭代次数表示的预取距离。可能值为 >=0 的非负数。

n = 0 将关闭编译器发出的所有从内存到 L1 的预取。

**默认值：** OFF — 编译器使用默认启发式策略确定预取距离。

**说明：**

此选项指定编译器在循环内生成的预取所使用的预取距离。单位 n 是迭代次数。如果循环被编译器向量化，则单位是向量化迭代次数。

n 的值将用作从内存到 L1 的预取距离（例如，vprefetch0 指令）。

**Linux：** 如果指定了选项 -qopt-prefetch=0 或选项 -qno-opt-prefetch，则忽略此选项。

**Windows：** 如果指定了选项 /Qopt-prefetch=0 或选项 /Qopt-prefetch-，则忽略此选项。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

请考虑以下 Linux 示例：

```text
-qopt-prefetch-distance=24
```

上述命令使编译器对内存到 L1 的预取使用 24 次迭代的距离。

```text
-qopt-prefetch-distance=0
```

上述命令关闭编译器在循环内插入的所有内存到 L1 的预取。

```text
-qopt-prefetch-distance=16
```

上述命令使编译器对内存到 L1 的预取使用 16 次迭代的距离。

**另请参阅：**
- qopt-prefetch, Qopt-prefetch compiler option
- prefetch pragma

---

### qopt-prefetch-loads-only, Qopt-prefetch-loads-only

指定编译器应仅对循环内的加载（load）进行预取，而忽略存储（store）（如果有）。

**语法：**

```text
Linux OS:
-qopt-prefetch-loads-only
```

<!-- ==== PAGE 106 ==== -->

```text
Windows OS:
/Qopt-prefetch-loads-only
```

**参数：** 无

**默认值：** OFF — 编译器对加载和存储都进行预取。

**说明：**

此选项指定编译器应仅对循环内的加载进行预取，而忽略存储（如果有）。

**Linux：** 如果指定了选项 -qopt-prefetch=0 或选项 -qno-opt-prefetch，则忽略此选项。

**Windows：** 如果指定了选项 /Qopt-prefetch=0 或选项 /Qopt-prefetch-，则忽略此选项。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- qopt-prefetch, Qopt-prefetch compiler option

---

### qopt-streaming-stores, Qopt-streaming-stores

启用生成流式存储（streaming stores）以进行优化。

**语法：**

```text
Linux OS:
-qopt-streaming-stores=keyword
-qno-opt-streaming-stores

Windows OS:
/Qopt-streaming-stores:keyword
/Qopt-streaming-stores-
```

**参数：** `keyword` 指定是否生成流式存储。可能的值有：

<!-- ==== PAGE 107 ==== -->

- `always` — 启用生成流式存储以进行优化。编译器在应用程序受内存限制（memory bound）的假设下进行优化。指定此选项设置时，您有责任按需插入任何内存屏障（memory barrier，fence），以确保线程内或跨线程的内存排序（memory ordering）正确。有关实现方法之一，请参阅"示例"部分。
- `never` — 禁用生成流式存储以进行优化。执行普通存储。此设置与指定 -qno-opt-streaming-stores 或 /Qopt-streaming-stores- 具有相同效果。
- `auto` — 允许编译器决定使用哪些指令。

**默认值：** -qopt-streaming-stores=auto 或 /Qopt-streaming-stores:auto — 编译器决定是使用流式存储还是普通存储。

**说明：**

此选项启用生成流式存储以进行优化。此方法使用利用非临时缓冲区（non-temporal buffer）的指令存储数据，从而最大程度地减少内存层级污染（memory hierarchy pollution）。

此选项可能对可从流式存储中受益的应用程序有用。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下示例展示了指定 -qopt-streaming-stores=always 或 /Qopt-streaming-stores:always 时插入内存屏障（fence）的一种方法。它在编译器可能插入流式存储指令的循环（如初始化循环）之后立即插入一个 _mm_sfence() 内建函数（intrinsics）调用。

```cpp
void simple1(double * restrict a, double * restrict b, double * restrict c, double *d, int n)
{
    int i, j;
#pragma omp parallel for
      for (j=0; j<n; j++) {
        a[j] = 1.0;
        b[j] = 2.0;
        c[j] = 0.0;
        }
      _mm_sfence(); // OR _mm_mfence();
```

<!-- ==== PAGE 108 ==== -->

```cpp
#pragma omp parallel for
    for (i=0; i<n; i++)
        a[i] = a[i] + c[i]*b[i];
}
```

**另请参阅：**
- x, Qx compiler option

---

### qopt-zmm-usage, Qopt-zmm-usage

定义 zmm 寄存器的使用级别。

**语法：**

```text
Linux OS:
-qopt-zmm-usage=keyword

Windows OS:
/Qopt-zmm-usage:keyword
```

**参数：** `keyword` 指定 zmm 寄存器的使用级别。可能的值有：

- `low` — 告知编译器，编译后的程序不太可能从 zmm 寄存器的使用中受益。它指定编译器应避免使用 zmm 寄存器，除非能证明使用它们能带来收益。
- `high` — 告知编译器无限制地生成 zmm 代码。

**默认值：** 因情况而异 — 指定 [Q]xCORE-AVX512 时，默认值为 low。指定 [Q]xCOMMON-AVX512 时，默认值为 high。

**说明：**

对于基于前代号为 Skylake 的 Intel® 微架构的 Intel® 处理器，此选项可能提供更好的代码优化。

此选项定义 zmm 寄存器的使用级别。low 设置使编译器仅在证明使用 zmm 寄存器能带来收益时，才非常谨慎地生成使用 zmm 寄存器的代码。high 设置使编译器在 zmm 代码生成时使用限制宽松得多的启发式策略。

预测 high 还是 low 设置能产生更好的性能并不总是容易的。从使用 xmm 或 ymm 寄存器中获得高性能提升的程序，可能期望通过改用 zmm 寄存器获得性能提升。然而，某些使用 zmm 寄存器的程序可能收益不大，甚至可能性能下降。我们建议您同时尝试两个选项值来测量程序的性能。

如果未指定启用 Intel® 高级矢量扩展 512（Intel® AVX-512）的选项（如 [Q]xCORE-AVX512 或选项 [Q]xCOMMON-AVX512），则忽略此选项。

此选项对使用 pragma omp simd simdlen(n) 的循环，或由特定于 CORE-AVX512 的向量规范生成的函数没有影响。

<!-- ==== PAGE 109 ==== -->

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- x, Qx compiler option

---

### qtbb, Qtbb

告知编译器链接到 Intel® oneAPI 线程构建块（Threading Building Blocks，oneTBB）库。

**语法：**

```text
Linux OS:
-qtbb

Windows OS:
/Qtbb
```

**参数：** 无

**默认值：** OFF — 编译器不链接到 oneTBB 库。

**说明：**

此选项告知编译器链接到 Intel® oneAPI 线程构建块（oneTBB）库，并包含 oneTBB 头文件。

> 注意：在 Windows* 系统上，此选项会向编译后的代码添加指令（directive），链接器无需编译器驱动程序进一步输入即可读取这些指令。您无需指定单独的链接命令。
>
> 在 Linux* 系统上，编译器驱动程序必须将库名称显式添加到链接命令中。您必须使用选项 -qtbb 执行链接，以引入依赖库。

**IDE 等效项：**
- Visual Studio：Visual Studio: None
- Eclipse：Eclipse: Performance Library Build Components > Use Intel® oneAPI Threading Building Blocks

**替代选项：** Linux：-tbb（这是一个已弃用（deprecated）的选项）

<!-- ==== PAGE 110 ==== -->

---

### unroll, Qunroll

告知编译器循环展开（loop unrolling）的最大次数。

**语法：**

```text
Linux OS:
-unroll[=n]

Windows OS:
/Qunroll[:n]
```

**参数：** `n` 是循环可以展开的最大次数。要禁用循环展开，请指定 0。

**默认值：** -unroll 或 /Qunroll — 编译器在展开循环时使用默认启发式策略。

**说明：**

此选项告知编译器循环展开的最大次数。

如果未指定 n，优化器将决定循环可以展开多少次。

**IDE 等效项：**
- Windows：Visual Studio: Optimization > Loop Unrolling
- Linux：Eclipse: Optimization > Loop Unroll Count

**替代选项：** Linux：-funroll-loops；Windows：无

---

### use-intel-optimized-headers, Quse-intel-optimized-headers

确定是否将性能头文件目录添加到包含路径（include path）搜索列表中。

**语法：**

```text
Linux OS:
-use-intel-optimized-headers

Windows OS:
/Quse-intel-optimized-headers
```

**参数：** 无

**默认值：** -no-use-intel-optimized-headers 或 /Quse-intel-optimized-headers- — 不将性能头文件目录添加到包含路径搜索列表中。

<!-- ==== PAGE 111 ==== -->

**说明：**

此选项确定是否将性能头文件目录添加到包含路径搜索列表中。

如果指定 [Q]use-intel-optimized-headers，则添加性能头文件目录。为获得正常功能，还会根据需要链接适当的库。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- Intel's valarray Implementation

---

### vec, Qvec

启用或禁用循环向量化（loop vectorization）。

**语法：**

```text
Linux OS:
-vec
-no-vec

Windows OS:
/Qvec
/Qvec-
```

**参数：** 无

**默认值：** -vec 或 /Qvec — 如果选项 O2 或更高生效，则启用循环向量化。

**说明：**

此选项启用或禁用循环向量化。

要禁用循环向量化，请指定 -no-vec（Linux*）或 /Qvec-（Windows*）。

<!-- ==== PAGE 112 ==== -->

> 注意：使用此选项可在 Intel® 微处理器和非 Intel 微处理器上以默认优化级别启用向量化。向量化可能会调用库例程，与非 Intel 微处理器相比，在 Intel 微处理器上可能带来额外的性能提升。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### vec-assume-index-overflow, Qvec-assume-index-overflow

在两种模式之间切换，默认使用较不保守（less conservative）的模式。

**语法：**

```text
Linux OS:
-vec-assume-index-overflow
-no-vec-assume-index-overflow

Windows OS:
/Qvec-assume-index-overflow
/Qvec-assume-index-overflow-
```

**参数：** 无

**默认值：** 较不保守的模式 — 此选项在两种模式之间切换，默认保持较不保守的模式开启。

**说明：**

设置此选项后，假定整数索引可能发生溢出（overflow），从而禁用对加载和存储的额外优化。

**IDE 等效项：** 无

**替代选项：** 无

<!-- ==== PAGE 113 ==== -->

**示例：**

以下展示了使用此选项的示例。

**Linux：**

```text
icpx -O2 -c -fno-vec-assume-index-overflow test.cpp -o test.o
icpx -O2 -c -fvec-assume-index-overflow test.cpp -o test.o
```

---

### vec-threshold, Qvec-threshold

设置循环向量化的阈值（threshold）。

**语法：**

```text
Linux OS:
-vec-threshold[n]

Windows OS:
/Qvec-threshold[[:]n]
```

**参数：** `n` 是作为循环向量化阈值的整数。可能值为 0 到 100。

如果 n 为 0，则无论计算工作量如何，循环始终被向量化。

如果 n 为 100，则仅当基于编译器分析数据预测到性能提升时，循环才会被向量化。仅当有利的向量级并行执行几乎可以确定时，循环才会被向量化。

中间的 1 到 99 值表示有利加速的百分比概率。例如，n=50 指示编译器仅在以向量形式执行时代码有 50% 加速概率的情况下才进行向量化。

**默认值：** -vec-threshold100 或 /Qvec-threshold100 — 仅当有利的向量级并行执行几乎可以确定时，循环才会被向量化。这也是未指定 n 时的默认值。

**说明：**

此选项基于向量化循环并行执行有利的概率设置循环向量化的阈值。

此选项对于计算工作量无法在编译时（compile time）确定的循环很有用。当循环迭代次数（trip count）在编译时未知时，该阈值通常具有相关性。

编译器应用一种启发式策略，尝试平衡创建多个线程的开销与可在线程之间共享的工作量。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

<!-- ==== PAGE 114 ==== -->

**IDE 等效项：**
- Windows：Visual Studio: Optimization > Threshold For Vectorization
- Linux：Eclipse: Optimization > Enable Maximum Vector-level Parallelism

**替代选项：** 无

---

### vecabi, Qvecabi

确定编译器用于创建或调用向量函数（vector function）的向量函数应用二进制接口（ABI）。

**语法：**

```text
Linux OS:
-vecabi=keyword

Windows OS:
/Qvecabi:keyword
```

**参数：** `keyword` 指定要使用的向量函数 ABI。可能的值有：

- `cmdtarget` — 告知编译器生成扩展的向量函数集。为编译器选项 [Q]x 和/或 [Q]ax 指定的所有目标创建向量变体。无需对源代码进行任何更改。
- `gcc` — 告知编译器使用 gcc 向量函数 ABI。

**默认值：** gcc — 编译器使用与 gcc 兼容的向量函数 ABI。

**说明：**

此选项确定编译器用于创建或调用向量函数的向量函数应用二进制接口（ABI）。

应用程序中定义或使用向量函数的所有文件必须对 -vecabi=cmdtarget（和 /Qvecabi:cmdtarget）做出相同的使用；否则，可能会发生链接时或运行时错误。对于所有指定了 -vecabi=cmdtarget（或 /Qvecabi:cmdtarget）的文件，选项 [Q]x 和/或 [Q]ax 必须具有相同的值。

同样，如果您尝试将使用 -vecabi=cmdtarget（或 /Qvecabi:cmdtarget）编译的代码与包含尚未或无法重新编译的向量函数定义的库或其他程序模块/例程链接，可能会发生链接错误。

指定 cmdtarget 时，通过复制每个向量规范并在副本中更改目标处理器来创建额外的向量函数版本。向量函数的数量由选项 [Q]x 和/或 [Q]ax 中指定的设置决定。

<!-- ==== PAGE 115 ==== -->

例如，假设有以下函数声明：

```cpp
#pragma omp declare simd (ompx_processor(core_2_duo_sse4_1)) int foo(int a);
```

并指定以下选项：-axAVX, CORE-AVX2。

下表显示了设置 gcc 或设置 cmdtarget 时上述声明和选项指定所产生的不同结果：

| gcc | cmdtarget |
| ---- | ---- |
| 为以下每个目标创建一个向量版本：<br>• Intel® SSE2<br>• Intel® AVX<br>• Intel® AVX2<br>• Intel® AVX512<br><br>这些变体始终独立于目标选项创建。 | 为以下每个目标创建一个向量版本：<br>• Intel® SSE2（默认，因为未使用 -x 选项）<br>• Intel® SSE4.1（由向量函数规范指定）<br>• Intel® AVX2（由 ax 选项值指定） |

> 注意：为避免可能的链接时和运行时错误，在编译应用程序中定义或使用向量函数的所有文件（包括库）时，请使用相同的 [Q]vecabi 设置。如果指定 cmdtarget 设置，选项 [Q]x 和/或 [Q]ax 必须具有相同的值。

有关 Intel® 兼容向量函数 ABI 的更多信息，请参阅可下载的 PDF《Vector Function Application Binary Interface》。

有关 GCC 向量函数 ABI 的更多信息，请参阅 sourceware.org 上 GLIBC wiki 中的 Libmvec - vector math library 文档。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：** 无

**替代选项：** 无

---

## Code Generation Options（代码生成选项）

本节包含与代码生成相关的编译器选项的说明。它们按字母顺序列出。

---

### arch

告知编译器可以针对哪些特性生成代码，包括可以生成哪些指令集（instruction set）。

<!-- ==== PAGE 116 ==== -->

**语法：**

```text
Linux OS:
None

Windows OS:
/arch:code
```

**参数：** `code` 向编译器指示其可以针对的特性集，包括可以生成的指令集。可能的值有：

- `ALDERLAKE`、`AMBERLAKE`、`ARROWLAKE`、`ARROWLAKE-S`、`BROADWELL`、`CANNONLAKE`、`CASCADELAKE`、`CLEARWATERFOREST`、`COFFEELAKE`、`COOPERLAKE`、`DIAMONDRAPIDS`、`EMERALDRAPIDS`、`GOLDMONT`、`GOLDMONT-PLUS`、`GRANDRIDGE`、`GRANITERAPIDS`、`GRANITERAPIDS-D`、`HASWELL`、`ICELAKE-CLIENT`（或 `ICELAKE`）、`ICELAKE-SERVER`、`IVYBRIDGE`、`KABYLAKE`、`LUNARLAKE`、`PANTHERLAKE`、`ROCKETLAKE`、`SANDYBRIDGE`、`SAPPHIRERAPIDS`、`SIERRAFOREST`、`SILVERMONT`、`SKYLAKE`、`SKYLAKE-AVX512`、`TIGERLAKE`、`TREMONT`、`WHISKEYLAKE` — 可为支持指定 Intel® 处理器或微架构代码名的处理器生成指令。关键字 ICELAKE 已弃用（deprecated），可能会在未来的版本中移除。
- `CORE-AVX2` — 可生成 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。

<!-- ==== PAGE 117 ==== -->

- `CORE-AVX-I` — 可生成半精度浮点（Float-16）转换指令和 RDRND 指令、Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `AVX2` — 可生成 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `AVX` — 可生成 Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `SSE4.2` — 可生成 Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `SSE4.1` — 可生成 Intel® SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `SSSE3` — 可生成 SSSE3 指令以及 Intel® SSE3、SSE2 和 SSE 指令。
- `SSE3` — 可生成 Intel® SSE3、SSE2 和 SSE 指令。

**默认值：** 因情况而异 — 如果未指定选项 arch，默认目标架构支持 Intel® SSE2 指令。

**说明：**

此选项告知编译器可以针对哪些特性生成代码，包括可以生成的指令集。

使用这些选项生成的代码应在任何兼容的、支持相应指令集的非 Intel 处理器上执行。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：**
- Visual Studio：Visual Studio: Code Generation > Enable Enhanced Instruction Set
- Eclipse：Eclipse: None

**替代选项：** 无

**另请参阅：**
- x, Qx compiler option
- xHost, QxHost compiler option

<!-- ==== PAGE 118 ==== -->

- ax, Qax compiler option
- arch compiler option
- march compiler option
- m compiler option

---

### ax, Qax

告知编译器：如果存在性能收益，则为 Intel® 处理器生成多个特性特定（feature-specific）的自动分发（auto-dispatch）代码路径。

**语法：**

```text
Linux OS:
-axcode

Windows OS:
/Qaxcode
```

**参数：** `code` 向编译器指示其可以针对的特性集，包括可以生成的指令集。以下说明涉及 Intel® 流式 SIMD 扩展（Streaming SIMD Extensions，SSE）和补充流式 SIMD 扩展（Supplemental Streaming SIMD Extensions，SSSE）。可能的值有：

- `ALDERLAKE`、`AMBERLAKE`、`ARROWLAKE`、`ARROWLAKE-S`、`BROADWELL`、`CANNONLAKE`、`CASCADELAKE`、`CLEARWATERFOREST`、`COFFEELAKE`、`COOPERLAKE`、`DIAMONDRAPIDS`、`EMERALDRAPIDS`、`GOLDMONT`、`GOLDMONT-PLUS`、`GRANDRIDGE`、`GRANITERAPIDS`、`GRANITERAPIDS-D`、`HASWELL`、`ICELAKE-CLIENT`（或 `ICELAKE`）、`ICELAKE-SERVER`、`IVYBRIDGE`、`KABYLAKE`、`LUNARLAKE`、`PANTHERLAKE`、`ROCKETLAKE`、`SANDYBRIDGE`、`SAPPHIRERAPIDS`、`SIERRAFOREST`、`SILVERMONT`、`SKYLAKE`、`SKYLAKE-AVX512`、`TIGERLAKE`、`TREMONT`、`WHISKEYLAKE` — 可为支持指定 Intel® 处理器或微架构代码名的处理器生成指令。关键字 ICELAKE 已弃用（deprecated），可能会在未来的版本中移除。

<!-- ==== PAGE 119 ==== -->

- `COMMON-AVX512` — 可生成 Intel® 高级矢量扩展 512（Intel® AVX-512）基础指令、Intel® AVX-512 冲突检测指令（Conflict Detection Instructions，CDI），以及 CORE-AVX2 启用的指令。
- `CORE-AVX512` — 可生成 Intel® 高级矢量扩展 512（Intel® AVX-512）基础指令、Intel® AVX-512 冲突检测指令（CDI）、Intel® AVX-512 双字和四字指令（Doubleword and Quadword Instructions，DQI）、Intel® AVX-512 字节和字指令（Byte and Word Instructions，BWI）以及 Intel® AVX-512 向量长度扩展，以及 CORE-AVX2 启用的指令。
- `CORE-AVX2` — 可为 Intel® 处理器生成 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `CORE-AVX-I` — 可为 Intel® 处理器生成半精度浮点（Float-16）转换指令和 RDRND 指令、Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `AVX` — 可为 Intel® 处理器生成 Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `SSE4.2` — 可为 Intel 处理器生成 Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `SSE4.1` — 可为 Intel® 处理器生成 Intel® SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
- `ATOM_SSE4.2` — 根据选项 -minstruction（Linux）或 /Qinstruction（Windows）的设置，可为 Intel® 处理器生成 MOVBE 指令。也可为 Intel 处理器生成 Intel® SSE4.2、SSE3、SSE2 和 SSE 指令。针对支持 Intel® SSE4.2 和 MOVBE 指令的 Intel Atom® 处理器进行优化。
- `ATOM_SSSE3` — 根据选项 -minstruction（Linux）或 /Qinstruction（Windows）的设置，可为 Intel® 处理器生成 MOVBE 指令。也可为 Intel 处理器生成 SSSE3、Intel® SSE3、SSE2 和 SSE 指令。针对支持 Intel® SSE3 和 MOVBE 指令的 Intel Atom® 处理器进行优化。
- `SSSE3` — 可为 Intel® 处理器生成 SSSE3 指令以及 Intel® SSE3、SSE2 和 SSE 指令。

<!-- ==== PAGE 120 ==== -->

- `SSE3` — 可为 Intel® 处理器生成 Intel® SSE3、SSE2 和 SSE 指令。

您可以指定多个 code 值。指定多个 code 值时，每个值必须用逗号分隔。请参阅下面的"示例"部分。

**默认值：** OFF — 不生成自动分发代码。特性特定代码的生成由以下编译器选项的设置控制：

- Linux*：-march 和 -x
- Windows*：/arch 和 /Qx

**说明：**

此选项告知编译器：如果存在性能收益，则为 Intel® 处理器生成多个特性特定的自动分发代码路径。它还会生成一条基线（baseline）代码路径。Intel 特性特定的自动分发路径通常比基线路径更优化。其他选项（如 O3）控制对基线路径执行多少优化。

基线代码路径由选项 -march 或 -x（Linux*）或选项 /arch 或 /Qx（Windows*）指定的架构确定。虽然 [Q]x 选项存在取决于所用操作系统的默认值，但您可以为基线代码指定高于或低于默认值的架构和优化级别。指定架构将成为基线代码路径的有效最低架构。

如果同时指定 [Q]ax 和 [Q]x 选项，基线代码将仅在兼容 [Q]x 指定设置的 Intel® 处理器上执行。

如果同时指定 -ax 和 -march 选项（Linux）或 /Qax 和 /arch 选项（Windows），基线代码将在兼容 -march 或 /arch 选项指定设置的非 Intel® 处理器上执行。

非 Intel® 基线和 Intel® 基线启用相同的一组优化，对于基于 x86 的架构，两者的默认值都是 SSE4.2。

[Q]ax 选项告知编译器寻找机会，生成利用指定指令特性优势的函数的单独版本。

如果编译器发现这样的机会，它首先检查生成特性特定的函数版本是否可能带来性能提升。如果是这样，编译器将同时生成函数的特性特定版本和基线版本。在运行时，根据所使用的 Intel® 处理器选择执行其中一个版本。通过这种方式，程序可以在更先进的 Intel 处理器上获得性能提升，同时在较旧的处理器和非 Intel 处理器上仍能正常运行。非 Intel 处理器始终执行基线代码路径。

您可以组合使用多个特性值。例如，可以指定 -axSSE4.1,SSSE3（Linux）或 /QaxSSE4.1,SSSE3（Windows）。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

<!-- ==== PAGE 121 ==== -->

> 注意：使用 icx 编译器时，如果在本版本中使用选项 -ax 遇到任何程序失败，请移除该选项，看是否能解决问题。如果该操作解决了问题，请报告错误（bug）。

**IDE 等效项：**
- Visual Studio：Visual Studio: Code Generation > Add Processor-Optimized Code Path
- Eclipse：Eclipse: Code Generation > Add Processor-Optimized Code Path

**替代选项：** 无

**示例：**

以下展示了如何指定此选项的示例：

```text
icx -axSKYLAKE file.cpp            ! Linux* systems
icx /QaxSKYLAKE file.cpp           ! Windows* systems
```

以下展示了如何指定多个 code 值的示例：

```text
icx -axSKYLAKE,BROADWELL file.cpp    ! Linux* systems
icx /QaxBROADWELL,SKYLAKE file.cpp   ! Windows* systems
```

请注意，逗号分隔的列表中各名称之间不能有空格。

**另请参阅：**
- x, Qx compiler option
- xHost, QxHost compiler option
- march compiler option
- arch compiler option
- m compiler option

---

### EH

指定要执行的异常处理（exception handling）模型。

**语法：**

```text
Linux OS:
None

Windows OS:
/EHtype
/EHtype-
```

**参数：** `type` 指定异常处理模型。可能的值有：

<!-- ==== PAGE 122 ==== -->

- `a` — 指定异步 C++ 异常处理模型。
- `s` — 指定同步 C++ 异常处理模型。
- `c` — 告知编译器假定 extern "C" 函数不会抛出异常。如果指定 c，还必须指定 a 或 s。

**默认值：** OFF — 默认执行某些异常处理。

**说明：**

此选项指定要执行的异常处理模型。

如果指定选项的否定形式，它将禁用由 type（如果有两个 type，则为最后一个 type）执行的异常处理。例如，如果指定 /EHsc-，则将其解释为 /EHs。

有关选项 /EH 的更多详细信息，请参阅 Microsoft 文档。

**IDE 等效项：**
- Windows：Visual Studio: Code Generation > Enable C++ Exceptions
- Linux：Eclipse: None

**替代选项：**
- /EHsc
- Linux：无
- Windows：/GX

---

### fasynchronous-unwind-tables

确定展开（unwind）信息在指令边界还是调用边界处是精确的。

**语法：**

```text
Linux OS:
-fasynchronous-unwind-tables
-fno-asynchronous-unwind-tables

Windows OS:
None
```

**参数：** 无

**默认值：** -fasynchronous-unwind-tables — 生成的展开表（unwind table）在指令边界处精确，可在任何指令处进行精确展开。

<!-- ==== PAGE 123 ==== -->

**说明：**

此选项确定展开信息在指令边界还是调用边界处是精确的。编译器会根据系统支持的格式生成 DWARF2 或 DWARF3 格式的展开表。

如果指定 -fno-asynchronous-unwind-tables，展开表仅在调用边界处精确。在这种情况下，编译器将避免为以下例程创建展开表：

- 未声明具有析构函数（destructor）的对象、且不包含可能抛出异常的例程调用的 C++ 例程。
- 未使用 -fexceptions 且无回溯（traceback）信息编译的 C/C++ 或 Fortran 例程。
- 使用 -fexceptions 编译但不包含可能抛出异常的例程调用的 C/C++ 或 Fortran 例程。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fexceptions compiler option

---

### fcf-protection, Qcf-protection

启用 Intel® 控制流强制技术（Control-Flow Enforcement Technology，Intel® CET）保护，该保护可防御利用漏洞的某些攻击。此选项提供对 Intel® CET 的初步支持。

**语法：**

```text
Linux OS:
-fcf-protection[=keyword]

Windows OS:
/Qcf-protection[:keyword]
```

**参数：** `keyword` 指定编译器应执行的保护级别。可能的值有：

- `return` — 启用影子栈（shadow stack）保护。
- `branch` — 启用 endbranch（EB）生成。
- `full` — 启用影子栈保护和 endbranch（EB）生成。这与不指定关键字指定此编译器选项相同。

<!-- ==== PAGE 124 ==== -->

- `none` — 禁用 Intel® CET 保护。

**默认值：** -fcf-protection=none 或 /Qcf-protection:none — 不执行任何控制流强制保护。

**说明：**

此选项启用 Intel® CET 保护，该保护可防御利用漏洞的某些攻击。

Intel® CET 保护在支持 Intel® CET 的处理器上强制执行。在不支持 Intel® CET 的处理器上，它们会被忽略，因此可以安全地用于可能在多种处理器上运行的程序。

影子栈保护有助于保护您的程序免受面向返回的编程（return-oriented programming，ROP）攻击。面向返回的编程（ROP）是一种通过控制调用栈来修改程序控制流，然后执行某些机器指令序列，从而利用非可执行内存和代码签名等计算机安全防御手段的技术。

Endbranch（EB）生成有助于保护您的程序免受面向调用/跳转的编程（call/jump-oriented programming，COP/JOP）攻击。面向跳转的编程（JOP）是 ROP 的一种变体，使用间接跳转和调用来模拟返回指令。面向调用的编程（COP）是 ROP 的一种变体，采用间接调用。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** Linux：-qcf-protection；Windows：无

---

### fdata-sections, Gw

将每个数据项放在其自己的 COMDAT 段（COMDAT section）中。

**语法：**

```text
Linux OS:
-fdata-sections

Windows OS:
/Gw
```

**参数：** 无

**默认值：** OFF — 编译器不将数据项分离到 COMDAT 中。

<!-- ==== PAGE 125 ==== -->

**说明：**

此选项将每个数据项放在其自己的 COMDAT 段中。

使用此编译器选项时，可以添加链接器选项 -Wl,--gc-sections（Linux）或 /link /OPT:REF（Windows），这将移除所有未使用的代码。

> 注意：将每个数据项放入其自己的段中，可使链接器重新排列段以进行其他可能的优化。

**替代选项：** 无

**另请参阅：**
- ffunction-sections, Gy compiler option

---

### fexceptions

启用异常处理表（exception handling table）生成。

**语法：**

```text
Linux OS:
-fexceptions
-fno-exceptions

Windows OS:
None
```

**参数：** 无

**默认值：**
- -fexceptions — 启用异常处理表生成。C++ 的默认值。
- -fno-exceptions — 禁用异常处理表生成。C 的默认值。

**说明：**

此选项启用异常处理表生成。

-fno-exceptions 选项禁用异常处理表生成，从而产生更小的代码。使用此选项时，任何使用异常处理结构（如 try 块和 throw 语句）都会产生错误。异常规范（exception specification）会被解析但被忽略。它还会取消定义预处理器符号 __EXCEPTIONS。

**IDE 等效项：** 无

**替代选项：** 无

---

<!-- ==== PAGE 126 ==== -->

### ffunction-sections, Gy

将每个函数放在其自己的 COMDAT 段中。

**语法：**

```text
Linux OS:
-ffunction-sections

Windows OS:
/Gy
```

**参数：** 无

**默认值：** OFF — 编译器不将函数分离到 COMDAT 中。

**说明：**

此选项将每个函数放在其自己的 COMDAT 段中。

使用此编译器选项时，可以添加链接器选项 -Wl,--gc-sections（Linux）或 /link /OPT:REF（Windows），这将移除所有未使用的代码。

> 注意：将每个函数放入其自己的段中，可使链接器重新排列段以进行其他可能的优化。

**IDE 等效项：**
- Windows：Visual Studio: Code Generation > Enable Function-Level Linking
- Linux：Eclipse: None

**替代选项：** 无

**另请参阅：**
- fdata-sections, Gw compiler option

---

### fomit-frame-pointer

确定在优化中是否将 EBP 用作通用寄存器（general-purpose register）。

**语法：**

```text
Linux OS:
-fomit-frame-pointer
-fno-omit-frame-pointer
```

<!-- ==== PAGE 127 ==== -->

```text
Windows OS:
None
```

**参数：** 无

**默认值：** -fomit-frame-pointer — 在优化中将 EBP 用作通用寄存器。但是，默认值可能因以下情况而改变：

如果指定选项 -O0 或 -g，默认值为 -fno-omit-frame-pointer。

**说明：**

这些选项确定在优化中是否将 EBP 用作通用寄存器。选项 -fomit-frame-pointer 允许这种使用。选项 -fno-omit-frame-pointer 禁止这种使用。

某些调试器（debugger）期望 EBP 用作栈帧指针（stack frame pointer），除非如此，否则它们无法生成栈回溯（stack backtrace）。-fno-omit-frame-pointer 选项指示编译器为所有函数生成维护并使用 EBP 作为栈帧指针的代码，以便调试器无需执行以下操作即可生成栈回溯：

- 对于 -fno-omit-frame-pointer：使用 -O0 关闭优化

当您指定选项 -O0 或 -g 选项时，会设置 -fno-omit-frame-pointer 选项。当您指定选项 -O1、-O2 或 -O3 时，会设置 -fomit-frame-pointer 选项。

> 注意：在 Linux 上，目前 GCC 3.2 异常处理存在一个问题。因此，当为 C++ 安装了 GCC 3.2 且启用了异常处理（默认）时，编译器会忽略此选项。

**IDE 等效项：**
- Linux：Eclipse: Optimization > Provide Frame Pointer

**替代选项：** Linux：-fp（这是一个已弃用（deprecated）的选项）；Windows：无

**另请参阅：**
- momit-leaf-frame-pointer compiler option

---

### Gd

使 __cdecl 成为默认调用约定（calling convention）。

**语法：**

```text
Linux OS:
None
```

<!-- ==== PAGE 128 ==== -->

```text
Windows OS:
/Gd
```

**参数：** 无

**默认值：** ON — 默认调用约定为 __cdecl。

**说明：**

此选项使 __cdecl 成为默认调用约定。

**IDE 等效项：**
- Windows：Visual Studio: Advanced > Calling Convention
- Linux：Eclipse: None

**替代选项：** 无

**另请参阅：**
- C C++ Calling Conventions（C/C++ 调用约定）

---

### GR

启用或禁用 C++ 运行时类型信息（Runtime Type Information，RTTI）。

**语法：**

```text
Linux OS:
None

Windows OS:
/GR
/GR-
```

**参数：** 无

**默认值：** /GR — 启用 C++ 运行时类型信息（RTTI）。

**说明：**

此选项启用或禁用 C++ 运行时类型信息（RTTI）。

要禁用 C++ 运行时类型信息（RTTI），请指定选项 /GR-。

<!-- ==== PAGE 129 ==== -->

**IDE 等效项：**
- Windows：Visual Studio: Language > Enable Run-Time Type Information
- Linux：Eclipse: None

**替代选项：** 无

---

### guard

启用控制流保护（control flow protection）机制。

**语法：**

```text
Linux OS:
None

Windows OS:
/guard:keyword
```

**参数：** `keyword` 指定控制流保护机制。可能的值有：

- `cf[-]` — 告知编译器分析间接调用（indirect call）的有效目标的控制流，然后在运行时插入代码以验证这些目标。要显式禁用此选项，请指定 /guard:cf-。
- `cf,nochecks` — 告知编译器仅发出取地址函数（address-taken function）的表。不执行任何控制流检查。
- `ehcont[-]` — 告知编译器为二进制文件生成所有有效异常处理延续（exception handling continuation）目标的相对虚拟地址（relative virtual address，RVA）排序列表。它启用 EH Continuation Guard，在运行时用于 NtContinue 和 SetThreadContext 指令指针（instruction pointer）验证。要显式禁用此选项，请指定 /guard:ehcont-。

**默认值：** OFF — 控制流保护机制被禁用。

**说明：**

此选项启用控制流保护机制。

选项 /guard:cf、/guard:cf,nochecks 和 /guard:ehcont 必须同时传递给编译器和链接器。

使用 /guard:cf 编译的代码可以链接到未使用该选项编译的库和目标文件。

添加此选项是为了与 Microsoft 兼容。关键字 cf 和 ehcont 使用 Microsoft 实现。

<!-- ==== PAGE 130 ==== -->

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：**
- Windows：Visual Studio: Code Generation > Control Flow Guard
- Linux：Eclipse: None

**替代选项：** 无

---

### Gv

告知编译器在传递向量类型参数时使用向量调用约定（__vectorcall）。

**语法：**

```text
Linux OS:
None

Windows OS:
/Gv
```

**参数：** 无

**默认值：** OFF — 默认调用约定为 __cdecl。

**说明：**

此选项告知编译器在传递向量类型参数时使用向量调用约定（__vectorcall）。

它会使模块中的每个函数都编译为 __vectorcall，除非该函数声明了冲突的属性（attribute），或者函数名是 main。

添加此选项是为了与 Microsoft 兼容。

有关 __vectorcall 调用约定的更多详细信息，请参阅 Microsoft 文档。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

<!-- ==== PAGE 131 ==== -->

**IDE 等效项：**
- Windows：Visual Studio: Advanced > Calling Convention
- Linux：Eclipse: None

**替代选项：** 无

**另请参阅：**
- C C++ Calling Conventions（C/C++ 调用约定）

---

### m, Qm

告知编译器可以生成基于 CPUID 位的哪些指令集扩展（instruction set extension）。

**语法：**

```text
Linux OS:
-mcode

Windows OS:
/Qmcode
```

**参数：** `code` 指示编译器可以生成的基于 CPUID 位的指令集扩展。

选项 -m 的许多 Clang 设置都受支持。有关选项 -m 的 Clang 设置的更多信息，请参阅 Clang 文档。

**默认值：** 因情况而异 — 如果未指定选项 arch，默认目标架构支持 Intel® SSE2 指令。

**说明：**

此选项告知编译器可以生成基于 CPUID 位的哪些指令集扩展。

使用这些选项生成的代码应在任何兼容的、支持相应指令集的非 Intel 处理器上执行。

> 注意：选项 -m 和 /Qm 基于 CPUID 位启用特定的指令集。如果要启用命名微架构支持的所有指令，应使用选项 -march（Linux）或 /arch（Windows）。

<!-- ==== PAGE 132 ==== -->

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- x, Qx compiler option
- xHost, QxHost compiler option
- ax, Qax compiler option
- arch compiler option
- march compiler option

---

### m64, Qm64

告知编译器为特定架构生成代码。这是一个已弃用（deprecated）的旧版（legacy）选项，将在未来的版本中移除。

**语法：**

```text
Linux OS:
-m64

Windows OS:
/Qm64
```

**参数：** 无

**默认值：** -m64 或 /Qm64 — 编译器为 Intel® 64 架构生成代码。无论是否指定此选项，编译器都会这样做。

**说明：**

这些选项目前是旧版选项，将在未来的版本中移除。它们不执行任何操作。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

<!-- ==== PAGE 133 ==== -->

**替代选项：** 无

---

### m80387

指定编译器是否可以使用 x87 指令。

**语法：**

```text
Linux OS:
-m80387
-mno-80387

Windows OS:
None
```

**参数：** 无

**默认值：** -m80387 — 编译器可以使用 x87 指令。

**说明：**

此选项指定编译器是否可以使用 x87 指令。

如果指定选项 -mno-80387，则阻止编译器使用 x87 指令。如果编译器被迫生成 x87 指令，它会发出错误消息。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** -m[no-]x87

---

### march

告知编译器使用特定处理器的 CPU 特性集作为基线（baseline）生成代码。

**语法：**

```text
Linux OS:
-march=processor

Windows OS:
None
```

<!-- ==== PAGE 134 ==== -->

**参数：** `processor` 告知编译器可以使用哪些 CPU 特性。可能的值有：

- `nocona`、`core2`、`penryn`、`bonnell`、`atom`、`silvermont`、`slm`、`goldmont`、`goldmont-plus`、`tremont`、`gracemont`、`nehalem`、`corei7`、`westmere`、`sandybridge`、`corei7-avx`、`ivybridge`、`core-avx-i`、`haswell`、`core-avx2`、`broadwell`、`common-avx512`、`skylake`、`skylake-avx512`、`skx`、`cascadelake`、`cooperlake`、`cannonlake`、`icelake-client`、`rocketlake`、`icelake-server`、`tigerlake`、`sapphirerapids`、`alderlake`、`raptorlake`、`meteorlake`、`sierraforest`、`grandridge`、`graniterapids`、`emeraldrapids` — 使用指定 Intel® 处理器或微架构代码名的 CPU 特性集生成代码。
- `x86-64` — 为具有 64 位扩展的通用 CPU 生成代码。
- `x86-64-v2` — 为 Intel® SSE4.3、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 生成代码。
- `x86-64-v3` — 为 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、Intel® SSE4.3、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 生成代码。
- `x86-64-v4` — 为 Intel® 高级矢量扩展 512（Intel® AVX-512）基础指令、Intel® AVX-512 冲突检测指令（CDI）、Intel® AVX-512 双字和四字指令（DQI）、Intel® AVX-512 字节和字指令（BWI）以及 Intel® AVX-512 向量长度扩展（Vector Length Extensions，VLE）生成代码。

**默认值：** OFF — 如果未指定选项 -march，编译器可以生成 Intel® SSE2 和 SSE 指令。

**说明：**

此选项告知编译器使用特定处理器的 CPU 特性集作为基线生成代码。

<!-- ==== PAGE 135 ==== -->

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- xHost, QxHost compiler option
- x, Qx compiler option
- ax, Qax compiler option
- arch compiler option
- m compiler option

---

### masm

告知编译器使用选定的方言（dialect）生成汇编器输出文件。

**语法：**

```text
Linux OS:
-masm=dialect

Windows OS:
None
```

**参数：** `dialect` 是用于汇编器输出文件的方言。可能的值有：

- `att` — 告知编译器使用 AT&T* 语法生成汇编器输出文件。
- `intel` — 告知编译器使用 Intel 语法生成汇编器输出文件。

**默认值：** -masm=att — 编译器使用 AT&T* 语法生成汇编器输出文件。

**说明：**

此选项告知编译器使用选定的方言生成汇编器输出文件。

<!-- ==== PAGE 136 ==== -->

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### mauto-arch, Qauto-arch

告知编译器：如果存在性能收益，则为 x86 架构处理器生成多个特性特定的自动分发（auto-dispatch）代码路径。

**语法：**

```text
Linux OS:
-mauto-arch=value

Windows OS:
/Qauto-arch:value
```

**参数：** `value` 是您可以为选项 [Q]ax 指定的任何设置。

**默认值：** OFF — 不生成额外的执行路径。

**说明：**

此选项告知编译器：如果存在性能收益，则为 x86 架构处理器生成多个特性特定的自动分发代码路径。它还会生成一条基线代码路径。

此选项不能与任何可能需要 Intel 特定优化的选项（如 [Q]x 或 [Q]ax）一起使用。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- ax, Qax compiler option

---

<!-- ==== PAGE 137 ==== -->

### mbranches-within-32B-boundaries, Qbranches-within-32B-boundaries

告知编译器将分支和融合分支（fused branch）对齐到 32 字节边界，以获得更好的性能。

**语法：**

```text
Linux OS:
-mbranches-within-32B-boundaries
-mno-branches-within-32B-boundaries

Windows OS:
/Qbranches-within-32B-boundaries
/Qbranches-within-32B-boundaries-
```

**参数：** 无

**默认值：** -mno-branches-within-32B-boundaries 或 /Qbranches-within-32B-boundaries- — 分支和融合分支不对齐到 32 字节边界。

**说明：**

此选项告知编译器将分支和融合分支对齐到 32 字节边界，以获得更好的性能。

> 注意：使用此选项时，可能会影响二进制工具的使用体验，例如可调试性（debugability）。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### mintrinsic-promote, Qintrinsic-promote

启用包含需要特定 CPU 特性的内建函数（intrinsics）调用的函数，自动提升（promote）其目标架构以允许所需的特性。

<!-- ==== PAGE 138 ==== -->

**语法：**

```text
Linux OS:
-mintrinsic-promote

Windows OS:
/Qintrinsic-promote
```

**参数：** 无

**默认值：** OFF — 如果未指定此选项，并且您调用的内建函数需要指定（或默认）目标处理器不提供的 CPU 特性，将报告错误。

**说明：**

此选项启用包含需要特定 CPU 特性的内建函数调用的函数，自动提升其目标架构以允许所需的特性。

函数内的所有代码都将使用该目标架构编译，此类函数的生成代码在支持所需特性的处理器上无法正确执行。

您有责任在运行时守卫（guard）执行路径，以便程序在支持所需特性的处理器上运行时，此类函数不会被动态调用到。

> 注意：我们建议您使用 __attribute__((target(<required target>))) 来标记打算在特定目标架构上执行的函数，而不是使用此选项。此属性将提供明显更好的编译时错误检查。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### momit-leaf-frame-pointer

确定在叶函数（leaf function）中是省略还是保留帧指针（frame pointer）。

**语法：**

```text
Linux OS:
-momit-leaf-frame-pointer
-mno-omit-leaf-frame-pointer
```

<!-- ==== PAGE 139 ==== -->

```text
Windows OS:
None
```

**参数：** 无

**默认值：** 因情况而异 — 如果指定选项 -fomit-frame-pointer（或默认设置），默认值为 -momit-leaf-frame-pointer。如果指定选项 -fno-omit-frame-pointer，默认值为 -mno-omit-leaf-frame-pointer。

**说明：**

此选项确定在叶函数中是省略还是保留帧指针。它与选项 -f[no-]omit-frame-pointer 相关，该选项的设置对此选项有影响。

请考虑以下选项组合：

| 选项组合 | 结果 |
| ---- | ---- |
| -fomit-frame-pointer -momit-leaf-frame-pointer<br>或<br>-fomit-frame-pointer -mno-omit-leaf-frame-pointer | 两种组合与指定 -fomit-frame-pointer 相同。<br>所有例程都省略帧指针。 |
| -fno-omit-frame-pointer -momit-leaf-frame-pointer | 在这种情况下，叶例程省略帧指针，但其他例程将保留帧指针。<br>这是选项 -momit-leaf-frame-pointer 的预期效果。 |
| -fno-omit-frame-pointer -mno-omit-leaf-frame-pointer | 在这种情况下，由于 -fno-omit-frame-pointer 在所有例程中保留帧指针，因此 -mno-omit-leaf-frame-pointer 被忽略。<br>此组合与指定 -fno-omit-frame-pointer 相同。 |

提供此选项是为了与 gcc 兼容。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**IDE 等效项：**
- Windows：Visual Studio: None

<!-- ==== PAGE 140 ==== -->

- Linux：Eclipse: Optimization > Omit frame pointer for leaf routines

**替代选项：** 无

**另请参阅：**
- fomit-frame-pointer compiler option

---

### mtune, tune

为特定处理器执行优化，但不会导致使用扩展指令集（与 -march 不同）。

**语法：**

```text
Linux OS:
-mtune=processor

Windows OS:
/tune:processor
```

**参数：** `processor` 是编译器应为其执行优化的处理器。可能的值有：

- `generic` — 为编译器的默认行为优化代码。
- `alderlake`、`broadwell`、`cannonlake`、`cascadelake`、`cooperlake`、`goldmont`、`goldmont-plus`、`haswell`、`icelake-server`、`ivybridge`、`rocketlake`、`sandybridge`、`sapphirerapids`、`silvermont`、`skylake`、`skylake-avx512`、`tigerlake`、`tremont` — 为支持指定 Intel® 处理器或微架构代码名的处理器优化代码。
- `core-avx2` — 为支持 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令的处理器优化代码。

