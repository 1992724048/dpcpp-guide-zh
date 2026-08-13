<!-- ==== PAGE 74 ==== -->

### nolib-inline

禁用标准库函数或内建函数（intrinsic function）的内联展开。

**语法：**

```text
Linux OS:
-nolib-inline

Windows OS:
None
```

**参数：** 无

**默认值：** OFF

**说明：**

编译器会内联展开许多标准库和内建函数。此选项禁用标准库或内建函数的内联展开，防止这些函数的内联展开产生意外结果。

> 注意：此选项仅适用于 host 编译。当启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项：**
- Windows：Visual Studio：None
- Linux：Eclipse：Optimization > Disable Intrinsic Inline Expansion

**替代选项：** 无

---

### O

指定应用程序的代码优化。

**语法：**

```text
Linux OS:
-O[n]

Windows OS:
/O[n]
```

<!-- ==== PAGE 75 ==== -->

**参数：** `n` 是优化级别。可能值为 1、2 或 3。在 Linux* 系统上，还可以指定 0。

**默认值：** O2 — 针对代码速度进行优化。但在 Linux* 系统上，如果指定了选项 -g，则默认为 -O0，除非命令行中还显式指定了选项 -O2（或更高）。

**说明：**

此选项指定应用程序的代码优化。

| 选项 | 说明 |
| --- | --- |
| O（Linux*） | 与指定 O2 相同。 |
| O0（Linux） | 禁用所有优化。此选项可能设置其他选项。这由编译器决定，具体取决于您使用的操作系统和体系结构。所设置的选项可能随版本发布而变化。 |
| O1 | 启用以提高速度为目标的优化，并禁用一些会增加代码大小并影响速度的优化。为限制代码大小，此选项会禁用可能复制代码的优化，例如自动函数内联、循环展开和函数克隆。此选项可能设置其他选项。这由编译器决定，具体取决于您使用的操作系统和体系结构。所设置的选项可能随版本发布而变化。对于代码规模非常大、分支众多、且执行时间不受循环内代码主导的应用程序，O1 选项可提高其性能。 |

<!-- ==== PAGE 76 ==== -->

| 选项 | 说明 |
| --- | --- |
| O2 | 启用以提高速度为目标的优化。这是通常推荐的优化级别。在 O2 及更高级别启用向量化。此选项还启用：<br>• 内建函数的内联<br>• 文件内过程间优化（interprocedural optimization，IPO），包括：<br>• 内联<br>• 常量传播<br>• 前向替换<br>• 例程属性传播<br>• 变量取地址分析<br>• 死静态函数消除<br>• 移除未引用的变量<br>• 以下提升性能的能力：<br>• 常量传播<br>• 复制传播<br>• 死代码消除<br>• 全局寄存器分配<br>• 全局指令调度和控制推测<br>• 循环展开<br>• 优化的代码选择<br>• 部分冗余消除<br>• 强度削减/归纳变量简化<br>• 变量重命名<br>• 异常处理优化<br>• 尾递归<br>• 窥孔优化<br>• 结构赋值降级和优化<br>• 死存储消除<br>此选项可能设置其他选项，尤其是针对代码速度进行优化的选项。这由编译器决定，具体取决于您使用的操作系统和体系结构。所设置的选项可能随版本发布而变化。此内容不适用于 SYCL。在 Linux 系统上，如果您使用优化（选项 -O2 或更高）进行编译且启用了调试（选项 -g），则默认启用 -debug inline-debug-info 选项。共享库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。 |
| O3 | 执行 O2 优化，并启用更激进的循环变换，例如融合（Fusion）、块展开与合并（Block-Unroll-and-Jam）以及 IF 语句合并。此选项可能设置其他选项。这由编译器决定，具体取决于您使用的操作系统和体系结构。所设置的选项可能随版本发布而变化。除非进行循环和内存访问变换，否则 O3 优化可能不会带来更高的性能。在某些情况下，与 O2 优化相比，这些优化可能会使代码变慢。O3 选项推荐用于具有大量使用浮点计算的循环、且处理大数据集的应用程序。共享库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。 |

