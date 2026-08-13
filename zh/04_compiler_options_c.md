<!-- ==== PAGE 140 ==== -->

**IDE 等效项：**
- Linux：Eclipse: Optimization > Omit frame pointer for leaf routines

**替代选项：** 无

**另请参阅：**
- fomit-frame-pointer compiler option
- mtune, tune

---

### mtune, tune

为特定处理器执行优化，但不会启用扩展指令集的使用（与 -march 不同）。

**语法：**

```text
Linux OS:
-mtune=processor

Windows OS:
/tune:processor
```

**参数：** `processor` 是编译器为其执行优化的处理器。可能的值有：

- `generic` — 为编译器的默认行为优化代码。
- `alderlake`、`broadwell`、`cannonlake`、`cascadelake`、`cooperlake`、`goldmont`、`goldmont-plus`、`haswell`、`icelake-server`、`ivybridge`、`rocketlake`、`sandybridge`、`sapphirerapids`、`silvermont`、`skylake`、`skylake-avx512`、`tigerlake`、`tremont` — 为支持指定 Intel® 处理器或微架构代码名的处理器优化代码。
- `core-avx2` — 为支持 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令的处理器优化代码。
<!-- ==== PAGE 141 ==== -->

- `core-avx-i` — 为支持半精度浮点（Float-16）转换指令和 RDRND 指令、Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令的处理器优化代码。
- `corei7-avx` — 为支持 Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令的处理器优化代码。
- `corei7` — 为支持 Intel® SSE4 高效加速字符串与文本处理指令的处理器优化代码。也可能为 Intel® SSE4 向量化编译器与媒体加速器、Intel® SSE3、SSE2、SSE 和 SSSE3 指令生成代码。
- `atom` — 为支持 MOVBE 指令的处理器优化代码。也可能为 SSSE3 指令及 Intel® SSE3、SSE2 和 SSE 指令生成代码。
- `core2` — 针对 Intel® Core™2 处理器家族进行优化，包括对 MMX™、Intel® SSE、SSE2、SSE3 和 SSSE3 指令集的支持。

**默认值：** `generic` — 为编译器的默认行为生成代码。

**说明：**

此选项为特定处理器执行优化，但不会启用扩展指令集的使用（与 -march 不同）。

生成的可执行文件（executable）向后兼容（backwards compatible），且生成的代码针对特定处理器进行了优化。

例如，使用 -mtune=core2 或 /tune:core2 生成的代码可在第四代 Intel® Core™ 处理器上正常运行，但其运行速度可能不如使用 -mtune=haswell 或 /tune:haswell 生成的代码。

使用 -mtune=haswell（/tune:haswell）或 -mtune=core-avx2（/tune:core-avx2）生成的代码也可在 Intel® Core™2 处理器上正常运行，但其运行速度可能不如使用 -mtune=core2 或 /tune:core2 生成的代码。

这与使用 -march=core-avx2 生成的代码形成对比：后者无法在较旧的处理器（如 Intel® Core™2 处理器）上正常运行。

> 注意：此选项仅适用于主机（host）编译。启用设备卸载（offload）时，它不会影响设备特定编译。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

<!-- ==== PAGE 142 ==== -->

**产品与性能信息：** 通告修订版 #20201201

**IDE 等效项：**
- Windows：Visual Studio: Code Generation [Intel C++] > Intel Processor Microarchitecture-Specific Optimization
- Linux：Eclipse: Code Generation > Intel Processor Microarchitecture-Specific Optimization

**替代选项：** 无

**另请参阅：**
- march compiler option
- regcall, Qregcall

---

### regcall, Qregcall

告知编译器：对于未直接指定调用约定（calling convention）的函数，应使用 __regcall 调用约定。

**语法：**

```text
Linux OS:
-regcall

Windows OS:
/Qregcall
```

**参数：** 无

**默认值：** OFF — 仅当函数显式指定 __regcall 调用约定时才使用它。

**说明：**

此选项告知编译器：对于未直接指定调用约定的函数，应使用 __regcall 调用约定。此调用约定确保尽可能多的值通过寄存器（register）传递或返回。

它确保 __regcall 成为编译中函数的默认调用约定，除非在声明中指定了其他调用约定。

如果为具有可变参数（variable arguments）的函数指定此调用约定，则该约定将被忽略。

请注意，所有 __regcall 函数都必须有原型（prototype）。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：** C/C++ Calling Conventions（C/C++ 调用约定）

---

<!-- ==== PAGE 143 ==== -->

### x, Qx

告知编译器可针对哪些处理器特性生成代码，包括可生成哪些指令集（instruction set）和优化（optimization）。

**语法：**

```text
Linux OS:
-xcode

Windows OS:
/Qxcode
```

**参数：** `code` 指定编译器可针对的特性集，包括可生成的指令集和优化。可能的值有：

- `ALDERLAKE`、`AMBERLAKE`、`ARROWLAKE`、`ARROWLAKE-S`、`BROADWELL`、`CANNONLAKE`、`CASCADELAKE`、`CLEARWATERFOREST`、`COFFEELAKE`、`COOPERLAKE`、`DIAMONDRAPIDS`、`EMERALDRAPIDS`、`GOLDMONT`、`GOLDMONT-PLUS`、`GRANDRIDGE`、`GRANITERAPIDS`、`GRANITERAPIDS-D`、`HASWELL`、`ICELAKE-CLIENT`（或 `ICELAKE`）、`ICELAKE-SERVER`、`IVYBRIDGE`、`KABYLAKE`、`LUNARLAKE`、`PANTHERLAKE`、`ROCKETLAKE`、`SANDYBRIDGE`、`SAPPHIRERAPIDS`、`SIERRAFOREST`、`SILVERMONT`、`SKYLAKE`、`SKYLAKE-AVX512`、`TIGERLAKE`、`TREMONT`、`WHISKEYLAKE` — 可能为支持指定 Intel® 处理器或微架构代码名的处理器生成指令；针对指定 Intel® 处理器或微架构代码名进行优化。

> 注意：关键字 ICELAKE 已弃用（deprecated），可能会在未来的版本中移除。

<!-- ==== PAGE 144 ==== -->

- `COMMON-AVX512` — 可能生成 Intel® 高级矢量扩展 512（Intel® AVX-512）基础指令、Intel® AVX-512 冲突检测指令（CDI），以及通过 CORE-AVX2 启用的指令。针对支持 Intel® AVX-512 指令的 Intel® 处理器进行优化。
- `CORE-AVX512` — 可能生成 Intel® 高级矢量扩展 512（Intel® AVX-512）基础指令、Intel® AVX-512 冲突检测指令（CDI）、Intel® AVX-512 双字与四字指令（DQI）、Intel® AVX-512 字节与字指令（BWI）及 Intel® AVX-512 向量长度扩展（VLE），以及通过 CORE-AVX2 启用的指令。针对支持 Intel® AVX-512 指令的 Intel® 处理器进行优化。
- `CORE-AVX2` — 可能为 Intel® 处理器生成 Intel® 高级矢量扩展 2（Intel® AVX2）、Intel® AVX、SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。针对支持 Intel® AVX2 指令的 Intel® 处理器进行优化。
- `CORE-AVX-I` — 可能为 Intel® 处理器生成半精度浮点（Float-16）转换指令和 RDRND 指令、Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。针对支持 Float-16 转换指令和 RDRND 指令的 Intel® 处理器进行优化。
- `AVX` — 可能为 Intel® 处理器生成 Intel® 高级矢量扩展（Intel® AVX）、Intel® SSE4.2、SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。针对支持 Intel® AVX 指令的 Intel 处理器进行优化。
- `SSE4.2` — 可能为 Intel® 处理器生成 Intel® SSE4 高效加速字符串与文本处理指令、Intel® SSE4 向量化编译器与媒体加速器，以及 Intel® SSE3、SSE2、SSE 和 SSSE3 指令。针对支持 Intel® SSE4.2 指令的 Intel 处理器进行优化。
- `SSE4.1` — 可能为 Intel® 处理器生成 Intel® SSE4 向量化编译器与媒体加速器指令。也可能为支持 Intel® SSE4.1 指令的 Intel 处理器生成 Intel® SSE4.1、SSE3、SSE2、SSE 和 SSSE3 指令。
<!-- ==== PAGE 145 ==== -->

