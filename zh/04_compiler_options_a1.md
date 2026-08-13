<!-- ==== PAGE 52 ==== -->

### __regcall 在寄存器中或栈中的放置

在完成数据类型分类（Data Type Classifications）和结构化数据类型分类规则（Structured Data Type Classification Rules）中所述的分类之后，__regcall 参数和返回值将根据以下规则放入可用寄存器（Available Registers）中指定的寄存器，或放入内存中：

- 数据类型值的每个块（基于 Intel® 64 架构的系统中为八个字节）被分配一个寄存器类。如果可用寄存器（Available Registers）中有足够的该类寄存器可用，则整个值在寄存器中传递，否则该值通过栈传递。
- 如果分类使用一个或多个寄存器类，则按可用寄存器（Available Registers）表中给出的顺序使用这些类的寄存器。
- 如果某个必需的寄存器类中没有更多可用寄存器，则整个值放入栈中。

### __regcall 保留其值的寄存器

以下寄存器在 __regcall 调用过程中保留其值，只要它们未用于传递参数或返回值：

| 寄存器类/ABI | Intel® 64（Linux） | Intel® 64（Windows） |
| --- | --- | --- |
| GPR | R12 - R15、RBX、RBP、RSP | R12 - R15、RBX、RBP、RSP |
| FP | 无 | 无 |
| MMX | 无 | 无 |
| XMM | XMM8 - XMM15 | XMM8 - XMM15 |
| YMM | XMM8 - XMM15 | XMM8 - XMM15 |
| ZMM | XMM8 - XMM15 | XMM8 - XMM15 |

所有其他寄存器在本次调用中均不保留其值。

#### 另请参阅

- 结构化数据类型分类规则（Structured Data Type Classification Rules）
- 数据类型分类（Data Type Classifications）
- 可用寄存器（Available Registers）

# Compiler Options（编译器选项）

编译器支持许多可在应用程序中使用的编译器选项。

本内容提供以下内容：

- 按字母顺序排列的编译器选项列表，包含其简要描述。
- SYCL* 已弃用选项列表，以及 C++ 已弃用和已移除选项的列表。
- 编译器选项的通用规则，以及我们在引用选项时使用的约定。
- 关于编译器选项描述中内容的详细信息。
- 每个编译器选项的描述。描述按选项的功能类别列出。在每个类别中，选项按字母顺序排列。

本编译器支持 Clang 编译器选项。我们不记录这些选项，但您可以在命令行上检查 -help，以查看是否支持某个特定选项。有关 Clang 选项的更多信息，请参阅 Clang 文档。

Intel 编译器的某些默认值可能与开源编译器的默认值不同。例如，以下为 Intel 编译器与开源 Clang 编译器之间的一些默认设置差异：

<!-- ==== PAGE 53 ==== -->

| 选项 | Intel 默认值 | Clang 默认值 |
| --- | --- | --- |
| `-fp-model` | `fast` | `precise` |
| `-O` | `O2` | `O0` |
| `-fveclib` | `SVML` | 未为 `-fveclib` 设置默认值 |

> 注意：如果您想使用 Microsoft Visual C++* (MSVC) 兼容的选项语法（选项以 / 开头），则必须使用相应的编译器。有关应使用哪个编译器驱动程序的信息，请参阅 Invoke the Compiler（调用编译器）。

有关新功能（例如新的编译器选项）的详细信息，请参阅发行说明（Release Notes）。

## 编译器选项使用的约定

以下约定用于描述编译器选项。

| 约定 | 说明 |
| --- | --- |
| 无初始 – 或 / | 此简写用于 Linux 和 Windows 上除初始字符外相同的选项名。例如，Fa 表示：<br>Linux：`-Fa`<br>Windows：`/Fa` |
| `[Q]option-name` | 此简写用于仅因 Windows 形式以 Q 开头而不同的选项名。例如，[Q]ipo 表示：<br>Linux：`-ipo`<br>Windows：`/Qipo` |
| `[q or Q]option-name` | 此简写用于仅因 Linux 形式以 q 开头、Windows 形式以 Q 开头而不同的选项名。例如，[q or Q]opt-report 表示：<br>Linux：`-qopt-report`<br>Windows：`/Qopt-report` |
| `/option` 或 `-option` | 选项名前的斜杠表示该选项在 Windows 上可用。选项名前的破折号表示该选项在 Linux 系统上可用。例如：<br>Linux：`-help`<br>Windows：`/help`<br>注意：如果某个选项在所有受支持的操作系统上均可用，则该选项的常规描述中不会出现斜杠或破折号。斜杠和破折号仅出现在描述选项语法的位置。差异较大的编译器选项名将完整显示。 |

<!-- ==== PAGE 54 ==== -->

| 约定 | 说明 |
| --- | --- |
| `/option:argument` 或 `-option=argument` | 表示该选项需要一个参数。 |
| `/option:keyword` 或 `-option=keyword` | 表示该选项需要其中一个关键字值。 |
| `/option[:keyword]` 或 `-option[=keyword]` | 表示该选项可以单独使用，也可以与可选关键字一起使用。 |
| `option[n]` 或 `option[:n]` 或 `option[=n]` | 表示该选项可以单独使用，也可以与可选值一起使用。例如，在 `-unroll[=n]` 中，可以省略 n，也可以为 n 指定有效值。 |
| `option[-]` | 表示尾随的连字符禁用该选项。例如，`/Qglobal_hoist-` 禁用 Windows 选项 /Qglobal_hoist。 |
| `[no]option` 或 `[no-]option` | 表示选项前的 no 或 no- 禁用该选项。例如：在 Linux 选项 `-[no-]global_hoist` 中，-global_hoist 启用该选项，而 -no-global_hoist 禁用该选项。在某些选项中，no 出现在选项名的后面。例如，-fno-inline 禁用 -finline 选项。 |

**另请参阅：**
- fp-model, fp compiler option

## 按字母顺序排列的选项列表

下表按字母顺序列出了当前的编译器选项。

> 注意：本编译器支持 Clang 编译器选项。我们不记录这些选项，但您可以在命令行上检查 -help，以查看是否支持某个特定选项。有关 Clang 选项的更多信息，请参阅 Clang 文档。