命令行中最后指定的 O 选项优先于其他任何选项。

> 注意：在 Windows 上，Microsoft Visual Studio C++ 编译器目前支持选项 /O2 作为最高优化级别。Intel 编译器在 /O3 选项下支持额外的优化，如下所述。

**IDE 等效项：**
- Windows：Visual Studio：Optimization > Optimization
- Linux：Eclipse：General > Optimization Level

**替代选项：**
- O0：Linux：None；Windows：/Od

**另请参阅：**
- Od compiler option

---

<!-- ==== PAGE 77 ==== -->

### Od

禁用所有优化。

**语法：**

```text
Linux OS:
None

Windows OS:
/Od
```

**参数：** 无

**默认值：** OFF — 编译器执行默认优化。

**说明：**

此选项禁用所有优化。它可用于选择性优化，例如组合使用 /Od 和 /Ob1（禁用所有优化，但启用内联）。

**IDE 等效项：**
- Visual Studio：Optimization > Optimization
- Eclipse：None

**替代选项：** Linux：-O0；Windows：None

**另请参阅：**
- O compiler option（参见 O0）

---

<!-- ==== PAGE 78 ==== -->

### Ofast

设置某些激进的选项以提升应用程序的速度。

**语法：**

```text
Linux OS:
-Ofast

Windows OS:
None
```

**参数：** 无

**默认值：** OFF — 未启用提升速度的激进优化。

**说明：**

此选项可提升应用程序的速度。提供此选项是为了与 gcc 兼容。

> 注意：此选项仅适用于 host 编译。当启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- O compiler option
- fast compiler option
- fp-model, fp compiler option

---

### Os

启用不增加代码大小的优化；生成的代码大小比 O2 更小。

**语法：**

```text
Linux OS:
-Os

Windows OS:
/Os
```

<!-- ==== PAGE 79 ==== -->

**参数：** 无

**默认值：** OFF — 优化以代码速度为目标。但是，如果指定了 O1，则默认值为 Os。

**说明：**

此选项启用不增加代码大小的优化；生成的代码大小比 O2 更小。它会禁用一些为获得微小速度收益而增加代码大小的优化。此选项告知编译器优先采用减少代码大小的变换，而非产生最大性能的变换。

**IDE 等效项：**
- Visual Studio：Optimization > Favor Size or Speed
- Eclipse：None

**替代选项：** 无

**另请参阅：**
- O compiler option
- Ot compiler option

---

### Ot

启用所有速度优化。

**语法：**

```text
Linux OS:
None

Windows OS:
/Ot
```

**参数：** 无

**默认值：** /Ot — 优化以代码速度为目标。如果指定了 Od，则禁用所有优化。如果指定了 O1，则默认值为 Os。

**说明：**

此选项启用所有速度优化。

<!-- ==== PAGE 80 ==== -->

**IDE 等效项：**
- Windows：Visual Studio：Optimization > Favor Size or Speed
- Linux：Eclipse：None

**替代选项：** 无

**另请参阅：**
- O compiler option
- Os compiler option

---

### Ox

启用最大优化。

**语法：**

```text
Linux OS:
None

Windows OS:
/Ox
```

**参数：** 无

**默认值：** OFF — 编译器不启用优化。

**说明：**

编译器通过组合以下选项启用最大优化：
- /Oi
- /Ot

**IDE 等效项：**
- Windows：Visual Studio：Optimization > Optimization
- Linux：Eclipse：None

**替代选项：** 无

---

<!-- ==== PAGE 81 ==== -->

## Advanced Optimization Options（高级优化选项）

本节包含与高级优化相关的编译器选项的说明。这些选项按字母顺序列出。

### ffreestanding, Qfreestanding

确保编译在独立环境（freestanding environment）中进行。

**语法：**

```text
Linux OS:
-ffreestanding

Windows OS:
/Qfreestanding
```

**参数：** 无

**默认值：** OFF — 编译期间使用标准库。

**说明：**