- `ATOM_SSE4.2` — 视选项 -minstruction（Linux）或 /Qinstruction（Windows）的设置而定，可能为 Intel® 处理器生成 MOVBE 指令。也可能为 Intel 处理器生成 Intel® SSE4.2、SSE3、SSE2 和 SSE 指令。针对支持 Intel® SSE4.2 和 MOVBE 指令的 Intel Atom® 处理器进行优化。
- `ATOM_SSSE3` — 视选项 -minstruction（Linux）或 /Qinstruction（Windows）的设置而定，可能为 Intel® 处理器生成 MOVBE 指令。也可能为 Intel 处理器生成 SSSE3、Intel® SSE3、SSE2 和 SSE 指令。针对支持 Intel® SSE3 和 MOVBE 指令的 Intel Atom® 处理器进行优化。
- `SSSE3` — 可能为 Intel® 处理器生成 SSSE3 及 Intel® SSE3、SSE2 和 SSE 指令。针对支持 SSSE3 指令的 Intel 处理器进行优化。
- `SSE3` — 可能为 Intel® 处理器生成 Intel® SSE3、SSE2 和 SSE 指令。针对支持 Intel® SSE3 指令的 Intel 处理器进行优化。

**默认值：** OFF — 如果未指定选项 -x 或 -march（Linux），或未指定选项 /Qx 或 /arch（Windows），则默认目标架构支持 Intel® SSE2 指令。

**说明：**

此选项告知编译器可针对哪些处理器特性生成代码，包括可生成哪些指令集和优化。

使用这些选项代码值创建的可执行文件只能在支持相应指令集的 Intel® 处理器上运行。

不要使用代码值创建将在与目标处理器不兼容的处理器上执行的二进制文件。生成的程序可能因非法指令异常而失败，或表现出其他意外行为。

使用任何代码值编译函数 main() 都会生成这样的二进制文件：如果它们在不受支持的处理器（包括所有非 Intel 处理器）上执行，将显示致命的运行时错误。

编译器选项 -march（Linux）和 /arch（Windows）生成的二进制文件可在非 Intel 制造的、实现与相应 Intel® 处理器相同能力的处理器上运行。

-x 和 /Qx 选项启用了一些 -march 或 /arch 选项未启用的额外优化。

- **Linux：** 选项 -x 和 -march 互斥。如果同时指定两者，编译器使用最后指定的一个并生成警告。
- **Windows：** 选项 /Qx 和 /arch 互斥。如果同时指定两者，编译器使用最后指定的一个并生成警告。

> 注意：所有设置都会执行 CPU 检查。但是，如果指定选项 -O0（Linux）或选项 /Od（Windows），则不执行 CPU 检查。

<!-- ==== PAGE 146 ==== -->

> 注意：此选项仅适用于主机编译。启用设备卸载时，它不会影响设备特定编译。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：**
- Visual Studio：Visual Studio: Code Generation > Intel Processor-Specific Optimization
- Eclipse：Eclipse: Code Generation > Intel Processor-Specific Optimization

**替代选项：** 无

**另请参阅：**
- xHost, QxHost compiler option
- ax, Qax compiler option
- arch compiler option
- march compiler option
- m compiler option

---

### xHost, QxHost

告知编译器为编译主机（host）处理器上可用的最高指令集生成指令。

**语法：**

```text
Linux OS:
-xHost

Windows OS:
/QxHost
```

**参数：** 无

**默认值：** OFF — 如果未指定选项 -x 或 -march（Linux），或未指定选项 /Qx 或 /arch（Windows），则默认目标架构支持 Intel® SSE2 指令。

<!-- ==== PAGE 147 ==== -->

**说明：**

此选项告知编译器为编译主机处理器上可用的最高指令集生成指令。

此编译器选项生成的指令因编译主机处理器而异。

有关选项 [Q]x 其他设置的更多信息，请参阅该选项的说明。

> 注意：此选项仅适用于主机编译。启用设备卸载时，它不会影响设备特定编译。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：**
- Visual Studio：Visual Studio: Code Generation > Intel Processor-Specific Optimization
- Eclipse：Eclipse: Code Generation > Intel Processor-Specific Optimization

**替代选项：** 无

**另请参阅：**
- x, Qx compiler option
- ax, Qax compiler option
- m compiler option
- arch compiler option

---

## Offload Compilation, OpenMP*, and Parallel Processing Options（卸载编译、OpenMP* 与并行处理选项）

本节包含与卸载（offload）编译、OpenMP* 或并行处理相关的编译器选项说明。这些选项按字母顺序排列。

### device-math-lib

启用或禁用某些设备库（device library）。

**语法：**

```text
Linux OS:
-device-math-lib=library
-no-device-math-lib=library

Windows OS:
/device-math-lib:library
/no-device-math-lib:library
```

<!-- ==== PAGE 148 ==== -->

**参数：** `library` 可能的值有：

| 值 | 说明 |
| --- | --- |
| `fp32` | 链接 fp32 设备数学库。 |
| `fp64` | 链接 fp64 设备数学库。 |

要链接多个库，请在库名之间加上逗号。例如，如果要同时链接 fp32 和 fp64 设备库，请指定：fp32, fp64

**默认值：** fp32, fp64 — 同时链接 fp32 和 fp64 设备库。

**说明：**

此选项启用或禁用某些设备库。

这是一个已弃用（deprecated）的选项，可能会在未来的版本中移除。没有替代选项。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fopenmp-device-lib compiler option
- fsycl-device-lib compiler option

---

### fiopenmp, Qiopenmp

启用对 OpenMP* 特性的识别（如 parallel、simd 和 offloading 指令），并告知并行化器（parallelizer）根据 OpenMP* 指令生成多线程（multi-threaded）代码。这是编译器选项 -qopenmp（及 /Qopenmp）的替代名称。

**语法：**

```text
Linux OS:
-fiopenmp

Windows OS:
/Qiopenmp
```

**参数：** 无

**默认值：** OFF — 编译器不生成任何 OpenMP* 多线程代码。

<!-- ==== PAGE 149 ==== -->

**说明：**

此选项启用对 OpenMP* 特性的识别，如 parallel、simd 和 offloading 指令。它是编译器选项 [Q 或 q]openmp 的替代选项。

-fiopenmp 和 /Qiopenmp 选项可在编译器后端启用 Intel 对 OpenMP* 的实现。

编译器前端生成一种中间表示（intermediate representation），保留 OpenMP* 指令所暴露的并行性。后端利用这些暴露的并行性执行更高级的优化，例如 SIMD 向量化（vectorization）。

> 注意：选项 -fiopenmp 与选项 -fopenmp 不同。

> 注意：要启用向指定 GPU 目标的卸载，还必须指定选项 -fopenmp-targets（Linux*）或 /Qopenmp-targets（Windows）。

**产品与性能信息：**

性能因使用情况、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

**IDE 等效项：**
- Windows：Visual Studio: DPC++ > Language > OpenMP Support；C/C++ > Language [Intel C++] > OpenMP Support；Intel(R) oneAPI DPC++ Compiler > Language > OpenMP Support；Intel C++ Compiler > Language > OpenMP Support
- Linux：Eclipse: Intel(R) oneAPI DPC++ Compiler > Language > OpenMP Support；Intel C++ Compiler > Language > OpenMP Support

**替代选项：**
- Linux：-qopenmp
- Windows：/Qopenmp

**示例：**

以下命令启用 OpenMP 结构（如 "parallel"、"loop" 和 "simd"）的 OpenMP 并行化（但不启用卸载）：

```text
icx -fiopenmp foo.c
```

由于未指定选项 -fiopenmp，以下命令启用 SIMD 向量化，但不启用 OpenMP 并行化或卸载：

