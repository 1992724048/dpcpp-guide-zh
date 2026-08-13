<!-- ==== PAGE 390 ==== -->

浮点运算（Floating-Point Operations）

/showIncludes
/TC
/Tc<source file>
/TP
/Tp<source file>
/u
/U<name>
/vd<n>
/vmg
/vmv
/W<n>
/Wall
/WX
/X
/Y-
/Yc[<file>]
/Yu[<file>]
/Z7
/Zc:<arg1>[, <arg2>]
/Zg
/Zi
/ZI
/Zl
/Zp[<n>]
/Zs
# Floating-Point Operations（浮点运算）

本章包含有关浮点运算的信息，包括 IEEE 浮点运算，并提供可帮助您提高浮点应用程序性能的指南。

## Programming Tradeoffs in Floating-Point Applications（浮点应用程序中的编程权衡）

一般而言，浮点应用程序的编程目标可分为以下几类：

- 准确性（Accuracy）：应用程序产生的结果接近正确结果。
- 可重现性和可移植性（Reproducibility and portability）：应用程序在不同的运行、不同的构建选项集、不同的编译器、不同的平台和不同的架构上产生一致的结果。

<!-- ==== PAGE 391 ==== -->

- 性能（Performance）：应用程序生成快速、高效的代码。

根据应用程序的目标，您需要在这些目标之间进行权衡。例如，如果您正在开发 3D 图形引擎，性能可能是最重要的考虑因素，而可重现性和准确性则是次要考虑因素。

编译器的默认行为是为性能而编译。有多种选项可用于根据特定目标调整您的应用程序。广义上讲，有浮点专用选项，例如 -fp-model (Linux*) 或 /fp (Windows*) 选项，以及快速但低精度的选项，例如 [Q]imf-max-error 选项（仅限主机）。当您指定这些不同的编译器选项时，编译器的优化和代码生成方式会有所不同。通过仔细平衡您的编程目标并在这些目标之间进行权衡，来选择适当的编译器选项。其中一些选项可能会影响所调用的数学例程的选择。

## Use Floating-Point Options（使用浮点选项）

编译器的默认行为是使用 fp-model=fast。在此模式下，会选择数学库函数的低精度版本。对于主机代码，这只会影响已被向量化（vectorized）的调用。对于目标代码，确切效果将因目标而异。

对于 GPU 设备，使用 fp-model=fast 会启用函数的低精度版本。低精度实现符合 OpenCL™ 规范。使用最多四个末位单位（units-in-the-last-place，ULP）的 Short Vector Math Library（SVML）函数（这相当于使用 -fimf-precision=medium）。

使用 fp-model=precise 时，主机代码将对标量调用和 SVML 调用使用高精度实现。目标设备使用符合 SYCL* 规范的实现，该规范不如主机实现精确，但比 fp-model=fast 更精确。

以下面的代码为例：

```c
float t0, t1, t2;
 ...
t0=t1+t2+4.0f+0.1f;
```

如果您指定 -fp-model precise（Linux）或 /fp:precise（Windows）选项以优先保证准确性，编译器会生成以下汇编代码：

```asm
movss     xmm0, _t1 
addss     xmm0, _t2 
addss     xmm0, DWORD PTR _Cnst4.0 
addss     xmm0, DWORD PTR _Cnst0.1 
movss     DWORD PTR _t0, xmm0
```

该汇编代码遵循与原始源代码相同的语义。

如果您指定 -fp-model fast（Linux）或 /fp:fast（Windows）选项以优先保证性能，编译器会生成以下汇编代码：

```asm
movss     xmm0, DWORD PTR _Cnst4.1 
addss     xmm0, DWORD PTR _t1 
addss     xmm0, DWORD PTR _t2 
movss     DWORD PTR _t0, xmm0
```

该代码使用 Intel® 流式 SIMD 扩展（Intel® SSE）指令并预先计算 4.0f + 0.1f，从而最大限度地提高性能。由于中间舍入误差更大，它不如第一种实现精确。它无法提供可重现的结果，因为它必须重新排列加法顺序以预先计算 4.0f + 0.1f。当启用 -ffast-math（Windows/Linux）、/fp:fast（Windows）或 -fp-model=fast（Linux）中的任一选项时，运算顺序由编译器决定。-ffast-math 还会禁用对 NaN/INF 和 errno 的支持。根据上下文可能使用不同的顺序，并且并非所有编译器都会选择相同的顺序。

