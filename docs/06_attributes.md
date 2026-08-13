<!-- ==== PAGE 398 ==== -->

属性（Attributes）

## 另请参阅

- 向量化编程指南（Programming Guidelines for Vectorization）
- 设置 FTZ 和 DAZ 标志（Setting the FTZ and DAZ Flags）
- Intel® 64 Software Developer's Manual, Volume 1: Basic Architecture
- IEEE 浮点运算（IEEE Floating-Point Operations）

## 理解 IEEE 754-2008 浮点运算标准

除非另有说明，本版本的编译器使用与浮点运算 IEEE 标准（版本 IEEE 754-2008）非常接近的近似实现。由于存在实现了所需特性的高速处理器，该标准在众多基于微计算机的系统中被广泛采用。

本节概述了 IEEE 754-2008 标准的特性及其在编译器中的实现。除特别注明外，以下说明同时适用于 IEEE 754-2008 标准与编译器的实现。

### 特殊值

以下列表简要介绍 Intel® oneAPI DPC++/C++ 编译器支持的特殊值。

- **带符号零（Signed Zero）：** 零的符号与非零数字的符号相同。比较运算认为 +0 等于 -0。带符号零在某些数值分析算法中很有用，但在大多数应用中，零的符号是不可见的。

- **非规格化数（Denormalized Numbers）：** 非规格化数填补了最小正规格化数与最小负规格化数之间的空白，否则该区间内只会出现 (+/-) 0。非规格化数允许渐进下溢，从而扩展了可计算结果的取值范围。

  当一个数丢失精度并变为非规格化数时，下溢状态标志（Underflow status flag）会被置位。

- **带符号无穷（Signed Infinity）：** 无穷是操作数幅值任意大时算术运算在极限情况下的结果。它提供了一种在发生溢出时继续运算的方式。无穷的符号与有限数在相同运算中趋近无穷值时所获得的符号相同。

  通过检索状态标志，可以区分由溢出产生的无穷和由除零产生的无穷。默认情况下，编译器将无穷视为有符号的。无穷的输出值为 +Infinity 或 -Infinity。

- **非数值（Not a Number, NaN）：** 非数值（NaN）可能由无效操作产生。例如，0/0 和 SQRT(-1) 都会产生 NaN。一般来说，涉及 NaN 的运算会产生另一个 NaN。由于 NaN 的分数部分未作规定，因此存在许多种可能的 NaN。

  编译器将所有 NaN 一视同仁，但 NaN 分为两类：

  - **信令 NaN（Signaling NaNs）：** 尾数初始位为 0。在运算中使用时通常会引发无效操作异常。
  - **静默 NaN（Quiet NaNs）：** 尾数初始位为 1。

  浮点硬件通常会在计算过程中将信令 NaN 转换为静默 NaN。此时会引发无效操作异常，产生的浮点值为静默 NaN。

  使用 fp-model fast（默认）时，编译器假定不存在带符号零、无穷值和 NaN，且非规格化值会被置零。

# 属性（Attributes）

属性是为编译器提供附加信息的一种方式。C2x 属性语法与 C++11 标准一致。

<!-- ==== PAGE 399 ==== -->

## 使用属性

编译器支持三种为程序添加属性的方式：

- **GNU 语法：** `__attribute__((attribute_name(arguments)))`
- **Microsoft 语法：** `__declspec(attribute_name(argument))`
- **C++11 标准化属性语法（C++11 语言标准的一部分）：** `[[attribute_name(arguments)]]`、`[[attribute-namespace :: attribute_name(arguments)]]`

部分属性同时适用于 Intel® 微处理器和非 Intel 微处理器，但在 Intel® 微处理器上执行的优化可能多于非 Intel 微处理器。详细说明请参阅各个属性名称。

## align

*指示编译器将变量对齐到指定边界和指定偏移。*

### 语法

Windows

```c
__declspec(align(n))
```

Linux

```c
__attribute__((aligned(n)))
```