此选项确保编译在独立环境中进行。编译器假设标准库可能不存在，且程序启动不一定在 main 处。此环境符合 C 和 C++ 标准中所述的独立环境的定义。需要此类环境的应用程序示例是操作系统内核。

> 注意：指定此选项时，编译器将不假定存在特定于编译器的库。它只会生成源代码中出现的调用。

> 注意：此选项仅适用于 host 编译。当启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fjump-tables

确定是否为 switch 语句生成跳转表（jump table）。

<!-- ==== PAGE 82 ==== -->

**语法：**

```text
Linux OS:
-fjump-tables
-fno-jump-tables

Windows OS:
None
```

**参数：** 无

**默认值：** -fjump-tables — 编译器可以对 switch 语句使用跳转表。

**说明：**

此选项确定是否为 switch 语句生成跳转表。选项 -fno-jump-tables 阻止编译器为 switch 语句生成跳转表。此操作无条件执行，与任何生成代码的性能考虑无关。选项 -fno-jump-tables 还阻止编译器在优化过程中在内部创建 switch 语句。在编译以某种方式加载、导致跳转表重定位（relocation）无法解析的目标文件时，请将 -fno-jump-tables 与 -fpic 一起使用。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fpic compiler option

---

### fvec-allow-scalar-stores, Qvec-allow-scalar-stores

确保显式 simd 循环的向量化。

**语法：**

```text
Linux OS:
-fvec-allow-scalar-stores
-fno-vec-allow-scalar-stores

Windows OS:
/Qvec-allow-scalar-stores
/Qvec-allow-scalar-stores-
```

**参数：** 无

<!-- ==== PAGE 83 ==== -->

**默认值：** -fno-vec-allow-scalar-stores 或 /Qvec-allow-scalar-stores- — 不确保显式 simd 循环的向量化。

**说明：**

此选项确保显式 simd 循环（如由 #pragma omp simd 指定的循环）的向量化。即使 simd 循环包含对未标记为 private、lastprivate 或 reduction 的标量变量的存储，也会进行此向量化。

OpenMP* 规范规定，显式 simd 循环中对标量变量的任何存储都必须在相应的指令（directive）中标识为 private、lastprivate 或 reduction。对违反此规则的循环进行向量化可能会生成不正确的代码，尤其是当标量变量在循环内被重复使用时。强烈建议您遵循该规范。但是，如果您确信此循环可以安全地向量化（即您收到了错误的错误消息），则可以通过指定此选项强制进行向量化。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下为使用此选项的示例：

```text
Linux:
icpx -O3 -c -fvec-allow-scalar-stores simd.cpp -o simd.o

Windows:
icx /O3 /c /Qvec-allow-scalar-stores simd.cpp -o simd.o
```

---

### fvec-non-loop-argument-load, Qvec-non-loop-argument-load

确定非循环向量化器（non-loop vectorizer）是否为优化而组合加载。

**语法：**

```text
Linux OS:
-fvec-non-loop-argument-load
-fno-vec-non-loop-argument-load

Windows OS:
/Qvec-non-loop-argument-load
/Qvec-non-loop-argument-load-
```

**参数：** 无

<!-- ==== PAGE 84 ==== -->

**默认值：** -fvec-non-loop-argument-load 或 /Qvec-non-loop-argument-load — 非循环向量化器在有利时组合加载。

**说明：**

当设置此选项（默认）时，非循环向量化器在看起来有利时组合加载。当禁用此选项时，对于从作为参数传递给正在优化的函数的地址进行的加载，如果这些加载非常接近函数开头，非循环向量化器将不会组合它们。在极少数情况下，当函数的调用方最近修改了至少一个相同存储位置时，这有助于防止处理器停顿。

此选项对循环向量化器没有影响。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下为使用此选项的示例：

```text
Linux:
icpx -O2 -c -fno-vec-non-loop-argument-load test.cpp -o test.o

Windows:
icx -O2 -c /Qvec-non-loop-argument-load- test.cpp -o test.o
```

---

### fvec-peel-loops, Qvec-peel-loops

启用剥离循环（peel loop）向量化。

**语法：**