| 选项 | 描述 |
| --- | --- |
| `ansi` | 启用与 GCC 选项 ansi 的语言兼容性。 |
| `arch` | 告知编译器它可能针对哪些功能，包括它可能生成的指令集。 |
| `ax, Qax` | 告知编译器在存在性能优势时为 Intel® 处理器生成多个特定于功能的自动分派（auto-dispatch）代码路径。 |
| `B` | 指定可用于查找包含文件、库和可执行文件的目录。 |
| `C` | 在预处理的源代码输出中放置注释。 |
| `c` | 使编译器只生成目标文件而不进行链接。 |
| `D` | 定义可与可选值关联的宏名。 |

<!-- ==== PAGE 55 ==== -->

| 选项 | 描述 |
| --- | --- |
| `dD, QdD` | 与选项 -dM 相同，但在预处理源代码中输出 #define 指令。 |
| `debug`（Linux*） | 启用或禁用调试信息的生成。 |
| `debug`（Windows*） | 启用或禁用调试信息的生成。 |
| `device-math-lib` | 启用或禁用某些设备库。 |
| `dM, QdM` | 告知编译器在预处理后输出生效的宏定义。 |
| `dryrun` | 指定显示但不执行驱动程序工具命令。 |
| `dumpmachine` | 显示目标机器和操作系统配置。 |
| `dumpversion` | 显示编译器的版本号。 |
| `E` | 使预处理器将输出发送到 stdout。 |
| `EH` | 指定要执行的异常处理模型。 |
| `EP` | 使预处理器将输出发送到 stdout，并省略 #line 指令。 |
| `F`（Windows） | 指定程序的栈保留量。 |
| `Fa` | 指定应生成汇编清单文件。 |
| `fasm-blocks` | 允许在 C 或 C++ 文件中使用程序集代码块和整个汇编函数。 |
| `fast` | 在整个程序中最大化速度。 |
| `fasynchronous-unwind-tables` | 确定展开信息是在指令边界还是在调用边界精确。 |
| `fbuiltin, Oi` | 启用或禁用内建函数（intrinsics）的内联展开。 |
| `fcf-protection, Qcf-protection` | 启用控制流强制技术（Control-Flow Enforcement Technology，CET）保护，该技术可防御利用漏洞的某些攻击。此选项提供对 CET 的初步支持。 |
| `fcommon` | 确定编译器是否将公共符号视为全局定义。 |
| `fdata-sections, Gw` | 将每个数据项放入其自己的 COMDAT 段中。 |
| `Fe` | 指定已构建程序或动态链接库的名称。 |
| `fexceptions` | 启用异常处理表生成。 |

<!-- ==== PAGE 56 ==== -->

| 选项 | 描述 |
| --- | --- |
| `ffp-accuracy` | 允许您为浮点运算和库调用指定所需的精度（accuracy）。 |
| `ffp-contract` | 控制编译器何时允许形成融合浮点运算，如融合乘加（FMA）。允许融合运算产生比单独执行各运算更精确的结果。 |
| `ffreestanding, Qfreestanding` | 确保编译在独立（freestanding）环境中进行。 |
| `ffunction-sections, Gy` | 将每个函数放入其自己的 COMDAT 段中。 |
| `fgnu89-inline` | 告知编译器在 C99 模式下对内联函数使用 C89 语义。 |
| `fimf-absolute-error, Qimf-absolute-error` | 定义数学库函数结果的最大允许绝对误差。 |
| `fimf-accuracy-bits, Qimf-accuracy-bits` | 定义数学库函数结果（包括除法和平方根）的相对误差。 |
| `fimf-arch-consistency, Qimf-arch-consistency` | 确保数学库函数在同一架构的不同微架构实现上产生一致的结果。 |
| `fimf-domain-exclusion, Qimf-domain-exclusion` | 指示数学函数必须提供正确结果的输入参数域。 |
| `fimf-max-error, Qimf-max-error` | 定义数学库函数结果（包括除法和平方根）的最大允许相对误差。 |
| `fimf-precision, Qimf-precision` | 允许您指定编译器在决定使用哪些数学库函数时应使用的精度（accuracy）级别。 |
| `fimf-use-svml, Qimf-use-svml` | 指示编译器使用短向量数学库（Short Vector Math Library，SVML）而不是 Intel® oneAPI DPC++/C++ Compiler 数学库（LIBM）来实现数学库函数。 |
| `finline` | 告知编译器内联声明为 __inline 的函数并执行 C++ 内联。 |
| `finline-functions` | 为单文件编译启用函数内联。 |
| `fiopenmp, Qiopenmp` | 启用对 OpenMP* 功能（如 parallel、simd 和 offloading 指令）的识别，并告知并行化器根据 OpenMP 指令生成多线程代码。这是编译器选项 -qopenmp（和 /Qopenmp）的替代选项。 |
| `FI` | 告知预处理器将指定文件名作为头文件包含。 |
| `fixed` | 使链接器创建只能在首选基址加载的程序。 |
| `fjump-tables` | 确定是否为 switch 语句生成跳转表。 |
| `fkeep-static-consts, Qkeep-static-consts` | 告知编译器保留源中未引用的变量的分配。 |
| `flink-huge-device-code` | 告知编译器将设备代码放在链接后二进制文件的较后位置。这是为了防止设备代码大于 2GB 时，周围的可执行和可链接格式（Executable and Linkable Format，ELF）段之间出现 32 位 PC 相对重定位。 |
| `flto` | 启用全程序链接时优化（link time optimization，LTO）。 |

<!-- ==== PAGE 57 ==== -->