为获得 Linux 操作系统上的可移植性，应使用 `__attribute__((aligned(n)))` 语法形式。该形式与 GNU 编译器兼容。

### 参数

**n**

指定对齐方式。编译器将变量对齐到 n 字节边界。

### 说明

该关键字指示编译器将变量对齐到 n 字节边界。

## align_value

*为指针 typedef 声明添加指针对齐值。*

### 语法

Windows:

```c
__declspec(align_value(alignment))
```

Linux:

```c
__attribute__((align_value(alignment)))
```

<!-- ==== PAGE 400 ==== -->

### 参数

**alignment**

为指针所指向的内容指定对齐（8、16、32、64、128、256、...）。

### 说明

可将此关键字添加到指针 typedef 声明中，为该指针类型声明的指针指定对齐值。

它告知编译器：指定指针引用的数据已按指示值对齐，编译器可基于该假设生成代码。如果此属性使用不当，数据未按指定值对齐，则行为未定义。

## allow_cpu_features

*允许函数使用内建函数（intrinsics）和特定于架构的功能。*

### 语法

Windows:

```c
__declspec(allow_cpu_features(featp1[,featp2]))
```

Linux:

```c
__attribute__((allow_cpu_features(featp1[,featp2])))
```

### 参数

**featp1**

指定允许该函数使用的功能。值为整型常量表达式，计算结果为 libirc CPUID 信息中允许功能的第 1 页位掩码。求值类型为无符号 64 位整数，允许使用依赖模板的代码。可能的取值如下：

- _FEATURE_GENERIC_IA32
- _FEATURE_FPU
- _FEATURE_CMOV
- _FEATURE_MMX
- _FEATURE_FXSAVE
- _FEATURE_SSE
- _FEATURE_SSE2
- _FEATURE_SSE3
- _FEATURE_SSSE3
- _FEATURE_SSE4_1
- _FEATURE_SSE4_2
- _FEATURE_MOVBE
- _FEATURE_POPCNT
- _FEATURE_PCLMULQDQ
- _FEATURE_AES
- _FEATURE_F16C
- _FEATURE_AVX
- _FEATURE_RDRND
- _FEATURE_FMA
- _FEATURE_BMI

<!-- ==== PAGE 401 ==== -->

- _FEATURE_LZCNT
- _FEATURE_HLE
- _FEATURE_RTM
- _FEATURE_AVX2
- _FEATURE_AVX512DQ
- _FEATURE_PTWRITE
- _FEATURE_AVX512F
- _FEATURE_ADX
- _FEATURE_RDSEED
- _FEATURE_AVX512IFMA52
- _FEATURE_AVX512ER
- _FEATURE_AVX512PF
- _FEATURE_AVX512CD
- _FEATURE_SHA
- _FEATURE_MPX
- _FEATURE_AVX512BW
- _FEATURE_AVX512VL
- _FEATURE_AVX512VBMI
- _FEATURE_AVX512_4FMAPS
- _FEATURE_AVX512_4VNNIW
- _FEATURE_AVX512_VPOPCNTDQ
- _FEATURE_AVX512_BITALG
- _FEATURE_AVX512_VBMI2
- _FEATURE_GFNI
- _FEATURE_VAES
- _FEATURE_VPCLMULQDQ
- _FEATURE_AVX512_VNNI
- _FEATURE_CLWB
- _FEATURE_RDPID
- _FEATURE_IBT
- _FEATURE_SHSTK
- _FEATURE_SGX
- _FEATURE_WBNOINVD
- _FEATURE_PCONFIG
- _FEATURE_AXV512_VP2INTERSECT

**featp2**

可选。指定允许该函数使用的功能。值为整型常量表达式，计算结果为 libirc CPUID 信息中允许功能的第 2 页位掩码。求值类型为无符号 64 位整数，允许使用依赖模板的代码。如果只需要第 2 页的功能，请将 featp1 指定为 0。可能的取值如下：