```text
Linux OS:
-fvec-peel-loops
-fno-vec-peel-loops

Windows OS:
/Qvec-peel-loops
/Qvec-peel-loops-
```

**参数：** 无

**默认值：** -fno-vec-peel-loops 或 /Qvec-peel-loops- — 不进行剥离循环向量化。

<!-- ==== PAGE 85 ==== -->

**说明：**

此选项启用循环向量化期间创建的剥离循环的向量化。它使编译器执行额外的步骤来向量化剥离循环，该剥离循环是为了改善主向量化循环中内存引用的对齐而创建的。

仅当通过指定选项 -fvec-with-mask 或 /Qvec-with-mask 启用向量化的掩码模式（masked mode）时，剥离循环才能被向量化。

剥离循环的向量化无法强制执行，因为编译器使用成本模型（cost model）来决定是否应进行向量化。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fvec-with-mask, Qvec-with-mask compiler option
- fvec-remainder-loops, Qvec-remainder-loops compiler option

---

### fvec-remainder-loops, Qvec-remainder-loops

启用余数循环（remainder loop）向量化。

**语法：**

```text
Linux OS:
-fvec-remainder-loops
-fno-vec-remainder-loops

Windows OS:
/Qvec-remainder-loops
/Qvec-remainder-loops-
```

**参数：** 无

**默认值：** -fno-vec-remainder-loops 或 /Qvec-remainder-loops- — 不进行余数循环向量化。

**说明：**

此选项启用循环向量化期间创建的余数循环的向量化。它使编译器执行额外的步骤来向量化为主向量化循环创建的余数循环。

编译器使用成本模型来确定余数循环的向量因子（vector factor）和向量化模式。

可以使用循环上的 #pragma vector vecremainder 强制进行余数循环的向量化。

**IDE 等效项：** 无

<!-- ==== PAGE 86 ==== -->

**替代选项：** 无

**另请参阅：**
- fvec-vec-peel-loops, Qvec-peel-loops compiler option
- fvec-with-mask, Qvec-with-mask compiler option
- pragma vector

---

### fvec-with-mask, Qvec-with-mask

启用对短迭代次数（short trip-count）循环的带掩码（masking）向量化。

**语法：**

```text
Linux OS:
-fvec-with-mask
-fno-vec-with-mask

Windows OS:
/Qvec-with-mask
/Qvec-with-mask-
```

**参数：** 无

**默认值：** -fno-vec-with-mask 或 /Qvec-with-mask- — 不对短迭代次数循环进行带掩码向量化。

**说明：**

此选项启用一种特殊的向量化模式，适用于编译时已知迭代次数较少的循环。向量化期间创建的剥离循环和余数循环也属于此类别。

在此模式下，编译器使用一个向量因子，该因子是大于已知（最大）循环迭代次数的最小 2 的幂整数。通常，此类向量化循环有一次迭代的大部分操作被掩码。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fvec-vec-peel-loops, Qvec-peel-loops compiler option
- fvec-remainder-loops, Qvec-remainder-loops compiler option

---

<!-- ==== PAGE 87 ==== -->

### ipp-link, Qipp-link

控制编译器是链接到静态还是动态线程化的 Intel® Integrated Performance Primitives（Intel® IPP）运行时库。

**语法：**

```text
Linux OS:
-ipp-link[=lib]

Windows OS:
/Qipp-link[:lib]
```

**参数：** `lib` 指定要使用的 Intel® IPP 库。可能的值有：

- `static` — 告知编译器链接到一组静态运行时库。
- `dynamic` — 告知编译器链接到一组动态线程化运行时库。

**默认值：** dynamic — 编译器链接到 Intel® IPP 动态运行时库集。但是，如果指定了 Linux* 选项 -static，则编译器链接到静态运行时库集。

**说明：**

此选项控制编译器是链接到静态还是动态线程化的 Intel® Integrated Performance Primitives（Intel® IPP）运行时库。

要使用此选项，还必须指定 [Q]ipp 选项。

> 注意：此选项仅适用于 host 编译。当启用设备卸载（offload）时，它不影响特定于设备的编译。