```text
icpx -qopenmp-simd foo.c
```

<!-- ==== PAGE 150 ==== -->

以下命令启用 OpenMP 并行化和 SIMD 向量化，并向 spir64 目标卸载：

```text
icpx -fiopenmp -fopenmp-targets=spir64 bar1.cpp
```

**另请参阅：**
- qopenmp, Qopenmp compiler option
- fopenmp compiler option
- fopenmp-targets, Qopenmp-targets compiler option

---

### flink-huge-device-code

告知编译器将设备代码放在链接后二进制文件的较后位置。这是为了防止当设备代码大于 2GB 时，周围的可执行与可链接格式（Executable and Linkable Format，ELF）段之间出现 32 位 PC 相对重定位（PC-relative relocation）。

**语法：**

```text
Linux OS:
-flink-huge-device-code
-fno-link-huge-device-code

Windows OS:
None
```

**参数：** 无

**默认值：** fno-link-huge-device-code — 对链接后的二进制文件不做任何更改。

**说明：**

此选项告知编译器将设备代码放在链接后二进制文件的较后位置。这是为了防止当设备代码大于 2GB 时，周围的可执行与可链接格式（ELF）段之间出现 32 位 PC 相对重定位。

此选项影响完整卸载编译的主机链接。它不会直接影响设备编译，但仅在执行卸载时才有用。

> 注意：使用此选项时，还必须指定选项 -fsycl 或选项 -fopenmp-targets。

> 注意：此选项仅在需要执行链接操作时才会生效。例如，如果指定了某些其他选项（如 -c 或 -E），它将不会产生任何效果。

**IDE 等效项：** 无

<!-- ==== PAGE 151 ==== -->

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例：

```text
icx -fsycl -flink-huge-device-code a.cpp b.cpp -o a.out
icpx -fiopenmp -fopenmp-targets=spir64 -flink-huge-device-code c.o b.o -o b.out
```

---

### fno-sycl-libspirv

禁用对 libspirv（SPIR-V* 工具库）的检查。

**语法：**

```text
Linux OS:
-fno-sycl-libspirv

Windows OS:
-fno-sycl-libspirv
```

**参数：** 无

**默认值：** OFF — 启用对 libspirv 的检查。

**说明：**

此选项禁用对 libspirv（SPIR-V* 工具库）的检查。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### foffload-fp32-prec-div

告知编译器强制执行正确的舍入（rounding）。SYCL* 和其他卸载语言不遵循各种应用（例如 PyTorch*）的 IEEE 754 精度要求。

**语法：**

```text
Linux OS:
-foffload-fp32-prec-div
-fno-offload-fp32-prec-div

Windows OS:
-foffload-fp32-prec-div
-fno-offload-fp32-prec-div
```

<!-- ==== PAGE 152 ==== -->

**参数：** 无

**默认值：** -foffload-fp32-prec-div — 强制执行正确的舍入。

**说明：**

启用使用 IEEE 754 定义的正确舍入除法运算。不指定此标志时，SYCL 中除法运算的默认精度要求为 2.5 个末位单位（units-in-the-last-place，ULP）。

如果指定 -fno-offload-fp32-prec-div，则不要求结果正确舍入。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了在 Linux 上使用此选项的示例：

```text
icpx -fsycl -foffload-fp32-prec-div test.cpp
```

**另请参阅：**
- IEEE 754-2008 Binary Floating-Point Conformance Library
- Intel® IEEE 754-2008 Binary Floating-Point Conformance Library and Usage

---

### foffload-fp32-prec-sqrt

告知编译器强制执行正确的舍入。SYCL* 和其他卸载语言不遵循各种应用（例如 PyTorch*）的 IEEE 754 精度要求。

**语法：**

```text
Linux OS:
-foffload-fp32-prec-sqrt
-fno-offload-fp32-prec-sqrt

Windows OS:
-foffload-fp32-prec-sqrt
-fno-offload-fp32-prec-sqrt
```

<!-- ==== PAGE 153 ==== -->

**参数：** 无

**默认值：** foffload-fp32-prec-sqrt — 强制执行正确的舍入。

**说明：**

启用使用 IEEE 754 定义的正确舍入 sycl::sqrt 函数。不指定此标志时，sycl::sqrt 的默认精度要求为 3 个末位单位（ULP）。

如果指定 -fno-offload-fp32-prec-sqrt，则不要求结果正确舍入。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了在 Linux 上使用此选项的示例：

```text
icpx -fsycl -foffload-fp32-prec-sqrt test.cpp
```

**另请参阅：**
- IEEE 754-2008 Binary Floating-Point Conformance Library
- Intel® IEEE 754-2008 Binary Floating-Point Conformance Library and Usage

---

### fopenmp

启用对 OpenMP* 特性的识别，并告知并行化器根据 OpenMP* 指令生成多线程代码。此选项在编译器前端（按 LLVM 社区的实现方式）完成 OpenMP 结构的降级（lowering），预计其性能不如使用选项 -fiopenmp——后者启用 Intel 对 OpenMP 结构的实现，降级在编译器后端完成。此外，此选项不支持向 GPU 卸载。

**语法：**

```text
Linux OS:
-fopenmp

Windows OS:
None
```

**参数：** 无

<!-- ==== PAGE 154 ==== -->

**默认值：** OFF — 编译器不生成任何 OpenMP* 多线程代码。

**说明：**

此选项启用对 OpenMP* 特性的识别，并告知并行化器根据 OpenMP* 指令生成多线程代码。

此选项面向偏好使用 LLVM 社区所实现的 OpenMP* 的高级用户。

> 注意：选项 -fopenmp 与选项 -fiopenmp 不同。如果想充分利用 SIMD 向量化或卸载，必须使用选项 -qopenmp 或 -fiopenmp。

> 注意：此选项仅适用于主机编译。启用设备卸载时，它不会影响设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：** qopenmp, Qopenmp compiler option；fiopenmp, Qiopenmp compiler option

---

### fopenmp-concurrent-host-device-compile, Qopenmp-concurrent-host-device-compile

在执行 OpenMP 卸载编译时，启用主机和目标编译步骤的并行编译。这是一个实验性（experimental）功能。

**语法：**

```text
Linux OS:
-fopenmp-concurrent-host-device-compile

Windows OS:
/Qopenmp-concurrent-host-device-compile
```

**参数：** 无

**默认值：** OFF — 执行 OpenMP 卸载编译时，不并行编译主机和目标编译步骤。

<!-- ==== PAGE 155 ==== -->

**说明：**

此选项在执行 OpenMP 卸载编译时启用主机和目标编译步骤的并行编译。这是一个实验性功能。

它仅并行化创建主机和目标二进制文件的编译步骤，并可能缩短编译时间。

**IDE 等效项：** 无

**替代选项：** 无

---

### fopenmp-declare-target-scalar-defaultmap, Qopenmp-declare-target-scalar-defaultmap

确定在 target pragma 中引用的标量变量应用哪种隐式数据映射/共享（data-mapping/sharing）规则。

**语法：**

```text
Linux OS:
-fopenmp-declare-target-scalar-defaultmap=keyword

Windows OS:
/Qopenmp-declare-target-scalar-defaultmap:keyword
```

**参数：** `keyword` 是应用于 target pragma 中引用的标量变量的规则。可能的值有：

- `default` — 指定编译器应根据 OpenMP* 规范应用隐式数据映射/共享规则。因此，如果 target 构造中引用的标量变量出现在不含 `device_type (nohost)` 子句的 declare target pragma 的 `to` 或 `link` 子句中，且 target 构造的子句未为该变量定义显式数据映射/共享规则，则编译器应将其视为出现在映射类型为 `tofrom` 的 `map` 子句中。
- `firstprivate` — 指定当 target 构造中引用的标量变量出现在不含 `device_type (nohost)` 子句的 declare target pragma 的 `to` 或 `link` 子句中，且 target 构造的子句未为该变量定义显式数据映射/共享规则时，该标量变量不应被映射，而是具有 `firstprivate` 的隐式数据共享属性。