- _FEATURE_CLDEMOTE
- _FEATURE_MOVDIRI
- _FEATURE_MOVDIR64B
- _FEATURE_WAITPKG
- _FEATURE_AVX512_Bf16
- _FEATURE_ENQCMD
- _FEATURE_AVX_VNNI
- _FEATURE_AMX_TILE

<!-- ==== PAGE 402 ==== -->

- _FEATURE_AMX_INT8
- _FEATURE_AMX_BF16
- _FEATURE_KL
- _FEATURE_WIDE_KL

### 说明

将此关键字添加到函数声明中时，它允许使用需要所列处理器功能的内建函数和其他特定于架构的功能。该函数将按照所指定功能可用的方式生成。

## code_align

*为循环指定字节对齐。*

### 语法

Windows

```c
[[clang::code_align(n)]]
```

Linux

```c
__attribute__((code_align(n)))
```

或

```c
[[clang::code_align(n)]]
```

### 参数

**n**

可选。正整数常量初始化表达式，指示最小期望对齐边界的字节数。其值必须为 2 的幂，介于 1 到 4096 之间，例如 1、2、4、8 等。

如果为 n 指定 1，则不执行任何对齐。如果未指定 n，则默认对齐为 16 字节。

### 说明

此属性必须位于要对齐的循环之前。

如果过程具有 code_align(k) 属性，且循环之前另有 code_align(n) 属性，则过程和循环均按 max(n,k) 字节边界对齐。

## const

*指示函数除返回一个值外没有任何其他作用，并且仅使用其参数生成返回值。*

### 语法

Windows:

```c
__declspec(const)
```

Linux:

```c
__attribute__((const))
```

<!-- ==== PAGE 403 ==== -->

### 参数

无

### 说明

此关键字等同于 gcc* 的 const 属性，适用于函数声明。

## cpu_dispatch, cpu_specific

*允许编写一个或多个仅在目标处理器列表上执行的函数版本（cpu_dispatch）。允许声明函数的某个版本面向特定类型的处理器（cpu_specific）。*

### 语法

Windows:

```c
__declspec(cpu_dispatch(cpuid, cpuid, ...))
__declspec(cpu_specific(cpuid))
```

Linux:

```c
__attribute__((cpu_dispatch(cpuid, cpuid, ...)))
__attribute__((cpu_specific(cpuid)))
```

### 参数

**cpuid**

可能的取值如下：

- `arrowlake_s`：Intel® Core™ Ultra 处理器（原名为 Arrow Lake）
- `atom`：支持 Intel® Supplemental Streaming SIMD Extensions 3（Intel® SSSE3）的 Intel® Atom™ 处理器
- `atom_sse4_2`：支持 Intel® Streaming SIMD Extensions 4.2（Intel® SSE4.2）的 Intel® Atom™ 处理器
- `atom_sse4_2_movbe`：支持 Intel® Streaming SIMD Extensions 4.2（Intel® SSE4.2）并启用 MOVBE 指令的 Intel® Atom™ 处理器
- `broadwell`：core_5th_gen_avx 的同义词
- `common_avx512`：支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）的 Intel® 处理器
- `core_2_duo_sse3`：支持 Intel® Streaming SIMD Extensions 3（Intel® SSE3）指令的 Intel® Core™ 2 Duo 处理器
- `core_2_duo_sse4_1`：支持 Intel® Streaming SIMD Extensions 4.1（Intel® SSE4.1）指令的 Intel® Core™ 2 Duo 处理器
- `core_2nd_gen_avx`：支持 Intel® Advanced Vector Extensions（Intel® AVX）的第 2 代 Intel® Core™ 处理器家族
- `core_3rd_gen_avx`：支持 Intel® Advanced Vector Extensions（Intel® AVX）（包括 RDRND 指令）的第 3 代 Intel® Core™ 处理器家族
<!-- ==== PAGE 404 ==== -->