**产品与性能信息：**

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- ipp, Qipp compiler option

---

<!-- ==== PAGE 88 ==== -->

### mno-gather, Qgather-

禁用自动向量化中 gather 指令的生成。

**语法：**

```text
Linux OS:
-mno-gather

Windows OS:
/Qgather-
```

**参数：** 无

**默认值：** OFF — 自动向量化中启用 gather 指令。

**说明：**

此选项禁用自动向量化中 gather 指令的生成。

> 注意：此选项仅适用于 host 编译。当启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下为使用此选项的示例：

```text
Linux:
icx -c -mno-gather t.c
icpx -c -mno-gather -mno-scatter t.cpp

Windows:
icx /c /Qgather- t.c
icx /c /Qgather- /Qscatter- t.cpp
```

**另请参阅：**
- mno-scatter, Qscatter- compiler option

---

### mno-scatter, Qscatter-

禁用自动向量化中 scatter 指令的生成。

<!-- ==== PAGE 89 ==== -->

**语法：**

```text
Linux OS:
-mno-scatter

Windows OS:
/Qscatter-
```

**参数：** 无

**默认值：** OFF — 自动向量化中启用 scatter 指令。

**说明：**

此选项禁用自动向量化中 scatter 指令的生成。

> 注意：此选项仅适用于 host 编译。当启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下为使用此选项的示例：

```text
Linux:
icx -c -mno-gather -mno-scatter t.cpp

Windows:
icx /c /Qgather- /Qscatter- t.cpp
```

**另请参阅：**
- mno-gather, Qgather- compiler option

---

### qactypes, Qactypes

确定编译器在进行 CPU 编译时，是否在头文件搜索中包含 Algorithmic C（AC）数据类型文件夹，并链接到 AC 数据类型库。

**语法：**

```text
Linux OS:
-qactypes
-qno-actypes
```

<!-- ==== PAGE 90 ==== -->

```text
Windows OS:
/Qactypes
/Qactypes-
```

**参数：** 无

**默认值：** OFF — 编译器在进行 CPU 编译时不搜索 Algorithmic C（AC）数据类型文件夹中的头文件，也不链接到 AC 数据类型库。因此，AC 数据类型不能在源程序中使用。

**说明：**

此选项确定编译器在搜索头文件时是否包含 Algorithmic C（AC）数据类型文件夹，并在 CPU 编译时链接到 AC 数据类型库。

AC 数据类型支持任意精度整数、固定精度整数和任意精度浮点数据类型。它们构建在 _ExtInt 扩展整数类型类之上。

指定选项 [q 或 Q]actypes 时，默认进行动态链接。您不能静态链接到 AC 数据类型库。

**Linux：**

驱动程序必须显式地将库名称添加到链接命令中。您必须使用选项 -qactypes 执行链接，以引入依赖库。

**Windows：**

此选项向编译后的代码添加指令（directive），链接器无需驱动程序进一步输入即可读取。您无需指定单独的链接命令。

> 注意：此选项可能影响目标编译，因为它启用了头文件和库。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下为使用此选项的示例：

```text
Linux:
icpx -qactypes file.cpp

Windows:
icx /Qactypes file.cpp
```

---

<!-- ==== PAGE 91 ==== -->

### qdaal, Qdaal

告知编译器链接到 Intel® oneAPI Data Analytics Library（oneDAL）中的某些库。

**语法：**

```text
Linux OS:
-qdaal[=lib]

Windows OS:
/Qdaal[:lib]
```

**参数：** `lib` 指示应链接哪些 oneDAL 库文件。可能的值有：

- `parallel` — 告知编译器使用线程化的 oneDAL 库进行链接。如果在不带 lib 的情况下指定此选项，这是默认值。
- `sequential` — 告知编译器使用非线程化的 oneDAL 库进行链接。

**默认值：** OFF — 编译器不链接到 oneDAL。

**说明：**

此选项告知编译器链接到 Intel® oneAPI Data Analytics Library（oneDAL）中的某些库。