| 选项 | 描述 |
| --- | --- |
| `fma, Qfma` | 确定如果目标处理器上存在融合乘加（FMA）指令，编译器是否生成这些指令。 |
| `fmaintain-32-byte-stack-align, Qmaintain-32-byte-stack-align` | 告知编译器，对于具有外部链接的函数，如果栈对齐不确定，则将栈重新对齐到 32 字节，并对其他函数保持 32 字节对齐。 |
| `fmath-errno` | 告知编译器在调用标准数学库函数后可以可靠地测试 errno。 |
| `fno-gnu-keywords` | 告知编译器不将 typeof 识别为关键字。 |
| `fno-operator-names` | 禁用对标准中指定的运算符名称的支持。 |
| `fno-rtti` | 禁用对运行时类型信息（RTTI）的支持。 |
| `fno-sycl-libspirv` | 禁用对 libspirv（SPIR-V* 工具库）的检查。 |
| `Fo` | 指定目标文件的名称。 |
| `foffload-fp32-prec-div` | 告知编译器强制执行正确的舍入，因为 SYCL* 和其他卸载（offload）语言不遵循 IEEE 754 精度要求，适用于各种应用程序（例如：PyTorch*）。 |
| `foffload-fp32-prec-sqrt` | 告知编译器强制执行正确的舍入，因为 SYCL* 和其他卸载语言不遵循 IEEE 754 精度要求，适用于各种应用程序（例如：PyTorch*）。 |
| `fomit-frame-pointer` | 确定在优化中 EBP 是否用作通用寄存器。 |
| `fopenmp` | 启用对 OpenMP 功能的识别，并告知并行化器根据 OpenMP 指令生成多线程代码。此选项会在编译器前端（front-end）中对 OpenMP 结构进行降低（lowering，由 LLVM 社区实现），其性能预计不如使用选项 -fiopenmp（该选项启用 Intel 实现的 OpenMP 结构，在编译器后端中完成降低）。此外，此选项不支持向 GPU 卸载（offload）。 |
| `fopenmp-concurrent-host-device-compile, Qopenmp-concurrent-host-device-compile` | 执行 OpenMP 卸载编译时，启用主机和目标编译步骤的并行编译。这是一个实验性功能。 |
| `fopenmp-declare-target-scalar-defaultmap, Qopenmp-declare-target-scalar-defaultmap` | 确定对 target pragma 中引用的标量变量应用哪种隐式数据映射/共享规则。 |
| `fopenmp-device-code-split, Qopenmp-device-code-split` | 为 OpenMP 卸载 AOT 编译启用 SPIR-V 内核的并行编译。 |
| `fopenmp-device-lib` | 为 OpenMP 目标启用或禁用某些设备库。 |
| `fopenmp-device-link` | 确定编译器是在编译步骤而不是链接步骤中执行设备链接。对 OpenMP 卸载编译启用后，它会在生成的 fat object 中生成文件设备二进制文件。 |
| `fopenmp-max-parallel-link-jobs, Qopenmp-max-parallel-link-jobs` | 确定设备链接步骤期间要执行的最大并行操作数（适用时）。 |

<!-- ==== PAGE 58 ==== -->

| 选项 | 描述 |
| --- | --- |
| `fopenmp-offload-mandatory, Qopenmp-offload-mandatory` | 指示编译器仅生成 OpenMP target 区域的设备版本。 |
| `fopenmp-target-buffers, Qopenmp-target-buffers` | 启用一种方法来克服某些 OpenMP 卸载 SPIR-V 设备在目标对象大于 4GB 时产生错误代码的问题。 |
| `fopenmp-target-default-sub-group-size, Qopenmp-target-default-sub-group-size` | 允许您在向基于 SPIR64 的设备卸载时，为 OpenMP target 结构生成的单程序多数据（single program multiple data，SPMD）内核全局指定默认子组大小。 |
| `fopenmp-target-loopopt, Qopenmp-target-loopopt` | 当设置或指定选项 O2 或更高时，为 OpenMP 卸载设备编译启用循环优化器和自动向量化。 |
| `fopenmp-target-simd, Qopenmp-target-simd` | 当设置或指定选项级别 O2 或更高时，为 OpenMP 卸载设备编译启用 OpenMP SIMD 循环向量化。 |
| `fopenmp-target-teams-default-vla-alloc-mode, Qopenmp-target-teams-default-vla-alloc-mode` | 使您能够更改在 OpenMP teams 和 distribute 结构上的私有化子句（private、firstprivate 等）中指定的可变长度/假定大小数组的本地副本的默认分配方式。 |
| `fopenmp-targets, Qopenmp-targets` | 如果已启用 OpenMP 功能，则启用向指定 GPU 目标的卸载。 |
| `foptimize-sibling-calls` | 确定编译器是否优化尾部递归调用。 |
| `fortlib` | 告知 C/C++ 编译器驱动程序链接 Fortran 库。此选项主要用于 C/C++ 的混合语言编程。 |
| `Fp` | 允许您为预编译头文件指定备用路径或文件名。 |
| `fpack-struct` | 指定应打包结构成员。 |
| `fpermissive` | 告知编译器允许不符合规范的代码。 |
| `fpic` | 确定编译器是否生成位置无关代码（position-independent code）。 |
| `fpie` | 告知编译器生成位置无关代码。生成的代码只能链接到可执行文件中。 |
| `fp-model, fp` | 控制浮点计算的语义。 |
| `fpreview-breaking-changes` | 允许用户告知编译器他们愿意放弃向后兼容性保证，并允许编译器启用将在下一个主要版本中出现的新的破坏性向后兼容更改。 |
| `fprofile-dwo-dir` | 指定使用 -fprofile-sample-generate 和 -gsplit-dwarf 时 .dwo 文件的存储目录。这是一个实验性功能。 |
| `fprofile-ml-use` | 启用使用预训练的机器学习模型来预测分支执行概率，从而驱动配置文件引导优化（profile-guided optimization）。 |
| `fprofile-sample-generate` | 启用编译器和链接器生成信息并调整硬件配置文件引导优化（Hardware Profile-Guided Optimization，HWPGO）的优化。 |
| `fprofile-sample-use` | 启用编译器和链接器使用 HWPGO 的信息。这是一个实验性功能。 |
| `fp-speculation, Qfp-speculation` | 告知编译器浮点运算的推测（speculation）模式。 |

<!-- ==== PAGE 59 ==== -->