**默认值：** -fopenmp-declare-target-scalar-defaultmap=default 或 /Qopenmp-declare-target-scalar-defaultmap:default — 编译器根据 OpenMP 规范应用隐式数据映射/共享规则。

<!-- ==== PAGE 156 ==== -->

**说明：**

此选项确定当标量变量出现在具有 `to` 或 `link` 子句、但不含 `device_type (nohost)` 子句的 declare target pragma 中时，对 target pragma 中引用的该标量变量应用哪种隐式数据映射/共享规则。

它告知编译器：在 target 构造中引用的、具有隐式数据映射/共享的标量 declare target 变量，其在 target 构造之前（主机环境中）的值与在 target 区域开始处（设备环境中）的值相同。这可能在调用 target 区域执行的主机代码中启用某些优化。

此选项仅影响 target 构造中引用的、且未出现在 `map`、`is_device_ptr` 或 `has_device_addr` 这些 target 子句中的标量变量的数据映射/共享规则。

有关隐式数据映射/共享规则的更多信息，请参阅 OpenMP 5.2 规范。例如，请参阅该规范的 5.8.1 节。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

请考虑以下代码：

```c
#pragma omp declare target
int N;
#pragma omp end declare target
...
void program() {
#pragma omp target teams distribute parallel for
  for (int i = 0; i < N; ++i) ...
}
```

指定 -fopenmp-declare-target-scalar-defaultmap=firstprivate（或 /Qopenmp-declare-target-scalar-defaultmap:firstprivate）或显式的 'firstprivate(N)'，可让编译器生成高效的主机代码，发出最合适的 teams 和 threads 数量来执行 distribute parallel for 循环的迭代，前提是 N 的值在 target 区域开始与 distribute parallel for 区域开始之间保持不变。

如果不使用该编译器选项（或 'firstprivate(N)'），则主机代码中（target 构造之前）N 的值可能与 for 语句中 N 的值不同。要在主机端计算出正确的 teams/threads 数量，必须将 N 的值从设备传输到主机，这可能导致性能损失。

此选项可能并非对所有 OpenMP 程序都表现正确。特别是，对于允许同一 declare target 标量变量在进入 target 区域时具有不同值的程序，它可能表现不正确。例如，请考虑以下代码：

```c
#include <stdio.h>
#pragma omp declare target
int x = 0; /* host 'x' is 0, target 'x' is 0 */
#pragma omp end declare target
int main() {
  x = -1;
```

<!-- ==== PAGE 157 ==== -->

```c
  /* host 'x' is -1, target 'x' is 0 */
#pragma omp target
  x = 1;
  /* host 'x' is -1, target 'x' is 1 */
#pragma omp target
  printf("target: %d == 1\n", x);
#pragma omp target update from(x)
  /* host 'x' is 1, target 'x' is 1 */
  printf("host: %d == 1\n", x);
  return 0;
}
```

上述代码的正确输出如下：

```text
target: 1 == 1
host: 1 == 1
```

但是，当指定选项 -fopenmp-declare-target-scalar-defaultmap=firstprivate（或 /Qopenmp-declare-target-scalar-defaultmap:firstprivate）时，输出如下：

```text
target: -1 == 1
host: 0 == 1
```

---

### fopenmp-device-code-split, Qopenmp-device-code-split

为 OpenMP 卸载提前编译（Ahead-Of-Time，AOT）启用 SPIR-V* 内核（kernel）的并行编译。

**语法：**

```text
Linux OS:
-fopenmp-device-code-split=[triple=]per_kernel

Windows OS:
/Qopenmp-device-code-split:[triple=]per_kernel
```

**参数：**

- `triple` — 目标设备名称，如 spir64、spir64_gen 等。如果指定了 triple，则代码拆分（code splitting）仅应用于该特定目标。
- `per_kernel` — 为每个 SYCL* 内核创建一个独立的设备代码模块。每个设备代码模块将包含一个内核及其所有依赖项，如被调用的函数和使用的变量。

**默认值：** OFF — 为 OpenMP 卸载提前编译进行 SPIR-V* 内核设备代码拆分时，不执行任何拆分。

**说明：**

此选项为 OpenMP 卸载提前编译启用 SPIR-V* 内核的并行编译。

<!-- ==== PAGE 158 ==== -->

要指定要执行的最大并行操作数，请使用选项 -fopenmp-max-parallel-link-jobs（Linux）或 /Qopenmp-max-parallel-link-jobs（Windows）。

> 注意：启用 OpenMP 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例。

- **Linux：**

```text
icpx -fiopenmp -fopenmp-targets=spir64_x86_64 -fopenmp-device-code-split=per_kernel -fopenmp-max-parallel-link-jobs=4 file.cpp
```

- **Windows：**

```text
icx /Qiopenmp /Qopenmp-targets:spir64_x86_64 /Qopenmp-device-code-split:per_kernel /Qopenmp-max-parallel-link-jobs:4 file.cpp
```

**另请参阅：** fopenmp-max-parallel-link-jobs, Qopenmp-max-parallel-link-jobs compiler option

---

### fopenmp-device-lib

为 OpenMP* 目标启用或禁用某些设备库。

**语法：**

```text
Linux OS:
-fopenmp-device-lib=library[,library,...]
-fno-openmp-device-lib=library[,library,...]

Windows OS:
-fopenmp-device-lib=library[,library,...]
-fno-openmp-device-lib=library[,library,...]
```

**参数：** `library` 可能的值有：

| 值 | 说明 |
| --- | --- |
| `libm-fp32` | 启用与 fp32 设备数学库的链接。 |
| `libm-fp64` | 启用与 fp64 设备数学库的链接。 |
| `libc` | 启用与 C 库的链接。 |
| `all` | 启用与 libm-fp32、libm-fp64 和 libc 库的链接。 |

要链接多个库，请在库名之间加上逗号。例如，如果要同时链接 libm-fp32 设备库和 C 库，请指定：libm-fp32,libc。

库名之间不要添加空格。

请注意，如果指定 "all"，它将取代您可能指定的任何其他值。

<!-- ==== PAGE 159 ==== -->

**默认值：** OFF — 禁用与此目标的设备库的链接。

**说明：**

此选项为 OpenMP* 目标启用或禁用某些设备库。

如果指定 fno-openmp-device-lib=library，则禁用与 OpenMP* 目标的指定库的链接。

> 注意：启用 OpenMP* 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：**
- Windows：Visual Studio: Linker > General > Enable linking of the device libraries for OpenMP offload；Linker > General > Disable linking of the device libraries for OpenMP offload
- Linux：Eclipse: Linker > Libraries > Enable linking of the device libraries for OpenMP offload；Linker > Libraries > Disable linking of the device libraries for OpenMP offload

**替代选项：** 无

---

### fopenmp-device-link, Qopenmp-device-link

确定编译器是在编译步骤期间执行设备链接（device link），而不是在链接步骤期间执行。为 OpenMP 卸载编译启用此选项后，它会在生成的胖对象（fat object）内生成设备二进制文件。

**语法：**

```text
Linux OS:
-fopenmp-device-link

Windows OS:
/Qopenmp-device-link
```

<!-- ==== PAGE 160 ==== -->

**参数：** 无

**默认值：** OFF — 编译器在编译期间遵循默认启发式（heuristic）。

**说明：**

此选项确定编译器是在编译步骤期间执行设备链接，而不是在链接步骤期间执行。为 OpenMP 卸载编译配合选项 -c（Linux）或 /c（Windows）启用此选项后，它会在生成的胖对象（fat object）内生成设备二进制文件。

它仅对基于 SPIR64 的设备有效。

此选项对于构建静态库（static library）（如 Intel® oneAPI 数学内核库（oneMKL））很有用，因为它可以减少使用这些库的应用的编译时间。

> 注意：选项 -fopenmp-device-link 和 /Qopenmp-device-link 可能会影响在设备链接阶段启用的选项，因为它会改变某些编译步骤的发生时机。