对于许多其他应用程序，考虑因素可能更复杂。

<!-- ==== PAGE 392 ==== -->

## Tune Compilation Accuracy（调整编译准确性）

通常，-fp-model 选项可控制准确性。但是，编译器提供了命令行选项，可以方便地控制数学函数的准确性，并利用随编译器提供的 Intel 数学库所提供的性能/准确性权衡。这些选项在以下场景中很有帮助：

- 在其他方面允许"快速"优化的同时使用高精度实现
- 在其他方面禁用"快速"优化的同时使用更快但精度较低的实现

您可以通过命令行界面为所有数学函数或选定的数学函数集指定准确性，其精确程度可高于低、中或高三级粒度。

您可以将准确性要求指定为一组函数属性，编译器使用这些属性在数学库中选择合适的函数实现。例如，使用以下选项为所有单精度、双精度、长双精度和四精度函数指定两个 ULP 的相对误差：

```
-fimf-max-error=2
```

要为 sin 函数指定十二位精度，请使用：

```
-fimf-accuracy-bits=12:sin
```

要为 sin 函数指定十个 ULP 的相对误差，并为正在编译的源文件中调用的其他数学函数指定四个 ULP，请使用：

```
-fimf-max-error=10:sin -fimf-max-error=4
```

在 Windows 系统上，编译器根据 /fp 选项设置定义 max-error 属性的默认值。在 /fp:fast 模式下，编译器为该调用设置 max-error=4.0。否则，设置 max-error=0.6。

对于主机代码的高精度浮点选项，请使用 --fimf-precision 选项。对于设备代码的高精度浮点选项，请使用 -f[no-]approx-func 选项。

在 Windows 上，使用 /fp:precise 选项可进行更精确的浮点 SYCL 运算。

注意：OpenCL™ 标准为每个浮点运算（如 cos()）提供了指导，指定了符合要求的设备必须支持的最大 ULP 偏差。例如，对于余弦函数，符合要求的设备的 ULP 偏差不能高于 4。但是，使用默认的快速浮点运算，ULP 偏差很可能高于 OpenCL™ 标准的要求。

## Dispatching of Math Routines（数学例程的分派）

当编译配置指定了代码所针对调优的目标 CPU，并且可用于代码编译的指令集不窄于调优目标 CPU 中可用的指令集时，编译器会将来自 libm 和 svml 库的例程调用优化为直接的 CPU 特定调用。

注意：除了返回正确舍入结果（<= 0.5 ULP 误差）的函数外，您不能依赖从不同类型的设备获得逐位相同的结果。这主要是由于数学库函数的实现存在差异，这些函数针对设备上可用的指令集进行了优化。

<!-- ==== PAGE 393 ==== -->

使用浮点选项要求数学库例程的高精度实现将减少此问题的影响，但无法消除它。根据被编译程序所使用的算法，小误差可能会被复合放大。

使用精度较低的实现可能会放大差异。例如，如果以四个 ULP 误差的实现调用 cos() 函数，所有设备都将返回在理论精确结果四个 ULP 范围内的结果，但无法保证两个不同的设备在该误差范围内返回相同的结果。

另请参阅

- fimf-max-error、Qimf-max-error 编译器选项
- fp-model、fp 编译器选项

## Floating-Point Optimizations（浮点优化）

应用程序性能是编译器的重要目标，即使在默认优化级别下也是如此。许多优化涉及可能影响应用程序浮点行为的转换，例如在编译时计算常量表达式、将不变表达式提升出循环，或更改表达式的求值顺序。这些优化通常有助于编译器生成尽可能高效的代码。但是，这些优化可能与应用程序的浮点要求相悖。

某些优化与对 ANSI 或 ISO C 和 C++ 标准的严格解释不一致。此类优化可能导致舍入差异和浮点结果的小幅变化，这些结果可能比符合 ANSI 的结果更精确或更不精确。

编译器提供 -fp-model (Linux*) 或 /fp (Windows*) 选项，允许您控制构建应用程序时执行的优化。该选项允许您指定编译器的以下规则：