| 选项 | 描述 |
| --- | --- |
| `fshort-enums` | 告知编译器为枚举类型分配所需数量的字节。 |
| `fstack-protector` | 为某些（或所有）例程启用或禁用栈溢出安全检查。 |
| `fstack-security-check` | 确定编译器是否生成检测某些缓冲区溢出的代码。 |
| `fsycl` | 使程序能够编译为 SYCL* 程序，而不是普通的 C++11 程序。 |
| `fsycl-add-default-spec-consts-image` | 启用或禁用为每个使用特化常量（specialization constant）的设备映像生成副本，并用相关 specialization_id 变量中定义的默认值替换该特化常量的所有实例。 |
| `fsycl-allow-device-dependencies` | 确定拆分设备代码时是否允许设备映像之间存在依赖关系。这是一个已弃用的选项，将在未来的版本中移除。替代选项是 fsycl-allow-device-image-dependencies。 |
| `fsycl-allow-device-image-dependencies` | 确定拆分设备代码时是否允许设备映像之间存在依赖关系。 |
| `fsycl-dead-args-optimization` | 启用消除 SYCL 死内核参数。 |
| `fsycl-device-code-split` | 指定 SYCL 设备代码模块程序集。 |
| `fsycl-device-lib` | 为 SYCL 目标启用或禁用某些设备库。 |
| `fsycl-device-obj` | 允许您指定存储在生成的目标文件中的设备代码格式。这是一个实验性选项。 |
| `fsycl-device-only` | 告知编译器生成仅设备二进制文件。 |
| `fsycl-early-optimizations` | 在 SPIR-V 生成之前启用与 LLVM 相关的优化。 |
| `fsycl-enable-function-pointers` | 为 SYCL 内核和设备函数启用函数指针和对虚函数的支持。这是一个实验性功能。 |
| `fsycl-esimd-force-stateless-mem` | 确定编译器是否在目标设备上的 ESIMD 内核中强制无状态内存访问。这是一个实验性功能。 |
| `fsycl-explicit-simd` | 启用或禁用实验性 Explicit SIMD SYCL 扩展。这是一个已弃用的选项，可能会在未来的版本中移除。 |
| `fsycl-force-target` | 强制编译器在从命令行上任何给定对象中提取设备代码时使用指定的目标三元组设备。 |
| `fsycl-fp64-conv-emu` | 告知编译器对仅具有 fp64 转换运算而无 fp64 计算运算的内核使用 fp64 部分仿真。它需要支持 fp64 部分仿真的 Intel GPU。 |
| `fsycl-help` | 使设备编译器后端发出帮助信息。 |
| `fsycl-host-compiler` | 告知编译器使用指定的编译器执行所执行的总体卸载编译的主机编译。 |
| `fsycl-host-compiler-options` | 将选项传递给选项 fsycl-host-compiler 指定的编译器。 |
| `fsycl-id-queries-fit-in-int` | 告知编译器假定 SYCL ID 查询适合 MAX_INT。 |

<!-- ==== PAGE 60 ==== -->

| 选项 | 描述 |
| --- | --- |
| `fsycl-instrument-device-code` | 为 VTune™ 启用或禁用仪器和跟踪技术（Instrumentation and Tracing Technology，ITT）设备库的链接。 |
| `fsycl-link` | 告知编译器执行设备二进制文件的部分链接。 |
| `fsycl-max-parallel-link-jobs` | 告知编译器可以同时启动最多指定数量的进程来执行链接 SYCL 应用程序所需的操作。这是一个实验性功能。 |
| `fsycl-optimize-non-user-code` | 告知编译器优化 SYCL 框架实用函数，并使内核代码保持未优化状态以便进一步调试。 |
| `fsycl-pstl-offload` | 启用将 C++ 标准并行算法卸载到 SYCL 设备。 |
| `fsycl-rdc` | 确定编译器是否在 SYCL 卸载目标编译期间生成可重定位设备代码。 |
| `fsycl-remove-unused-external-funcs` | 确定在编译 SYCL 设备代码期间是否移除未使用的 SYCL_EXTERNAL 函数。 |
| `fsycl-targets` | 告知编译器为指定的设备目标生成代码。 |
| `fsycl-unnamed-lambda` | 启用未命名 SYCL lambda 内核。 |
| `fsycl-use-bitcode` | 告知编译器以 LLVM 中间表示（Intermediate Representation，IR）bitcode 格式将设备代码生成到 fat objects 中。 |
| `fsyntax-only, Zs` | 告知编译器仅检查语法是否正确。 |
| `fsystem-debug` | 启用或禁用系统头文件中声明的调试信息的生成。 |
| `ftarget-compile-fast` | 告知编译器执行较不积极的优化以减少编译时间，代价是生成较不理想的目标代码。这是一个实验性功能。 |
| `ftarget-export-symbols` | 在生成的目标库中公开导出的符号，以允许其他模块可见。 |
| `ftarget-register-alloc-mode` | 为受支持的目标后端指定特定硬件的寄存器分配模式。 |
| `ftz, Qftz` | 将非正规（denormal）结果刷新为零。 |
| `funsigned-char, J` | 将默认字符类型设置为无符号。 |
| `fuse-ld` | 告知编译器使用不同的链接器，而不是默认链接器（Linux 上为 ld，Windows 上为 link）。 |
| `fvec-allow-scalar-stores, Qvec-allow-scalar-stores` | 确保显式 SIMD 循环的向量化。 |
| `fvec-non-loop-argument-load, Qvec-non-loop-argument-load` | 确定非循环向量化器是否组合加载以进行优化。 |
| `fvec-peel-loops, Qvec-peel-loops` | 启用剥离循环向量化。 |
| `fvec-remainder-loops, Qvec-remainder-loops` | 启用余数循环向量化。 |
| `fvec-with-mask, Qvec-with-mask` | 启用带掩码的短行程计数循环的向量化。 |

<!-- ==== PAGE 61 ==== -->

| 选项 | 描述 |
| --- | --- |
| `fverbose-asm` | 生成带有编译器注释（包括选项和版本信息）的汇编清单。 |
| `fvisibility` | 指定全局符号的默认可见性，或声明、函数或变量中符号的可见性。 |
| `fzero-initialized-in-bss, Qzero-initialized-in-bss` | 确定编译器是否将显式初始化为零的任何变量放在 DATA 段中。 |
| `g` | 告知编译器在目标文件中生成一定级别的调试信息。 |
| `GA` | 启用对某些线程局部存储（thread-local storage，TLS）变量的更快访问。 |
| `gcc-toolchain` | 允许您指定基础工具链的位置。 |
| `Gd` | 使 __cdecl 成为默认调用约定。 |
| `gdwarf` | 允许您在生成调试信息时指定 DWARF 版本格式。 |
| `GF` | 启用只读字符串池优化。 |
| `GR` | 启用或禁用 C++ 运行时类型信息（RTTI）。 |
| `grecord-gcc-switches` | 使调用编译器时使用的命令行选项附加到 DWARF 调试信息中的 DW_AT_producer 属性。 |
| `GS` | 确定编译器是否生成检测某些缓冲区溢出的代码。 |
| `Gs` | 允许您控制调用或不调用栈检查例程的阈值。 |
| `gsplit-dwarf` | 创建包含 DWARF 调试信息的单独目标文件。 |
| `guard` | 启用控制流保护机制。 |
| `Gv` | 告知编译器在传递向量类型参数时使用向量调用约定（__vectorcall）。 |
| `H, QH` | 告知编译器显示包含文件顺序并继续编译。 |
| `help` | 按字母顺序显示受支持的编译器选项列表。 |
| `I` | 指定用于搜索包含文件的附加目录。 |
| `idirafter` | 将目录添加到第二个包含文件搜索路径。 |
| `imacros` | 允许指定一个头文件，该头文件包含在翻译单元中其他头文件之前。 |
| `inline-forceinline, Qinline-forceinline` | 告知编译器将内联例程视为 forceinline。 |
| `ipo, Qipo` | 启用文件之间的过程间优化。 |
| `ipp-link, Qipp-link` | 控制编译器是链接到静态还是动态的多线程 Intel® 集成性能基元（Integrated Performance Primitives，Intel® IPP）运行时库。 |
| `iprefix` | 允许您指示引用包含头文件的目录的前缀。 |