在生成胖对象时，任何原本在链接阶段影响设备链接的内容（例如选项 -Xopenmp-target-backend）都将在编译阶段生效。

> 注意：启用 OpenMP* 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- c compiler option
- fsycl-rdc compiler option

---

### fopenmp-max-parallel-link-jobs, Qopenmp-max-parallel-link-jobs

确定设备链接步骤期间要执行的最大并行操作数（在适用的情况下）。

**语法：**

```text
Linux OS:
-fopenmp-max-parallel-link-jobs=num

Windows OS:
/Qopenmp-max-parallel-link-jobs:num
```

<!-- ==== PAGE 161 ==== -->

**参数：** `num` 是要执行的最大并行操作数。

**默认值：** OFF — 设备链接步骤的并行化被禁用。

**说明：**

此选项确定设备链接步骤期间要执行的最大并行操作数（在适用的情况下）。

当您指定选项 -fopenmp-device-code-split（Linux）或 /Qopenmp-device-code-split（Windows）并希望控制所执行的并行操作数时，此选项很有用。

> 注意：启用 OpenMP 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：** fopenmp-device-code-split, Qopenmp-device-code-split compiler option

---

### fopenmp-offload-mandatory, Qopenmp-offload-mandatory

指示编译器仅生成 OpenMP* target 区域的设备版本。

**语法：**

```text
Linux OS:
-fopenmp-offload-mandatory (for Clang compatibility)

Windows OS:
/Qopenmp-offload-mandatory
```

**参数：** 无

**默认值：** OFF — 未指定此选项时，编译器同时生成 OpenMP target 区域的主机（CPU）版本和目标设备版本；如果某个 target 区域的卸载失败，则在主机上执行。

**说明：**

此选项告知编译器仅生成 OpenMP target 区域的目标设备（GPU）版本。如果卸载失败，将发出运行时错误。

<!-- ==== PAGE 162 ==== -->

> 注意：要使用此选项，必须通过指定选项 -fopenmp-targets（Linux）或 /Qopenmp-targets（Windows）来启用 OpenMP 设备卸载。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例：

- **Linux：**

```text
icpx -qopenmp -fopenmp-targets=spir64 -fopenmp-offload-mandatory test.cpp
```

- **Windows：**

```text
icx /Qopenmp /Qopenmp-targets:spir64 /Qopenmp-offload-mandatory test.cpp
```

---

### fopenmp-target-buffers, Qopenmp-target-buffers

提供一种克服问题的方法：当目标对象大于 4GB 时，某些 OpenMP* 卸载 SPIR-V* 设备会生成不正确的代码。

**语法：**

```text
Linux OS:
-fopenmp-target-buffers=keyword

Windows OS:
/Qopenmp-target-buffers:keyword
```

**参数：** `keyword` 可能的值有：

- `default` — 告知编译器使用默认启发式。当目标对象大于 4GB 时，某些 OpenMP* 卸载 SPIR-V* 设备上可能会生成不正确的代码。
- `4GB` — 告知编译器生成代码以预防 `default` 所描述的问题。在目标代码中访问大小超过 4GB 的目标对象的 OpenMP* 卸载程序需要此选项。

此设置适用于以下对象：

- 在 OpenMP* target 区域内或 OpenMP* declare target 函数内部声明的目标对象
- 存在于 OpenMP* 设备数据环境中的目标对象
- 通过 OpenMP* API（如 omp_target_alloc）映射和/或分配的对象

<!-- ==== PAGE 163 ==== -->

**默认值：** default — 如果未指定此选项，当目标对象大于 4GB 时，编译器可能会在某些 OpenMP* 卸载 SPIR-V* 设备上生成不正确的代码。

**说明：**

此选项提供一种克服问题的方法：当目标对象大于 4GB（4294959104 字节）时，某些 OpenMP* 卸载 SPIR-V* 设备会生成不正确的代码。

但是请注意，在 Intel® GPU 上指定 -fopenmp-target-buffers=4GB（或 /Qopenmp-target-buffers:4GB）时，性能可能会下降。

要使用此选项，还必须指定选项 -fopenmp-targets（Linux*）或 /Qopenmp-targets（Windows*）。

> 注意：对于某些 OpenMP* 卸载 SPIR-V* 设备，以及对于不同于 SPIR* 的 OpenMP* 卸载目标，此选项可能没有效果。

> 注意：启用 OpenMP* 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：**
- Windows：Visual Studio: DPC++ > Language > Specify buffer size for OpenMP offload kernel access limitations (DPC++)；Visual Studio: C/C++ > Language [Intel C++] > Specify buffer size for OpenMP offload kernel access limitations (C++)
- Linux：Eclipse: Intel(R) oneAPI DPC++ Compiler > Language > Specify buffer size for OpenMP offload kernel access limitations (DPC++)；Eclipse: Intel C++ Compiler > Language > Specify buffer size for OpenMP offload kernel access limitations (C++)

**替代选项：** 无

**另请参阅：** fopenmp-targets, Qopenmp-targets compiler option

<!-- ==== PAGE 164 ==== -->

---

### fopenmp-target-default-sub-group-size, Qopenmp-target-default-sub-group-size

让您为向基于 SPIR64 的设备卸载时为 OpenMP* target 构造生成的单程序多数据（single program multiple data，SPMD）内核全局指定一个默认子组（sub-group）大小。

**语法：**

```text
Linux OS:
-fopenmp-target-default-sub-group-size=val

Windows OS:
/Qopenmp-target-default-sub-group-size:val
```

**参数：** `val` 指定默认回退值。

支持的值取决于程序运行所在硬件支持的子组大小。例如，在 PonteVecchio（PVC）设备上，支持的值为 16 和 32。

**默认值：** OFF — 除非编译器选项另行指定，否则编译器在确定内核的全局 simd 长度时使用默认启发式。

**说明：**

此选项让您为向基于 SPIR64 的设备卸载时为 OpenMP target 构造生成的单程序多数据（SPMD）内核全局指定一个默认子组大小。

对于 SIMD 内核会忽略此选项；即当您同时指定选项 -fopenmp-target-simd（Linux）或 /Qopenmp-target-simd（Windows）时。

要使用选项 -fopenmp-target-default-sub-group-size 或 /Qopenmp-target-default-sub-group-size，还必须指定选项 -fopenmp-targets=spir64（Linux）或选项 /Qopenmp-targets:spir64（Windows）。

> 注意：启用 OpenMP 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fopenmp-targets, Qopenmp-targets compiler option
- fopenmp-target-simd, Qopenmp-target-simd compiler option

<!-- ==== PAGE 165 ==== -->

---

### fopenmp-target-loopopt, Qopenmp-target-loopopt

当设置或指定选项 O2 或更高级别时，为 OpenMP* 卸载设备编译启用循环优化器（loop optimizer）和自动向量化（auto-vectorization）。

**语法：**

```text
Linux OS:
-fopenmp-target-loopopt

Windows OS:
/Qopenmp-target-loopopt
```

**参数：** 无

**默认值：** OFF — 编译器使用默认启发式进行优化。

**说明：**

当设置或指定选项 O2 或更高级别时，此选项为 OpenMP* 卸载设备编译启用循环优化器和自动向量化。

此选项仅对基于 SPIR64 的设备有效。

> 注意：启用 OpenMP 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fopenmp-target-simd, Qopenmp-target-simd

当设置或指定选项级别 O2 或更高级别时，为 OpenMP 卸载设备编译启用 OpenMP* SIMD 循环向量化。

**语法：**

```text
Linux OS:
-fopenmp-target-simd

Windows OS:
/Qopenmp-target-simd
```

**参数：** 无

<!-- ==== PAGE 166 ==== -->

**默认值：** OFF — 编译器对 SIMD 循环向量化使用默认启发式。

**说明：**

当设置或指定选项级别 O2 或更高级别时，此选项为 OpenMP 卸载设备编译启用 OpenMP* SIMD 循环向量化。