- 值安全性（Value safety）：决定编译器是否可执行可能影响结果的转换。例如，在 SAFE 模式下，编译器不会将 x/x 转换为 1.0，因为 x 在运行时的值可能是零或 NaN。UNSAFE 模式是默认模式。
- 浮点收缩（Floating-point contractions）：决定编译器是否应在支持融合乘加（FMA）指令的处理器上生成该指令。启用时，编译器可为组合的乘法和加法运算生成 FMA 指令；禁用时，编译器必须生成带中间舍入的独立乘法和加法指令。
- 浮点环境访问（Floating-point environment access）：决定编译器是否必须考虑程序访问浮点环境的可能性，无论是通过更改默认浮点控制设置，还是通过读取浮点状态标志。默认情况下禁用。您可以使用 -fp-model:strict (Linux) /fp:strict (Windows) 选项启用它。
- 精确浮点异常（Precise floating-point exceptions）：决定编译器是否应考虑浮点运算可能产生异常的可能性。默认情况下禁用。您可以使用 -fp-model:strict (Linux*) 或 /fp:strict (Windows)。

下表列出了 -fp-model 选项可能的关键字值：

| 关键字 | 说明 |
| ------ | ---- |
| precise | 在浮点数据上启用值安全优化。 |
| strict | 启用 precise，禁用收缩，并启用 pragma stdc fenv_access。 |
| fast | 在浮点数据上启用更激进的优化。 |

为 -fp-model 选项指定的关键字可能会影响所调用的数学例程的选择。libirc、libm 和 libsvml 库中的许多例程针对 Intel 微处理器的优化程度高于针对非 Intel 微处理器的优化程度。

下表描述了不同的 -fp-model 关键字对编译器规则和优化的影响：

| 关键字 | 值安全性 | 数学 errno 支持 | 浮点收缩 | 浮点环境访问 | 精确浮点异常 |
| ------ | -------- | --------------- | -------- | ------------ | ------------ |
| precise | 安全 | 启用 | 设置 fp-contract=on | 否 | 否 |
| strict | 安全 | 启用 | 否 | 是 | 是 |
| fast=1（默认） | 不安全 | 禁用 | 设置 fp-contract=fast | 否 | 否 |
| fast=2 | 非常不安全 | 禁用 | 设置 fp-contract=fast | 否 | 否 |

根据应用程序的目标，您可以选择使用不同的编译器选项和关键字组合来启用或禁用某些优化，以便获得所需的结果。

完整的 errno 支持需要 -fmath-errno 选项（默认禁用）。没有它，编译器可能会通过避免 errno 写入来优化代码。出于性能原因，除非应用程序特别需要，否则不建议使用此选项。-ffast-math 选项（默认禁用）会覆盖 -fmath-errno。

另请参阅

- fmath-errno 编译器选项
- fp-model、fp 编译器选项

<!-- ==== PAGE 394 ==== -->

## Denormal Numbers（非规格化数）

规格化数是指指数（包括偏置）和尾数的最高有效位都非零的数。对于此类数字，尾数的所有位都有助于表示的精度。

大于零的最小规格化单精度浮点数约为 1.1754943-38。更小的数字是可能的，但这些数字必须用零指数和前导位为零的尾数来表示，这会导致精度损失。这些数字称为非规格化数（denormals）（较新的规范将这些数字称为次正规数（subnormal numbers））。

非规格化计算使用硬件和/或操作系统资源来处理非规格化数；这可能耗费数百个时钟周期。非规格化计算所需的时间比普通计算长得多。

通常，通过以下方式避免非规格化数并提高应用程序的性能：

- 将值缩放到规格化范围内。
- 使用范围更大的更高精度数据类型。
- 将非规格化数刷新为零。

在大多数情况下，您可以预期硬件会将非规格化数刷新为零。

另请参阅

- 减少非规格化异常的影响（Reducing Impact of Denormal Exceptions）
- Intel® 64 架构软件开发人员手册，第 1 卷：基本架构

## Floating-Point Environment（浮点环境）

浮点环境是控制浮点机器指令行为并指示当前浮点状态的寄存器集合。浮点环境可以包括舍入模式控制、异常掩码、刷新为零（FTZ）控制、异常状态标志以及其他浮点相关功能。

<!-- ==== PAGE 395 ==== -->