<!-- ==== PAGE 62 ==== -->

| 选项 | 描述 |
| --- | --- |
| `iquote` | 将目录添加到包含文件搜索路径的前面，用于以引号（而非尖括号）包含的文件。 |
| `isystem` | 指定要添加到系统包含路径开头的目录。 |
| `iwithprefix` | 将目录追加到 -iprefix 传递的前缀中，并将其放在包含目录末尾的包含搜索路径上。 |
| `iwithprefixbefore` | 与 -iwithprefix 类似，只是包含目录与 -I 命令行包含目录放在相同位置。 |
| `l` | 告知链接器在链接时搜索指定库。 |
| `L` | 告知链接器在搜索标准目录之前先在指定目录中搜索库。 |
| `LD` | 指定程序应作为动态链接（DLL）库链接。 |
| `link` | 在编译时将用户指定的选项直接传递给链接器。 |
| `m` | 告知编译器它可能针对哪些功能，包括它可能生成的指令集架构（ISA）。 |
| `M, QM` | 告知编译器为每个源文件生成 makefile 依赖行。 |
| `m64, Qm64` | 告知编译器为特定架构生成代码。这是一个已弃用的旧选项，将在未来的版本中移除。 |
| `m80387` | 指定编译器是否可以使用 x87 指令。 |
| `march` | 告知编译器为支持某些功能的处理器生成代码。 |
| `masm` | 告知编译器使用所选方言生成汇编器输出文件。 |
| `mauto-arch, Qauto-arch` | 告知编译器在存在性能优势时为 x86 架构处理器生成多个特定于功能的自动分派代码路径。 |
| `mbranches-within-32B-boundaries, Qbranches-within-32B-boundaries` | 告知编译器将分支和融合分支在 32 字节边界上对齐以获得更好的性能。 |
| `mcmodel` | 告知编译器使用特定的内存模型来生成代码和存储数据。 |
| `MD` | 告知链接器在多线程动态链接运行时库中搜索未解析的引用。 |
| `MD, QMD` | 预处理并编译，生成以 .d 扩展名结尾的包含依赖信息的输出文件。 |
| `MF, QMF` | 告知编译器在文件中生成 makefile 依赖信息。 |
| `MG, QMG` | 告知编译器为每个源文件生成 makefile 依赖行。 |
| `mintrinsic-promote, Qintrinsic-promote` | 启用包含需要特定 CPU 功能的内建函数调用的函数，使其目标架构自动提升以允许所需功能。 |

<!-- ==== PAGE 63 ==== -->

| 选项 | 描述 |
| --- | --- |
| `MM, QMM` | 告知编译器为每个源文件生成 makefile 依赖行。 |
| `MMD, QMMD` | 告知编译器生成包含依赖信息的输出文件。 |
| `mno-gather, Qgather-` | 禁用自动向量化中 gather 指令的生成。 |
| `mno-scatter, Qscatter-` | 禁用自动向量化中 scatter 指令的生成。 |
| `momit-leaf-frame-pointer` | 确定在叶函数中省略还是保留帧指针。 |
| `MP` | 创建多个进程，可用于同时编译大量源文件。 |
| `MQ, QMQ` | 更改依赖生成的默认目标规则。 |
| `MT` | 告知链接器在多线程静态运行时库中搜索未解析的引用。 |
| `MT, QMT` | 更改依赖生成的默认目标规则。 |
| `mtune, tune` | 为特定处理器执行优化，但不会导致使用扩展指令集（与 -march 不同）。 |
| `nodefaultlibs` | 防止编译器在链接时使用标准库。 |
| `no-intel-lib, Qno-intel-lib` | 禁用对指定 Intel® 库或所有 Intel® 库的链接。 |
| `nolib-inline` | 禁用标准库或内建函数的内联展开。 |
| `nolibsycl` | 禁用 SYCL 运行时库的链接。 |
| `nologo` | 告知编译器不显示编译器版本信息。 |
| `nostartfiles` | 防止编译器在链接时使用标准启动文件。 |
| `nostdinc++` | 不在 C++ 的标准目录中搜索头文件，但搜索其他标准目录。 |
| `nostdlib` | 防止编译器在链接时使用标准库和启动文件。 |
| `O` | 为应用程序指定代码优化。 |
| `o` | 指定输出文件的名称。 |
| `Od` | 禁用所有优化。 |
| `Ofast` | 设置某些积极选项以提高应用程序的速度。 |
| `Os` | 启用不增加代码大小的优化；它产生的代码大小比 O2 更小。 |
| `Ot` | 启用所有速度优化。 |
| `Ox` | 启用最大优化。 |
| `P` | 告知编译器停止编译过程并将结果写入文件。 |
| `pc, Qpc` | 启用对浮点尾数（significand）精度的控制。 |
| `pie` | 确定编译器是否生成将链接到可执行文件中的位置无关代码。 |

<!-- ==== PAGE 64 ==== -->