除非启用了 OpenMP 设备卸载，否则忽略此选项，且它仅对基于 SPIR64 的设备有效。

> 注意：启用 OpenMP 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fopenmp-target-teams-default-vla-alloc-mode, Qopenmp-target-teams-default-vla-alloc-mode

设置更改 OpenMP* teams 和 distribute 构造上私有化子句（private、firstprivate 等）指定的变长/假定大小数组（variable-length/assumed-sized arrays）本地副本默认分配方式的能力。

**语法：**

```text
Linux OS:
-fopenmp-target-teams-default-vla-alloc-mode=arg

Windows OS:
/Qopenmp-target-teams-default-vla-alloc-mode:arg
```

**参数：**

- `malloc` — 使用 malloc/free 分配/释放本地副本，使它们在 team 的线程之间共享。可能需要使用 LIBOMPTARGET_DYNAMIC_MEMORY_SIZE=<num-mbytes> 调整 malloc/free 缓冲区的大小。
- `wilocal` — 默认值。通过使本地副本对每个 team 的每个线程私有，使用栈（stack）分配。例如：对每个 work-item 私有，这使用更多内存但避免了同步开销。

**默认值：** wilocal — 通过使本地副本对每个 team 的每个线程私有，使用栈分配。

<!-- ==== PAGE 167 ==== -->

**说明：**

指定对于 spir64 设备，私有于 teams 和 distribute 构造的变长/假定大小数组的本地副本默认如何分配。

> 注意：当编译器的分析确定某个 VLA 不需要在 team 的线程之间共享时，它总是使用 wilocal 模式分配其私有副本。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例。

- **Linux：**

```text
cat tgt_teams_par_priv_vla.c
#include <stdio.h>

void f1(int n) {
  int x[n];
#pragma omp target teams num_teams(1) private(x) thread_limit(4)
  {
#pragma omp parallel shared(x)
#pragma omp critical
    printf("%p\n", &x[0]);
  }
}

int main() { f1(4); }

# Each thread in the team has its own x, hence the addresses are different.
icpx -O0 -fiopenmp -fopenmp-targets=spir64 tgt_teams_par_priv_vla.c && ./a.out
0x3f00000000860390
0x3f000000008603a0
0x3f000000008603b0
0x3f000000008603c0

# Every thread in the team shares the same x.
icpx -O0 -fiopenmp -fopenmp-targets=spir64 tgt_teams_par_priv_vla.c -fopenmp-target-teams-default-vla-alloc-mode=malloc && ./a.out
0xff00000026600000
0xff00000026600000
0xff00000026600000
0xff00000026600000
```

- **Windows：**

```text
cat tgt_teams_par_priv_vla.c
#include <stdio.h>

void f1(int n) {
```

<!-- ==== PAGE 168 ==== -->

```text
  int x[n];
#pragma omp target teams num_teams(1) private(x) thread_limit(4)
  {
#pragma omp parallel shared(x)
#pragma omp critical
    printf("%p\n", &x[0]);
  }
}

int main() { f1(4); }

# Each thread in the team has its own x, hence the addresses are different.
icx -O0 -fiopenmp -fopenmp-targets=spir64 tgt_teams_par_priv_vla.c && ./a.out
0x3f00000000860390
0x3f000000008603a0
0x3f000000008603b0
0x3f000000008603c0

# Every thread in the team shares the same x.
icx -O0 -fiopenmp -fopenmp-targets=spir64 tgt_teams_par_priv_vla.c -fopenmp-target-teams-default-vla-alloc-mode=malloc && ./a.out
0xff00000026600000
0xff00000026600000
0xff00000026600000
0xff00000026600000
```

---

### fopenmp-targets, Qopenmp-targets

如果已启用 OpenMP* 特性，则启用向指定 GPU 目标的卸载。

**语法：**

```text
Linux OS:
-fopenmp-targets=triple

Windows OS:
/Qopenmp-targets:triple
```

**参数：** `triple` 是目标三元组（target triple）设备名称。支持以下三元组：

| 值 | 说明 |
| --- | --- |
| `spir64` | 告知编译器启用向基于 SPIR64 的设备的卸载。 |
| `spir64_x86_64` | 告知编译器启用向 Intel® CPU 的卸载。 |
| `spir64_gen` | 告知编译器启用向 Intel® 处理器显卡（Processor Graphics）的卸载。 |

<!-- ==== PAGE 169 ==== -->

例如，当您指定 spir64 时，编译器会为 Intel® GPU 设备生成一个 x86 + SPIR64（64 位标准可移植中间表示（Standard Portable Intermediate Representation））胖二进制（fat binary）。

**默认值：** OFF — 如果未指定此选项，则不创建胖二进制文件。

**说明：**

如果已启用 OpenMP* 特性，则此选项启用向指定 GPU 目标的卸载。

要使用此选项，必须通过指定以下选项之一来启用对 OpenMP* 特性的识别：

- **Linux：**
  - -qopenmp
  - -fiopenmp
  - -fopenmp
- **Windows：**
  - /Qopenmp
  - /Qiopenmp

以下是一个示例：

```text
icx -fiopenmp -fopenmp-targets=spir64 matmul_offload.cpp -o matmul
```

当您指定 -fopenmp-targets 或 /Qopenmp-targets 时，目标编译会禁用 C++ 异常处理（exception handling）。

- **Linux：** 对于主机编译，如果要禁用 C++ 异常处理，必须指定选项 -fno-exceptions。

> 注意：启用 OpenMP* 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：**
- Windows：Visual Studio: DPC++ > Language > Enable OpenMP Offloading；C/C++ > Language [Intel C++] > Enable OpenMP Offloading；Intel(R) oneAPI DPC++ Compiler > Language > Enable OpenMP Offloading；Intel C++ Compiler > Language > Enable OpenMP Offloading
- Linux：Eclipse: Intel(R) oneAPI DPC++ Compiler > Language > Enable OpenMP Offloading；Intel C++ Compiler > Language > Enable OpenMP Offloading

<!-- ==== PAGE 170 ==== -->

**替代选项：** 无

**另请参阅：**
- fiopenmp, Qiopenmp compiler option
- qopenmp, Qopenmp compiler option

---

### fsycl

允许程序作为 SYCL 程序（而非普通 C++11 程序）编译。

**语法：**

```text
Linux OS:
-fsycl

Windows OS:
-fsycl
```

**参数：** 无

**默认值：**
- SYCL：ON — C++ 程序按 SYCL 程序编译。
- C++：OFF — C++ 程序按 C++11 程序编译。

**说明：**

此选项允许程序作为 SYCL 程序（而非普通 C++11 程序）编译。

> 注意：在 Windows 上，选项 -fsycl 会设置选项 /MD，它告知链接器（linker）在多线程动态链接运行时库中查找未解析的引用。不能指定选项 /MT。

> 注意：在 Windows 上，为防止潜在的 sycl.lib 库冲突，应在链接命令中指定所需 SYCL 库来添加它。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：** fsycl-targets compiler option

<!-- ==== PAGE 171 ==== -->

---

### fsycl-add-default-spec-consts-image

启用或禁用为每个使用特化常量（specialization constant）的设备映像（device image）生成副本，并将该特化常量的所有实例替换为相关 specialization_id 变量中定义的默认值。

**语法：**

```text
Linux OS:
-fsycl-add-default-spec-consts-image
-fno-sycl-add-default-spec-consts-image

Windows OS:
-fsycl-add-default-spec-consts-image
-fno-sycl-add-default-spec-consts-image
```

**参数：** 无

**默认值：** OFF — 不生成设备映像副本，特化常量保持不变。

**说明：**

此选项启用或禁用为每个使用特化常量的设备映像生成副本，并将该特化常量的所有实例替换为相关 specialization_id 变量中定义的默认值。

如果设备映像不使用特化常量，则不生成副本。在这种情况下，SYCL 运行时根据特化常量值是否与相关 specialization_id 变量中指定的默认值不同，在新生成的设备映像和原始设备映像之间进行选择。