浮点环境影响大多数浮点运算；因此，正确配置以满足您的特定需求非常重要。例如，异常掩码位定义了处理器将哪些异常情况作为异常引发。通常，默认浮点环境由操作系统设置。除非默认浮点环境不适合您的需求，否则您无需配置浮点环境。

有几种方法可以修改默认浮点环境：

- 内联汇编（inline assembly）
- 编译器内建函数（compiler built-in functions）
- 库函数
- 命令行选项

默认情况下，浮点环境访问设置为关闭。要启用浮点环境访问，请将 STDC_FENV_ACCESS 编译指令设置为 ON，或设置 -fp-model=strict。

更改默认浮点环境仅影响运行时结果。这不影响在编译时预先计算的任何计算。

如果严格的可重现性和一致性很重要，请勿在不使用 -fp-model strict (Linux*) 或 /fp:strict (Windows*) 选项或 pragma fenv_access 的情况下更改浮点环境。

## Set the FTZ and DAZ Flags（设置 FTZ 和 DAZ 标志）

对于基于 Intel® x86 的处理器，MXCSR 寄存器中的刷新为零（flush-to-zero，FTZ）和非规格化数视为零（denormals-are-zero，DAZ）标志用于控制浮点计算。Intel® 流式 SIMD 扩展（Intel® SSE）和 Intel® 高级矢量扩展（Intel® AVX）指令（包括标量和矢量指令）都受益于启用 FTZ 和 DAZ 标志。启用 FTZ 和 DAZ 标志后，使用 Intel® SSE 和 Intel® AVX 指令的浮点计算会加速。这提高了应用程序的性能。

当应用程序处于渐进下溢（gradual underflow）模式时，使用 [Q]ftz 选项将非规格化结果刷新为零。如果非规格化值对应用程序的行为不关键，此选项可能会提高性能。应用于主程序时，[Q]ftz 选项会设置 FTZ 和 DAZ 硬件标志。[Q]ftz 选项的否定形式（Linux* 为 -no-ftz，Windows* 为 /Qftz-）保持标志不变。

下表描述了编译器如何根据 FTZ 和 DAZ 标志的状态处理非规格化值：

| 标志 | 设为 ON 时，编译器…… | 设为 OFF 时，编译器…… |
| ---- | --------------------- | --------------------- |
| FTZ | ……将浮点计算产生的非规格化结果设置为零。 | ……不更改非规格化结果。 |
| DAZ | ……将用作浮点指令输入的非规格化值视为零。 | ……不更改非规格化指令输入。 |

- FTZ 仅适用于 Intel® SSE 和 Intel® AVX 指令。如果应用程序使用 x86 指令生成非规格化数，则 FTZ 不适用。
- DAZ 和 FTZ 标志与 ISO/IEC/IEEE 60559 标准不兼容，只有在不需要符合 IEEE 标准时才应启用。

[Q]ftz 的选项是性能选项。设置这些选项并不保证程序中的所有非规格化数都被刷新为零。它们只会导致运行时生成的非规格化数被刷新为零。

默认情况下，编译器会在主例程中插入代码以设置 FTZ 和 DAZ 标志。使用 [Q]ftz 的否定形式可防止编译器插入任何设置 FTZ 或 DAZ 标志的代码。

[Q]ftz 选项仅在编译主程序时有效。它为进程设置 FTZ/DAZ 模式。初始线程以及随后创建的任何线程都在 FTZ/DAZ 模式下运行。

使用默认浮点模型（fast）时，除 O0 外，每个优化选项 O 级别都会设置 [Q]ftz。

<!-- ==== PAGE 396 ==== -->

如果此选项导致程序的数值行为产生不理想的结果，请在命令行中使用 [Q]ftz 的否定形式关闭 FTZ/DAZ 模式。

使用以下宏手动设置 FTZ 标志：

```c
_MM_SET_FLUSH_ZERO_MODE(_MM_FLUSH_ZERO_ON)
```

使用以下宏手动设置 DAZ 标志：

```c
_MM_SET_DENORMALS_ZERO_MODE(_MM_DENORMALS_ZERO_ON)
```

这些宏的原型位于 xmmintrin.h（FTZ）和 pmmintrin.h（DAZ）中。

另请参阅

- ftz、Qftz 编译器选项

## Tuning Performance（性能调优）