在 Linux* 系统上，指定此选项时包含关联的 oneDAL 头文件。

> 注意：在 Windows* 系统上，此选项向编译后的代码添加指令（directive），链接器无需编译器驱动程序进一步输入即可读取这些指令。您无需指定单独的链接命令。
>
> 在 Linux* 系统上，驱动程序必须显式地将库名称添加到链接命令中。您必须使用选项 -qdaal 执行链接，以引入依赖库。

**产品与性能信息：**

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：**
- Visual Studio：None
- Eclipse：Performance Library Build Components -> Use Intel® oneAPI Data Analytics Library

**替代选项：** Linux：-daal（此选项已弃用）

**另请参阅：**
- Using Intel® Performance Libraries

---

<!-- ==== PAGE 92 ==== -->

### qipp, Qipp

告知编译器链接到部分或全部 Intel® Integrated Performance Primitives（Intel® IPP）库。

**语法：**

```text
Linux OS:
-qipp[=lib]

Windows OS:
/Qipp[:lib]
```

**参数：** `lib` 指示编译器应链接到的 Intel® IPP 库。可能的值有：

- `common` — 告知编译器使用主库集进行链接。如果在不带 lib 的情况下指定此选项，这是默认值。
- `crypto` — 告知编译器使用 Intel® Cryptography Primitives Library 进行链接。
- `nonpic`（仅 Linux*）— 告知编译器使用不含位置无关代码（position-independent code）的库版本进行链接。
- `nonpic_crypto`（仅 Linux）— 告知编译器使用 Intel® Cryptography Primitives Library 进行链接。它使用不含位置无关代码的库版本。

**默认值：** OFF — 编译器不链接到 Intel® IPP 库。

**说明：**

此选项告知编译器链接到部分或全部 Intel® IPP 库，并包含 Intel® IPP 头文件。

[Q]ipp-link 选项控制编译器是链接到静态、动态线程化还是静态线程化的 Intel® IPP 运行时库。

<!-- ==== PAGE 93 ==== -->

> 注意：在 Windows* 系统上，此选项向编译后的代码添加指令（directive），链接器无需编译器驱动程序进一步输入即可读取这些指令。您无需指定单独的链接命令。
>
> 在 Linux* 系统上，驱动程序必须显式地将库名称添加到链接命令中。您必须使用选项 qipp 执行链接，以引入依赖库。

**产品与性能信息：**

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：**
- Visual Studio：None
- Eclipse：Performance Library Build Components > Use Intel(R) Integrated Performance Primitives Libraries

**替代选项：** 无

**另请参阅：**
- ipp-link, Qipp-link compiler option

---

### qmkl, Qmkl

告知编译器链接到 Intel® oneAPI Math Kernel Library（oneMKL）中的某些库。在 Windows 系统上，必须在编译时指定此选项。

**语法：**

```text
Linux OS:
-qmkl[=lib]

Windows OS:
/Qmkl[:lib]
```

**参数：** `lib` 指示应链接哪些 oneMKL 库文件。可能的值有：

- `parallel` — 告知编译器使用 oneMKL 中的线程化库进行链接。如果在不带 lib 的情况下指定此选项，这是默认值。
- `sequential` — 告知编译器使用 oneMKL 中的顺序库进行链接。
- `cluster` — 告知编译器使用 oneMKL 中的集群特定库和顺序库进行链接。

<!-- ==== PAGE 94 ==== -->

**默认值：** OFF — 编译器不链接到 oneMKL 库。

**说明：**

此选项告知编译器链接到 Intel® oneAPI Math Kernel Library（oneMKL）中的某些库。

在 Linux* 系统上，指定 -qmkl 时默认进行动态链接。要以静态方式链接 oneMKL，必须指定：

```text
-qmkl -static-intel
```

在 Windows* 系统上，指定 /Qmkl 时默认进行静态链接。要以动态方式链接 oneMKL，必须指定：

```text
/Qmkl /MD
```

如果命令行中同时指定了选项 -qmkl（或 /Qmkl）和 -qmkl-ilp64（或 /Qmkl-ilp64），则最右侧指定的选项优先。