此选项仅在配合提前编译（Ahead of Time，AOT）使用时才有用。

如果指定 -fno-sycl-add-default-spec-consts-image，则禁用为使用特化常量的设备映像生成副本（所有实例都被替换为默认值）。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：此选项仅适用于主机编译。启用设备卸载时，它不会影响设备特定编译。

**IDE 等效项：** 无

<!-- ==== PAGE 172 ==== -->

**替代选项：** 无

**示例：**

请考虑以下命令：

```text
icpx -fsycl -fsycl-add-default-spec-consts-image ./code.cpp
```

上述命令会生成此错误：

```text
warning: -fsycl-add-default-spec-consts-image flag has an effect only in Ahead of Time Compilation mode (AOT).
```

以下命令成功触发设备映像副本的生成：

```text
icpx -fsycl -fsycl-add-default-spec-consts-image -fsycl-targets=spir64_gen -Xs "-device skl" ./code.cpp
```

以下命令阻止设备映像副本的生成：

```text
icpx -fsycl -fno-sycl-add-default-spec-consts-image -fsycl-targets=spir64_gen -Xs "-device skl" ./code.cpp
```

**另请参阅：** fsycl compiler option

---

### fsycl-allow-device-dependencies

确定拆分设备代码时是否允许设备映像之间存在依赖关系。这是一个已弃用的选项，将在未来的版本中移除。替代选项是 fsycl-allow-device-image-dependencies。

**语法：**

```text
Linux OS:
-fsycl-allow-device-dependencies
-fno-sycl-allow-device-dependencies

Windows OS:
-fsycl-allow-device-dependencies
-fno-sycl-allow-device-dependencies
```

**参数：** 无

**默认值：** -fno-sycl-allow-device-dependencies — 拆分设备代码时不允许设备映像之间存在依赖关系。

**说明：**

此选项确定拆分设备代码时是否允许设备映像之间存在依赖关系。

选项 -fsycl-allow-device-dependencies 允许设备映像之间存在依赖关系。

选项 -fno-sycl-allow-device-dependencies 构建完整自包含（self-contained）、无依赖关系的设备映像。

<!-- ==== PAGE 173 ==== -->

> 注意：使用此选项时，还必须指定选项 -fsycl。

> 注意：此选项仅影响设备代码编译。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例：

- **Linux：**

```text
icpx -fsycl test.cpp -fsycl-allow-device-dependencies
icpx -fsycl test.cpp -fno-sycl-allow-device-dependencies
```

- **Windows：**

```text
icx -fsycl test.cpp -fsycl-allow-device-dependencies
icx -fsycl test.cpp -fno-sycl-allow-device-dependencies
```

**另请参阅：** fsycl-allow-device-image-dependencies compiler option

---

### fsycl-allow-device-image-dependencies

确定拆分设备代码时是否允许设备映像之间存在依赖关系。

**语法：**

```text
Linux OS:
-fsycl-allow-device-image-dependencies
-fno-sycl-allow-device-image-dependencies

Windows OS:
-fsycl-allow-device-image-dependencies
-fno-sycl-allow-device-image-dependencies
```

**参数：** 无

**默认值：** -fno-sycl-allow-device-image-dependencies — 拆分设备代码时不允许设备映像之间存在依赖关系。

<!-- ==== PAGE 174 ==== -->

**说明：**

此选项确定拆分设备代码时是否允许设备映像之间存在依赖关系。

选项 -fsycl-allow-device-image-dependencies 允许设备映像之间存在依赖关系。

选项 -fno-sycl-allow-device-image-dependencies 构建完整自包含、无依赖关系的设备映像。

> 注意：使用此选项时，还必须指定 -fsycl。
> 此选项仅影响设备代码编译。

**IDE 等效项：** 无

**替代选项：** 无

**示例：**

以下展示了使用此选项的示例：

- **Linux：**

```text
icpx -fsycl test.cpp -fsycl-allow-device-image-dependencies
icpx -fsycl test.cpp -fno-sycl-allow-device-image-dependencies
```

- **Windows：**

```text
icx -fsycl test.cpp -fsycl-allow-device-image-dependencies
icx -fsycl test.cpp -fno-sycl-allow-device-image-dependencies
```

---

### fsycl-dead-args-optimization

启用消除 SYCL 死内核参数（dead kernel arguments）。

**语法：**

```text
Linux OS:
-fsycl-dead-args-optimization
-fno-sycl-dead-args-optimization

Windows OS:
-fsycl-dead-args-optimization
-fno-sycl-dead-args-optimization
```

**参数：** 无

**默认值：** OFF — 不消除 SYCL 死内核参数。此默认值将来可能会更改。

<!-- ==== PAGE 175 ==== -->

**说明：**

此选项启用消除 SYCL 死内核参数。此优化可以提高性能。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 如果指定 -fno-sycl-dead-args-optimization，则禁用此优化。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fsycl-device-code-split

指定 SYCL* 设备代码模块的装配方式。

**语法：**

```text
Linux OS:
-fsycl-device-code-split[=value]

Windows OS:
-fsycl-device-code-split[=value]
```

**参数：** `value` 只能是以下值之一：

| 值 | 说明 |
| --- | --- |
| `per_kernel` | 为每个 SYCL* 内核创建一个独立的设备代码模块。每个设备代码模块将包含一个内核及其所有依赖项，如被调用的函数和使用的变量。 |
| `per_source` | 为每个源文件（翻译单元（translation unit））创建一个独立的设备代码模块。每个设备代码模块将包含按源文件分组的内核集合及其所有依赖项，如所有使用的变量和被调用的函数，包括来自其他翻译单元的、以 SYCL_EXTERNAL 宏标记的函数。 |
| `off` | 为所有内核创建单个模块。如果指定了选项 -fsycl-no-rdc，则行为与 per_source 相同。 |
| `auto` | 编译器将使用启发式选择拆分设备代码的最佳方式。这与指定不带值的 fsycl-device-code-split 相同。 |

<!-- ==== PAGE 176 ==== -->

**默认值：** auto — 无论是不指定编译器选项，还是指定编译器选项但省略值，默认值都是 auto。编译器将使用启发式选择拆分设备代码的最佳方式。

**说明：**

此选项指定 SYCL* 设备代码模块的装配方式。

> 小心：如果还指定了选项 -fno-sycl-rdc，则选项 -fsycl-device-code-split=off 等同于 -fsycl-device-code-split=per_source。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：** fsycl-rdc compiler option

---

### fsycl-device-lib

为 SYCL* 目标启用或禁用某些设备库。

**语法：**

```text
Linux OS:
-fsycl-device-lib=library[,library,...]
-fno-sycl-device-lib=library[,library,...]

Windows OS:
-fsycl-device-lib=library[,library,...]
-fsycl-device-lib=library[,library,...]
```

<!-- ==== PAGE 177 ==== -->

**参数：** `library` 可能的值有：

| 值 | 说明 |
| --- | --- |
| `libm-fp32` | 启用与 fp32 设备数学库的链接。 |
| `libm-fp64` | 启用与 fp64 设备数学库的链接。 |
| `libc` | 启用与 C 库的链接。 |
| `all` | 启用与 libm-fp32、libm-fp64 和 libc 库的链接。 |

要链接多个库，请在库名之间加上逗号。例如，如果要同时链接 libm-fp32 设备库和 C 库，请指定：libm-fp32,libc。

库名之间不要添加空格。

请注意，如果指定 "all"，它将取代您可能指定的任何其他值。

**默认值：** OFF — 禁用与此目标的设备库的链接。

**说明：**

此选项为 SYCL* 目标启用或禁用某些设备库。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 如果指定 fno-sycl-device-lib=library，则禁用与 SYCL* 目标的指定库的链接。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：**
- Windows：Visual Studio: Linker > General > Enable linking of the device libraries；Linker > General > Disable linking of the device libraries

<!-- ==== PAGE 178 ==== -->

- Linux：Eclipse: Linker > Libraries > Enable linking of the device libraries；Eclipse: Linker > Libraries > Disable linking of the device libraries