本节介绍了几条可帮助您提高浮点应用程序性能的编程指南，包括：

- 在循环体中处理浮点数组运算（Handling Floating-point Array Operations in a Loop Body）
- 减少非规格化异常的影响（Reducing the Impact of Denormal Exceptions）
- 避免混合数据类型算术表达式（Avoiding Mixed Data Type Arithmetic Expressions）
- 使用高效的数据类型（Using Efficient Data Types）

## Floating-Point Array Operations in a Loop Body（循环体中的浮点数组运算）

遵循以下指南将有助于循环的自动向量化（auto-vectorization）。

- 循环体内的语句可以包含 float 或 double 运算（通常针对数组）。支持以下算术运算：加法、减法、乘法、除法、取反、平方根、MAX、MIN 以及 SIN 和 COS 等数学函数。请注意，如果 fp-model 设置为 precise 或 strict，则保持 math -errno 启用会降低循环被向量化的可能性。
- 在同一循环中写入单精度标量/数组和双精度标量/数组会降低自动向量化的可能性，因为 float 和 double 类型之间的向量长度（即向量寄存器中的元素数）不同。如果自动向量化失败，请尽量避免使用混合数据类型。

注意：特殊的 __m64、__m128 和 __m256 数据类型不可向量化。循环体不能包含任何函数调用。不允许使用 Intel® 流式 SIMD 扩展（Intel® SSE）和 Intel® 高级矢量扩展（Intel® AVX）内建函数（例如 mm_add_ps）。

## Reduce the Impact of Denormal Exceptions（减少非规格化异常的影响）

非规格化浮点值是指太小而无法以正常方式表示的值；也就是说，尾数无法左对齐。非规格化值需要硬件或操作系统干预来处理计算，因此产生非规格化值的浮点计算可能对性能产生不利影响。

有几种处理非规格化数以增加应用程序性能的方法：

- 将值缩放到规格化范围内
- 使用范围更大的更高精度数据类型
- 将非规格化数刷新为零

<!-- ==== PAGE 397 ==== -->

例如，您可以通过使用较大的标量数乘以它们、在正常空间中执行其余计算、然后再缩回到非规格化范围，将它们转换为规格化数。当小的非规格化值对程序设计有益时，请考虑使用此方法。

考虑使用范围更大的更高精度数据类型；例如，将声明为 float 的变量转换为声明为 double。请理解，进行此更改可能会减慢程序的速度。存储需求会增加，这会增加从内存加载和存储数据的时间。更高精度的数据类型还可能降低 Intel® 流式 SIMD 扩展（Intel® SSE）和 Intel® 高级矢量扩展（Intel® AVX）运算的潜在吞吐量。

如果更改变量的类型声明，您可能还需要更改相关的库调用，除非这些调用是通用的；例如，使用 cos() 而不是 cosf()。您应该验证消除非规格化数所带来的性能提升是否大于使用更高精度和更大动态范围的数据类型的开销。

在许多情况下，可以安全地将非规格化数视为零，而不会对程序结果产生不利影响。根据目标架构，使用刷新为零（FTZ）选项。

## Avoid Mixed Data Type Arithmetic Expressions（避免混合数据类型算术表达式）

避免在同一计算中混合整数和浮点（float、double 或 long double）数据。将浮点算术表达式（赋值语句）中的所有数字表示为浮点值，可消除在定点格式和浮点格式之间转换数据的需要。将整数算术表达式中的所有数字表示为整数值也能实现这一点。这提高了运行时性能。

例如，假设 I 和 J 都是 int 变量，将常量（2.0）表示为整数值（2）可消除转换数据的需要。以下示例演示了低效和高效的代码。

低效代码：

```c
int I, J;
  I = J / 2.0;
```

高效代码：

```c
int I, J;
  I = J / 2;
```

## Use Efficient Data Types（使用高效的数据类型）

在可以为变量使用多种数据类型的情况下，请考虑根据以下层级选择数据类型，按效率从高到低列出：

- char
- short
- int
- long
- long long
- float
- double
- long double

注意：在算术表达式中，应避免混合整数和浮点数据。

您可以在循环中使用整数数据类型（int、int long 等）来提高浮点性能。将数据类型转换为整数数据类型，处理数据，然后将数据转换回原始类型。