有关使用 oneMKL 库的更多信息，请参阅标题为：Intel® oneAPI Math Kernel Library Link Line Advisor 的文章。

> 注意：如果在命令行中指定了选项 [q 或 Q]mkl 和 -fsycl，则您将链接到组合的 oneMKL* SYCL 库。要链接到特定的 oneMKL SYCL 库，请指定选项 [q 或 Q]mkl、-fsycl 和 [q 或 Q]mkl-sycl-impl。

> 注意：在 Windows* 系统上，此选项向编译后的代码添加指令（directive），链接器无需编译器驱动程序进一步输入即可读取这些指令。您无需指定单独的链接命令。
>
> 在 Linux* 系统上，驱动程序必须显式地将库名称添加到链接命令中。您必须使用选项 -qmkl 执行链接，以引入依赖库。

> 注意：如果指定了选项 [q 或 Q]mkl 或 [q 或 Q]qmkl=parallel，并且还指定了选项 [Q]tbb，则编译器链接到标准线程化版本的 oneMKL。但是，如果指定了 [q 或 Q]mkl 或 [q 或 Q]qmkl=parallel，并且还指定了选项 [Q]tbb 和选项 [q 或 Q]openmp，则编译器链接到 OpenMP* 线程化版本的 oneMKL。

**IDE 等效项：**
- Visual Studio：None
- Eclipse：Performance Library Build Components > Use Intel® oneAPI Math Kernel Library

**替代选项：** 无

**另请参阅：**
- qmkl-ilp64, Qmkl-ilp64 compiler option
- qmkl-sycl-impl, Qmkl-sycl-impl compiler option
- static-intel compiler option
- MD compiler option

---

<!-- ==== PAGE 95 ==== -->

### qmkl-ilp64, Qmkl-ilp64

告知编译器链接到 Intel® oneAPI Math Kernel Library（oneMKL）的 ILP64 专用版本。在 Windows 系统上，必须在编译时指定此选项。

**语法：**

```text
Linux OS:
-qmkl-ilp64[=lib]

Windows OS:
/Qmkl-ilp64[:lib]
```

**参数：** `lib` 指示应链接哪些 ILP64 专用的 oneMKL 库文件。可能的值有：

- `parallel` — 告知编译器使用 oneMKL 中的线程化库进行链接。如果在不带 lib 的情况下指定此选项，这是默认值。
- `sequential` — 告知编译器使用 oneMKL 中的顺序库进行链接。
- `cluster` — 告知编译器使用 oneMKL 中的集群特定库和顺序库进行链接。

**默认值：** OFF — 编译器不链接到 oneMKL 库。

**说明：**

此选项告知编译器链接到 Intel® oneAPI Math Kernel Library（oneMKL）的 ILP64 专用版本。

如果命令行中同时指定了选项 -qmkl-ilp64（或 /Qmkl-ilp64）和 -qmkl（或 /Qmkl），则最右侧指定的选项优先。

有关使用 oneMKL 库的更多信息，请参阅标题为：Intel® oneAPI Math Kernel Library Link Line Advisor 的文章。

**Linux：**

指定 -qmkl-ilp64 时默认进行动态链接。要以静态方式链接 oneMKL，必须指定：

```text
-qmkl-ilp64 -static-intel
```

编译器驱动程序（compiler driver）必须将库名称显式添加到链接命令中。您必须使用选项 -qmkl-ilp64 执行链接，以引入依赖库。

<!-- ==== PAGE 96 ==== -->

**Windows：**

指定 /Qmkl-ilp64 时默认进行静态链接。要以动态方式链接 oneMKL，必须指定：

```text
/Qmkl-ilp64 /MD
```

此选项向编译后的代码添加指令（directive），链接器无需编译器驱动程序进一步输入即可读取这些指令。您无需指定单独的链接命令。

**IDE 等效项：**
- Visual Studio：Intel Libraries for oneAPI > Use ILP64 interfaces
- Eclipse：Use Intel® oneAPI Math Kernel Library > Use ILP64 interfaces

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