**替代选项：** 无

---

### fsycl-device-obj

让您指定结果对象中存储的设备代码格式。这是一个实验性功能。

**语法：**

```text
Linux OS:
-fsycl-device-obj=arg

Windows OS:
-fsycl-device-obj=arg
```

**参数：** `arg` 只能是以下值之一：

| 值 | 说明 |
| --- | --- |
| `llvmir` | 创建基于指令指针（Instruction Pointer，IP-based）的胖对象。 |
| `spirv` | 创建基于标准可移植中间表示（SPIR-V*）的对象。 |

**默认值：** -fsycl-device-obj=llvmir — 如果未指定选项 -fsycl-device-obj，编译器将创建基于 IP 的胖对象。

**说明：**

此选项让您指定结果对象中存储的设备代码格式。这是一个实验性功能。

> 注意：此编译器选项针对目标二进制类型，无论它是与主机对象捆绑在一起，还是使用 -fsycl-device-only 独立生成。

**IDE 等效项：** 无

**替代选项：** 无

---

### fsycl-device-only

告知编译器生成仅含设备的（device-only）二进制文件。

<!-- ==== PAGE 179 ==== -->

**语法：**

```text
Linux OS:
-fsycl-device-only

Windows OS:
-fsycl-device-only
```

**参数：** 无

**默认值：** OFF — 不生成仅含设备的二进制文件。

**说明：**

此选项告知编译器生成仅含设备的二进制文件。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fsycl-early-optimizations

在生成 SPIR-V* 之前启用与 LLVM 相关的优化。

**语法：**

```text
Linux OS:
-fsycl-early-optimizations
-fno-sycl-early-optimizations

Windows OS:
-fsycl-early-optimizations
-fno-sycl-early-optimizations
```

**参数：** 无

**默认值：** ON — 在生成 SPIR-V* 之前启用与 LLVM 相关的优化。

<!-- ==== PAGE 180 ==== -->

**说明：**

此选项在生成 SPIR-V* 之前启用与 LLVM 相关的优化。这些优化可以提高性能。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 如果指定 -fno-sycl-early-optimizations，则禁用这些优化。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：**
- Visual Studio：Visual Studio: DPC++ > Optimization > Enable/Disable DPC++ early optimization before generation of SPIR-V code
- Eclipse：Eclipse: Intel(R) oneAPI DPC++ Compiler > Optimization > Enable/Disable DPC++ early optimization before generation of SPIR-V code

**替代选项：** 无

---

### fsycl-enable-function-pointers

为 SYCL 内核和设备函数启用函数指针（function pointer）及对虚函数（virtual function）的支持。这是一个实验性功能。

**语法：**

```text
Linux OS:
-fsycl-enable-function-pointers

Windows OS:
-fsycl-enable-function-pointers
```

**参数：** 无

**默认值：** OFF — 不启用函数指针，且不支持 SYCL 内核和设备函数的虚函数。

<!-- ==== PAGE 181 ==== -->

**说明：**

此选项为 SYCL 内核和设备函数启用函数指针及对虚函数的支持。这是一个实验性功能。

此增强支持仅限于 CPU 设备，目前不能用于 GPU 设备。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fsycl-esimd-force-stateless-mem

确定编译器是否在目标设备上的 ESIMD 内核中强制执行无状态（stateless）内存访问。这是一个实验性功能。

**语法：**

```text
Linux OS:
-fsycl-esimd-force-stateless-mem
-fno-sycl-esimd-force-stateless-mem

Windows OS:
-fsycl-esimd-force-stateless-mem
-fno-sycl-esimd-force-stateless-mem
```

**参数：** 无

**默认值：** OFF — 有状态（stateful）的内存访问不会被转换为无状态。

**说明：**

此选项确定编译器是否在目标设备上的 ESIMD 内核中强制执行无状态内存访问。这是一个实验性功能。

选项 -fsycl-esimd-force-stateless-mem 使用 SYCL* 访问器（accessor）将有状态内存转换为无状态内存。无法自动转换的 SIMD 内建函数（intrinsic）将被禁用，并在编译阶段报告。

<!-- ==== PAGE 182 ==== -->

在目标不支持有状态访问的情况下，选项 -fsycl-esimd-force-stateless-mem 可能有助于避免使用 SYCL 访问器编写的程序中每 surface 4Gb 限制引起的问题。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 如果指定 -fno-sycl-esimd-force-stateless-mem，编译器不强制执行无状态内存访问。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

---

### fsycl-explicit-simd

启用或禁用实验性的 "Explicit SIMD" SYCL* 扩展。这是一个已弃用的选项，可能会在未来的版本中移除。

**语法：**

```text
Linux OS:
-fsycl-explicit-simd
-fno-sycl-explicit-simd

Windows OS:
-fsycl-explicit-simd
-fno-sycl-explicit-simd
```

**参数：** 无

**默认值：** -fno-sycl-explicit-simd — 禁用 Explicit SIMD SYCL* 扩展。

**说明：**

此选项启用或禁用实验性的 "Explicit SIMD" SYCL* 扩展。

如果指定选项 -fsycl-explicit-simd，它将为底层 Intel GPU 编程启用实验性的 "Explicit SIMD" SYCL* 扩展。它允许您编写显式向量化的设备代码。请注意，此功能的 API 将来可能会更改。

<!-- ==== PAGE 183 ==== -->

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：** Explicit SIMD SYCL* Extension

---

### fsycl-force-target

强制编译器在从命令行上任何给定对象中提取设备代码时，使用指定的目标三元组（target triple）设备。

**语法：**

```text
Linux OS:
-fsycl-force-target=triple

Windows OS:
-fsycl-force-target=triple
```

**参数：** `triple` 是目标三元组设备名称。它告知编译器应从已生成的胖对象或存档中解绑（unbundle）或提取哪个目标。支持以下三元组：

| 值 | 说明 |
| --- | --- |
| `spir64` | 告知编译器目标是基于 SPIR64 的设备。 |
| `spir64_x86_64` | 告知编译器目标是 Intel® CPU。 |
| `spir64_gen` | 告知编译器目标是 Intel® 处理器显卡。 |

**默认值：** OFF — 如果未指定此选项，编译器将根据选项 -fsycl-targets 的设置进行解绑或提取。

<!-- ==== PAGE 184 ==== -->

**说明：**

此选项强制编译器在从命令行上任何给定对象中提取设备代码时，使用指定的目标三元组设备。

您的对象中可以同时有 spir64 和 spir64_gen。指定 -fsycl-force-target 时，编译器将使用该选项中指定的目标。即使 -fsycl-targets 中指定了值，也不会使用它。

> 注意：使用此选项时，还必须指定选项 -fsycl。
> 有关可用 SYCL 驱动程序的详细信息，请参阅 Invoke the Compiler（调用编译器）。

> 注意：启用 SYCL 设备卸载时，此选项仅适用于设备特定编译。

**IDE 等效项：**
- Visual Studio：Visual Studio: C/C++ > General > Force SYCL offloading bundling target；DPC++ > General > Force SYCL offloading bundling target
- Eclipse：Eclipse: Intel(R) C++ Compiler > General > DPC++ > Force SYCL offloading bundling target；Intel(R) oneAPI DPC++ Compiler > General > DPC++ > Force SYCL offloading bundling target

**替代选项：** 无

**示例：**

以下命令行序列演示了使用此选项的一种方式：

```text
icx -fsycl -fsycl-targets=spir64_gen -fsycl-force-target=spir64
```

在这种情况下，将提取 spir64 对象/存档，但 spir64_gen 目标仍将照常编译。

**另请参阅：**
- fsycl compiler option
- fsycl-targets compiler option

---

### fsycl-fp64-conv-emu

告知编译器对仅含 fp64 转换运算、不含 fp64 计算运算的内核使用 fp64 部分仿真（partial emulation）。这要求 Intel GPU 支持 fp64 部分仿真。

**语法：**

```text
Linux OS:
-fsycl-fp64-conv-emu
```