| 选项 | 描述 |
| --- | --- |
| `pthread` | 告知编译器使用 pthreads 库来实现多线程支持。 |
| `qactypes, Qactypes` | 告知编译器将 Algorithmic C（AC）数据类型文件夹包含在头文件搜索中，并在 CPU 编译时链接 AC 数据类型库。 |
| `qdaal, Qdaal` | 告知编译器链接 Intel® oneAPI 数据分析库（Data Analytics Library，oneDAL）中的某些库。 |
| `qipp, Qipp` | 告知编译器链接部分或全部 Intel® 集成性能基元（Intel® IPP）库。 |
| `Qlong-double` | 更改 long double 数据类型的默认大小。 |
| `qmkl, Qmkl` | 告知编译器链接 Intel® oneAPI 数学内核库（Math Kernel Library，oneMKL）中的某些库。在 Windows 系统上，您必须在编译时指定此选项。 |
| `qmkl-ilp64, Qmkl-ilp64` | 告知编译器链接 Intel® oneAPI 数学内核库（oneMKL）的 ILP64 特定版本。在 Windows 系统上，您必须在编译时指定此选项。 |
| `qmkl-sycl-impl, Qmkl-sycl-impl` | 允许您链接到一个或多个特定的 Intel® oneAPI 数学内核库（oneMKL）SYCL 库。 |
| `qopenmp, Qopenmp` | 启用对 OpenMP 功能（如 parallel、simd 和 offloading 指令）的识别，并告知并行化器根据 OpenMP 指令生成多线程代码。这是编译器选项 -fiopenmp（和 /Qiopenmp）的替代名称。 |
| `qopenmp-link` | 控制编译器是链接到静态还是动态的 OpenMP 运行时库。 |
| `qopenmp-simd, Qopenmp-simd` | 启用或禁用 OpenMP SIMD 编译。 |
| `qopenmp-stubs, Qopenmp-stubs` | 启用 OpenMP 程序在顺序模式下的编译。 |
| `Qoption` | 将选项传递给指定工具。 |
| `qopt-assume-no-loop-carried-dep, Qopt-assume-no-loop-carried-dep` | 允许您为循环设置性能调优级别。 |
| `qopt-dword-index-for-array-of-structs, Qopt-dword-index-for-array-of-structs` | 允许编译器使用 dword 索引来访问不超过指定字节数的结构体数组的元素。 |
| `qopt-dynamic-align, Qopt-dynamic-align` | 启用或禁用动态数据对齐优化。 |
| `qopt-for-throughput, Qopt-for-throughput` | 根据程序将在单任务还是多任务模式下运行，确定编译器如何为吞吐量进行优化。 |
| `qopt-mem-layout-trans, Qopt-mem-layout-trans` | 控制编译器执行的内存布局变换级别。 |
| `qopt-multiple-gather-scatter-by-shuffles, Qopt-multiple-gather-scatter-by-shuffles` | 启用或禁用多个相邻 gather/scatter 类型向量内存引用的优化。 |
| `qopt-prefetch, Qopt-prefetch` | 启用或禁用预取插入优化。 |

<!-- ==== PAGE 65 ==== -->

| 选项 | 描述 |
| --- | --- |
| `qopt-prefetch-distance, Qopt-prefetch-distance` | 指定循环内编译器生成的预取的预取距离。 |
| `qopt-prefetch-loads-only, Qopt-prefetch-loads-only` | 指定编译器只应为循环内的加载预取，并忽略存储（如果有）。 |
| `qopt-report, Qopt-report` | 启用生成包含优化变换信息的 YAML 文件。 |
| `qopt-report-file, Qopt-report-file` | 指定生成的优化报告的输出是进入文件、stderr 还是 stdout。 |
| `qopt-report-names, Qopt-report-names` | 指定优化报告中应出现 mangled 还是 unmangled 名称。 |
| `qopt-report-phase, Qopt-report-phase` | 指定生成优化报告的一个或多个优化器阶段。 |
| `qopt-report-stdout, Qopt-report-stdout` | 指定生成的报告应输出到 stdout。 |
| `qopt-streaming-stores, Qopt-streaming-stores` | 启用生成流式存储以进行优化。 |
| `qopt-zmm-usage, Qopt-zmm-usage` | 定义 zmm 寄存器使用级别。 |
| `qtbb, Qtbb` | 告知编译器链接 Intel® oneAPI 线程构建块（Threading Building Blocks，oneTBB）库。 |
| `qunknown-option-as-warning` | 告知编译器将 Linux 上未知的编译器选项视为警告而不是错误。 |
| `regcall, Qregcall` | 告知编译器对未直接指定调用约定的函数使用 __regcall 调用约定。 |
| `S` | 使编译器仅编译为汇编文件而不链接。 |
| `save-temps, Qsave-temps` | 告知编译器保存编译期间创建的中间文件。 |
| `shared` | 告知编译器生成动态共享对象而不是可执行文件。 |
| `shared-intel` | 使 Intel 提供的库以动态方式链接。 |
| `shared-libgcc` | 以动态方式链接 GNU libgcc 库。 |
| `showIncludes` | 告知编译器显示包含文件的列表。 |
| `sox` | 告知编译器在可执行文件中保存编译选项。 |
| `static` | 防止与共享库链接。 |
| `static-intel` | 使 Intel 提供的库以静态方式链接。 |
| `static-libgcc` | 以静态方式链接 GNU libgcc 库。 |
| `static-libstdc++` | 以静态方式链接 GNU libstdc++ 库。 |
| `std, Qstd` | 告知编译器遵守特定的语言标准。 |
| `strict-ansi` | 告知编译器实现严格的 ANSI 一致性方言。 |
| `sysroot` | 指定头文件和库所在位置的根目录。 |
| `T` | 告知链接器从文件读取链接命令。 |

<!-- ==== PAGE 66 ==== -->

| 选项 | 描述 |
| --- | --- |
| `TC` | 告知编译器将所有源文件或无法识别的文件类型作为 C 源文件处理。 |
| `Tc` | 告知编译器将文件作为 C 源文件处理。 |
| `TP` | 告知编译器将所有源文件或无法识别的文件类型作为 C++ 源文件处理。这是一个已弃用的选项，可能会在未来的版本中移除。 |
| `Tp` | 告知编译器将文件作为 C++ 源文件处理。 |
| `U` | 取消指定宏当前生效的任何定义。 |
| `u`（Linux） | 告知编译器指定符号未定义。 |
| `undef` | 禁用所有预定义宏。 |
| `unroll, Qunroll` | 告知编译器循环展开的最大次数。 |
| `use-intel-optimized-headers, Quse-intel-optimized-headers` | 确定是否将性能头文件目录添加到包含路径搜索列表。 |
| `use-msasm` | 允许在 C 或 C++ 文件中使用程序集代码块和整个汇编函数。 |
| `v` | 指定应显示并执行驱动程序工具命令。 |
| `vd` | 启用或抑制 C++ 对象中隐藏的 vtordisp 成员。 |
| `vec, Qvec` | 启用或禁用向量化。 |
| `vec-threshold, Qvec-threshold` | 为循环的向量化设置阈值。 |
| `vecabi, Qvecabi` | 确定编译器用于创建或调用向量函数的向量函数应用二进制接口（ABI）。 |
| `version` | 告知编译器显示 GCC 风格的版本信息。 |
| `vmg` | 选择编译器用于指向成员指针的通用表示。 |
| `vmv` | 启用指向任何继承类型的成员的指针。 |
| `w` | 禁用所有警告消息。 |
| `W` | 指定编译器生成的诊断消息级别。 |
| `Wa` | 将选项传递给汇编器处理。 |
| `Wabi` | 确定如果生成的代码不符合 C++ ABI，是否发出警告。 |
| `Wall` | 启用警告和错误诊断。 |
| `Wcheck-unicode-security` | 确定编译器是否对源代码执行 Unicode 漏洞检查。 |
| `Wcomment` | 确定当 /* 出现在 /* */ 注释中间时是否发出警告。 |
| `Wdeprecated` | 确定是否为已弃用的 C++ 头文件发出警告。 |
| `Werror, WX` | 将所有警告更改为错误。 |