- `core_4th_gen_avx`：支持 Intel® Advanced Vector Extensions 2（Intel® AVX2）（包括 RDRND 指令）的第 4 代 Intel® Core™ 处理器家族
- `core_4th_gen_avx_tsx`：支持 Intel® Advanced Vector Extensions 2（Intel® AVX2）（包括 RDRND 指令）并支持 Intel® Transactional Synchronization Extensions（Intel® TSX）的第 4 代 Intel® Core™ 处理器家族
- `core_5th_gen_avx`：支持 Intel® Advanced Vector Extensions 2（Intel® AVX2）（包括 RDSEED 和多精度加进位指令扩展（ADX）指令）的第 5 代 Intel® Core™ 处理器家族
- `core_5th_gen_avx_tsx`：支持 Intel® Advanced Vector Extensions 2（Intel® AVX2）（包括 RDSEED 和多精度加进位指令扩展（ADX）指令）并支持 Intel® Transactional Synchronization Extensions（Intel® TSX）的第 5 代 Intel® Core™ 处理器家族
- `core_aes_pclmulqdq`：支持高级加密标准（AES）指令和无进位乘法指令的 Intel® Core™ 处理器
- `core_i7_sse4_2`：支持 Intel® Streaming SIMD Extensions 4.2（Intel® SSE4.2）指令的 Intel® Core™ i7 处理器
- `generic`：Intel® 64 架构的其他 Intel 处理器，或非 Intel Corporation 提供的兼容处理器
- `goldmont_plus`：采用 Goldmont Plus 架构的 Intel® Atom™ 处理器
- `graniterapids_d`：Intel® Xeon® 6 处理器（原名为 Granite Rapids）
- `haswell`：core_4th_gen_avx 的同义词
- `icelake_client`：第 10 代 Intel® 处理器（原名为 Ice Lake）
- `icelake_server`：第 3 代 Intel® Xeon® 可扩展服务器处理器（原名为 Ice Lake）
- `knl`：Intel® Xeon Phi™ x200 处理器（原名为 Knights Landing）
- `knm`：Intel® Xeon Phi™ 72x5 处理器（原名为 Knights Mill）
- `mic_avx512`：knl 的同义词
- `pentium`：Intel® Pentium® 处理器
- `pentium_4`：Intel® Pentium® 4 处理器
- `pentium_4_sse3`：支持 Intel® Streaming SIMD Extensions 3（Intel® SSE3）指令的 Intel® Pentium® 4 处理器、Intel® Core™ Duo 处理器、Intel® Core™ Solo 处理器
- `pentium_ii`：Intel® Pentium® II 处理器
- `pentium_iii`：Intel® Pentium® III 处理器
<!-- ==== PAGE 405 ==== -->

- `pentium_iii_no_xmm_regs`：无 XMM 寄存器的 Intel® Pentium® III 处理器
- `pentium_m`：Intel® Pentium® M 处理器
- `pentium_mmx`：采用 MMX™ 技术的 Intel® Pentium® 处理器
- `pentium_pro`：Intel® Pentium® Pro 处理器
- `skylake_avx512`：支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）的 Intel® Xeon® E3 v5 家族（原名为 Skylake）处理器

### 说明

使用 cpu_dispatch 关键字提供目标处理器列表以及空的函数体/函数存根。

使用 cpu_specific 关键字声明面向特定类型处理器的各个函数版本。

这些功能适用于基于 Intel® 64 架构的 Intel 处理器，可能不适用于非 Intel 处理器。如果您的非 Intel 处理器不受支持，编译时会收到 "invalid option" 错误。

使用手动处理器分派功能构建的应用程序在 Intel 处理器上的优化程度可能高于非 Intel 处理器。

## target

*为被调用的函数或变量指定目标。*

### 语法

Windows:

```c
__attribute__((target(target-name)))
```

Linux:

```c
__attribute__((target(target-name)))
```

### 参数

**target-name**

指定目标名称。可能的取值如下：

- arch=skylake-avx512
- arch=corei7
- arch=core2
- arch=atom
- mmx
- sse
- sse2
- sse3
- ssse3
- sse4.1
- sse4.2
- popcnt
- aes
- pclmul
- avx