<!-- ==== PAGE 67 ==== -->

| 选项 | 描述 |
| --- | --- |
| `Werror-all` | 使所有警告和当前启用的备注作为错误报告。 |
| `Wextra-tokens` | 确定是否就预处理器指令末尾的多余标记发出警告。 |
| `Wformat` | 确定是否对 printf、scanf 等调用启用参数检查。 |
| `Wformat-security` | 确定当格式函数的使用可能导致安全问题时，编译器是否发出警告。 |
| `Wl` | 将选项传递给链接器处理。 |
| `Wmain` | 确定如果 main 的返回类型不符合预期，是否发出警告。 |
| `Wmissing-declarations` | 确定是否对没有事先声明的全局函数和变量发出警告。 |
| `Wmissing-prototypes` | 确定是否对缺少原型发出警告。 |
| `Wno-sycl-strict` | 禁用强制严格 SYCL 语言兼容性的警告。 |
| `Wp` | 将选项传递给预处理器。 |
| `Wpointer-arith` | 确定是否对有问题的指针算术发出警告。 |
| `Wreorder` | 告知编译器在成员初始化器的顺序与必须执行的顺序不匹配时发出警告。 |
| `Wreturn-type` | 确定在函数未声明返回类型、返回 void 的函数定义包含带表达式的 return 语句、或到达返回非 void 的函数的结束花括号时，是否发出警告。 |
| `Wshadow` | 确定当变量声明隐藏先前声明时是否发出警告。 |
| `Wsign-compare` | 确定当有符号值与无符号值之间的比较在将有符号值转换为无符号值时可能产生不正确结果时，是否发出警告。 |
| `Wstrict-aliasing` | 确定是否对可能违反优化器严格别名规则（strict aliasing rules）的代码发出警告。 |
| `Wstrict-prototypes` | 确定是否对未指定参数类型而声明或定义的函数发出警告。 |
| `Wtrigraphs` | 确定如果遇到任何可能改变程序含义的三字符组（trigraphs），是否发出警告。 |
| `Wuninitialized` | 确定如果变量在初始化之前被使用，是否发出警告。 |
| `Wunknown-pragmas` | 确定如果使用了未知的 #pragma 指令，是否发出警告。 |
| `Wunused-function` | 确定如果声明的函数未被使用，是否发出警告。 |
| `Wunused-variable` | 确定如果局部或非恒定静态变量在声明后未被使用，是否发出警告。 |

<!-- ==== PAGE 68 ==== -->

| 选项 | 描述 |
| --- | --- |
| `Wwrite-strings` | 如果 const char * 转换为（非 const）char *，则发出诊断消息。 |
| `X` | 从包含文件搜索路径中移除标准目录。 |
| `x`（类型选项） | 在 -x type 之后找到的所有源文件将被识别为特定类型。 |
| `x, Qx` | 告知编译器它可能针对哪些处理器功能，包括它可能生成的指令集和优化。 |
| `xHost, QxHost` | 告知编译器为编译主机处理器上可用的最高指令集生成指令。 |
| `Xlinker` | 将链接器选项直接传递给链接器。 |
| `Xopenmp-target` | 启用将选项传递给 OpenMP 目标的设备编译工具链中的指定工具。 |
| `Xs` | 将选项传递给后端工具。 |
| `Xsycl-target` | 启用将选项传递给 SYCL 目标的设备编译工具链中的指定工具。 |
| `Y-` | 告知编译器忽略所有其他预编译头文件。 |
| `Yc` | 告知编译器创建预编译头文件。 |
| `Yu` | 告知编译器使用预编译头文件。 |
| `Zc` | 允许您为某些语言功能指定 ANSI C 标准一致性。 |
| `Zg` | 告知编译器生成函数原型。这是一个已弃用的选项，可能会在未来的版本中移除。 |
| `Zi, Z7, ZI` | 告知编译器在目标（.obj）文件或项目数据库（PDB）文件中生成完整的调试信息。 |
| `Zl` | 使库名称从目标文件中省略。 |
| `Zp` | 指定结构在字节边界上的对齐。 |

## 编译器选项的通用规则

本节描述编译器选项的通用规则，并包含有关我们在描述中如何引用编译器选项名称的信息。

- 编译器选项可能区分大小写，并且可能因大小写不同而有不同含义。例如，选项 c 阻止链接，但选项 C 在预处理的源代码输出中放置注释。
- 命令行上指定的选项适用于命令行上指定的所有文件。
- 选项可以以文件名、字符串、字母或数字的形式接受参数。如果字符串包含空格，则字符串必须用引号括起来。
- 编译器选项可以按任意顺序出现。
- 除非您指定某些选项，否则命令行将同时编译和链接您指定的文件。
- 您可以缩写某些选项名称，输入尽可能多的字符以唯一标识该选项。
- 某些选项在选项名称后接受一个或多个关键字参数。例如，架构选项 x 选项接受多个关键字。
- 要指定多个关键字，您通常需要多次指定该选项。
- 要禁用选项，请指定该选项的否定形式（如果存在）。
- 如果命令行上同时存在选项的启用和禁用版本，则命令行上最后出现的选项优先。
- 编译器选项在整个编译过程中保持有效，除非被编译器 #pragma 覆盖。
- Linux：您不能使用单个破折号组合选项。例如，此形式不正确：-Ec；此形式正确：-E -c
- Windows：您不能使用单个斜杠组合选项。例如，此形式不正确：/Ec；此形式正确：/E /c

<!-- ==== PAGE 69 ==== -->

- 命令行上所有编译器选项都必须位于 /link 选项（如果有）之前。
- 编译器选项在整个编译过程中保持有效，除非被编译器 #pragma 覆盖。
- 您有时可以使用逗号分隔关键字。例如，以下内容有效：

```text
ifx /warn:usage,declarations test.f90
```

- 您可以通过在命令行上最后指定选项 /Od 来禁用一个或多个优化选项。

> 注意：/Od 选项属于互斥选项组的一部分，该组包括 /Od、/O1、/O2、/O3 和 /Ox。命令行上最后指定的这些选项中的任何一个都将覆盖该组中以前的选项。

## 我们在描述中如何引用编译器选项名

在文档中，差异很大的编译器选项名会完整拼写。但是，许多编译器选项名除初始字符外非常相似。对于这些选项，我们在描述中引用其名称时使用以下简写：

- **无初始 – 或 /** — 此简写用于 Linux 和 Windows 上除初始字符外相同的选项名。例如，Fa 表示：
  - Linux：`-Fa`
  - Windows：`/Fa`
- **[Q]option-name** — 此简写用于仅因 Windows 形式以 Q 开头而不同的选项名。例如，[Q]ipo 表示：
  - Linux：`-ipo`
  - Windows：`/Qipo`
- **[q or Q]option-name** — 此简写用于仅因 Linux 形式以 q 开头、Windows 形式以 Q 开头而不同的选项名。例如，[q or Q]opt-report 表示：
  - Linux：`-qopt-report`
  - Windows：`/Qopt-report`

<!-- ==== PAGE 70 ==== -->

## 编译器选项描述中包含的内容

本节包含有关选项描述中内容的详细信息。

以下各节包括所有当前编译器选项的单独描述。选项描述按功能类别排列。在每个类别中，选项名称按字母顺序列出。

每个选项描述包含以下信息：

- 选项的主要名称和选项的简短描述。
- **语法：** 本节显示 Linux 系统上的语法和 Windows 系统上的语法。如果该选项在特定操作系统上无效，则指定 None（无）。
- **参数：** 本节显示与选项相关的任何参数。如果选项没有参数，则指定 None（无）。
- **默认值：** 本节显示选项的默认设置。
- **描述：** 本节显示选项的完整描述。它还可能包括任何适用参数的更多信息。
- **IDE 等效项：** 本节显示与 Linux 和 Windows 系统上的 Intel® 集成开发环境（Intel® IDE）属性页相关的信息。它显示选项出现在哪个属性页上，以及它在哪个类别下列出。Windows IDE 是 Microsoft Visual Studio .NET。如果选项没有 IDE 等效项，则指定 None（无）。
- **备用选项（不适用于 SYCL）：** 本节列出所描述选项的任何同义词。如果没有备用选项名称，则显示 None（无）。某些备用选项名称已弃用，可能会在未来的版本中移除。许多选项有较旧的拼写，其中下划线（"_"）而不是连字符（"-"）连接主选项名称。较旧的拼写是有效的备用选项名称。

某些选项描述还可能包含以下内容：

- **示例（或示例）：** 本节显示一个或多个演示该选项的示例。
- **另请参阅：** 本节显示可以在哪里获得有关该选项的更多信息，或显示相关选项。

## 优化选项

本节包含与优化相关的编译器选项的描述。它们按字母顺序列出。

### fast

在整个程序中最大化速度。

**语法：**

```text
Linux OS:
-fast

Windows OS:
/fast
```

**参数：** 无

**默认值：** OFF — 未启用最大化速度的优化。

**说明：**

此选项在整个程序中最大化速度。

Linux：它设置以下选项：-ipo、-O3、-static、-fp-model fast

<!-- ==== PAGE 71 ==== -->

Windows：它设置以下选项：/O3、/Qipo、/fp:fast

> 注意：选项 fast 设置了一些可能不适用于所有应用程序的积极优化。生成的可执行文件可能无法在与编译处理器类型不同的处理器上运行。您应确保了解选项 fast 启用的各个优化选项。

> 注意：此选项仅适用于主机编译。启用卸载（offload）时，它不会影响特定于设备的编译。

**产品与性能信息**

性能因用途、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

修订通知 #20201201

**IDE 等效项：** 无

**替代选项：** 无

**另请参阅：**
- fp-model, fp compiler option
- xHost, QxHost compiler option
- x, Qx compiler option

---

### fbuiltin, Oi

启用或禁用内建函数（intrinsics）的内联展开。

**语法：**

```text
Linux OS:
-fbuiltin[-name]
-fno-builtin[-name]
```

<!-- ==== PAGE 72 ==== -->

```text
Windows OS:
/Oi[-]
/Qno-builtin-name
```

**参数：** `name` 是一个或多个内建函数的列表。如果有多个内建函数，它们必须用逗号分隔。

**默认值：** ON — 启用内建函数的内联展开。

**说明：**

此选项启用或禁用一个或多个内建函数的内联展开。

如果指定 -fno-builtin-name 或 /Qno-builtin-name，则对指定名称的函数禁用内联展开。如果未指定 name，则 -fno-builtin 或 /Oi- 对所有内建函数禁用内联展开。

有关受 -fbuiltin 影响的内建函数列表，请在相应的 gcc* 文档中搜索 "built-in functions"。

有关受 /Oi 影响的内建函数列表，请在相应的 Microsoft* Visual C/C++* 文档中搜索 "/Oi"。

**IDE 等效项：**
- Windows：Visual Studio: Optimization > Enable Intrinsic Functions (/Oi)
- Linux：Eclipse: None

**替代选项：** 无

---

### foptimize-sibling-calls

确定编译器是否优化尾部递归调用。

**语法：**

```text
Linux OS:
-foptimize-sibling-calls
-fno-optimize-sibling-calls

Windows OS:
None
```

**参数：** 无

**默认值：** -foptimize-sibling-calls — 编译器优化尾部递归调用。

<!-- ==== PAGE 73 ==== -->

**说明：**

此选项确定编译器是否优化尾部递归调用。它启用将尾递归转换为循环。

如果您不想优化尾部递归调用，请指定 -fno-optimize-sibling-calls。

尾递归是递归的一种特殊形式，不使用栈空间。在尾递归中，递归调用被转换为 GOTO 语句，该语句返回到函数开头。在这种情况下，递归调用的返回值仅用于返回。它不在另一个表达式中使用。递归函数被转换为循环，这防止了所用栈空间的修改。

**IDE 等效项：** 无

**替代选项：** 无

---

### GF

启用只读字符串池优化。

**语法：**

```text
Linux OS:
None

Windows OS:
/GF

Windows OS:
/GF-
```

**参数：** 无

**默认值：** OFF — 启用读写字符串池优化。

**说明：**

此选项启用只读字符串池优化。

**IDE 等效项：**
- Windows：Visual Studio: Code Generation > Enable String Pooling
- Linux：Eclipse: None

**替代选项：** 无
