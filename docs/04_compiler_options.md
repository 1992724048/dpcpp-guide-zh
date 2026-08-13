<!-- ==== PAGE 52 ==== -->


编译器选项（Compiler Options）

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
<!-- ==== PAGE 185 ==== -->

### fsycl-fp64-conv-emu

*告知编译器，对仅包含 fp64 转换运算且不含 fp64 计算运算的内核使用 fp64 部分模拟。它要求 Intel GPU 支持 fp64 部分模拟。*

#### 语法

Linux：

```
-fsycl-fp64-conv-emu
```

Windows：

```
-fsycl-fp64-conv-emu
```

#### 参数

无

#### 默认

OFF

如果未指定此选项，编译器将不会尝试对任何 fp64 转换运算使用 fp64 部分模拟。

#### 说明

此选项告知编译器，对仅包含 fp64 转换运算且不含 fp64 计算运算的内核使用 fp64 部分模拟。它要求 Intel GPU 支持 fp64 部分模拟。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了在 Linux* 上使用此选项的方法：

```
icpx -g -fsycl -fsycl-fp64-conv-emu test.cpp
```

<!-- ==== PAGE 186 ==== -->

### fsycl-help

*使设备编译器后端（backend）发出帮助信息。*

#### 语法

Linux：

```
-fsycl-help[=arg]
```

Windows：

```
-fsycl-help[=arg]
```

#### 参数

**arg**

可以是 x86_64、gen 或 all 之一。选项 -fsycl-help=all 输出 x86_64 和 gen 的帮助信息。

指定 all 与不带参数指定 fsycl-help 相同。

#### 默认

OFF

设备编译器后端不发出任何帮助信息。

#### 说明

此选项使设备编译器后端发出帮助信息。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 187 ==== -->

### fsycl-host-compiler

*告知编译器，在所执行的整个卸载编译过程中，使用指定编译器进行主机编译（host compilation）。*

#### 语法

Linux：

```
-fsycl-host-compiler=arg
```

Windows：

```
-fsycl-host-compiler=arg
```

#### 参数

**arg**

是作为编译主机的编译器。它可以是编译器的名称，也可以是编译器的特定路径。

#### 默认

OFF

主机编译将由 Intel® DPC++ Compiler 执行。

#### 说明

此选项告知编译器，在所执行的整个卸载编译过程中，使用指定编译器进行主机编译。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

请考虑以下示例：

```
-fsycl-host-compiler=g++              // the compiler looks for g++ in the PATH
-fsycl-host-compiler=/usr/bin/g++     // the compiler looks for g++ in the explicit path
```

#### 另请参阅

- `fsycl` 编译器选项
- `fsycl-host-compiler-options` 编译器选项
- `Zc` 编译器选项

### fsycl-host-compiler-options

*将选项传递给由 fsycl-host-compiler 选项指定的编译器。*

#### 语法

Linux：

```
-fsycl-host-compiler-options="opts"
```

Windows：

```
-fsycl-host-compiler-options="opts"
```

#### 参数

**opts**

是要传递的一组兼容编译器选项字符串。该字符串必须用引号括起来。

如果有多个编译器选项，每个选项名称之间必须有一个空格。

#### 默认

OFF

不向 -fsycl-host-compiler 指定的编译器传递任何选项。

**注意：** 如果指定 -fsycl-host-compiler=cl，则主机编译将由 Microsoft* __cplusplus 预处理器宏执行，该宏取决于 /Qstd（或 MSVC 兼容选项 /std）选项的设置。在这种情况下，默认值为 /Zc:__cplusplus。要覆盖此默认值，请指定 /fsycl-host-compiler-options=/Zc:cplusplus- 选项。有关宏 /Zc:__cplusplus 的更多信息，请参阅 Microsoft 文档。

#### 说明

此选项告知编译器，将选项传递给由 fsycl-host-compiler 选项指定的编译器。这些选项必须与 fsycl-host-compiler 指定的编译器兼容。

**注意：** 指定任何类型的阶段限制选项（phase limiting option，例如 -c、-E 或 -S）都可能干扰主机编译期间预期的输出集。这可能导致未定义行为。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `fsycl-host-compiler` 编译器选项

<!-- ==== PAGE 188 ==== -->


### fsycl-id-queries-fit-in-int

*告知编译器，假定 SYCL ID 查询（query）结果适合 MAX_INT 范围。*

#### 语法

Linux：

```
-fsycl-id-queries-fit-in-int
-fno-sycl-id-queries-fit-in-int
```

Windows：

```
-fsycl-id-queries-fit-in-int
-fno-sycl-id-queries-fit-in-int
```

#### 参数

无

#### 默认

ON

编译器假定 SYCL ID 查询结果适合 MAX_INT 范围。

#### 说明

此选项告知编译器，假定 SYCL ID 查询结果适合 MAX_INT 范围。它假定以下值适合 MAX_INT 范围：

- `id` 类的 `get()` 成员函数和 `operator[]`
- `item` 类的 `get_id()` 成员函数和 `operator[]`
- `nd_item` 类的 `get_global_id()`/`get_global_linear_id()` 成员函数

有关这些值的更多信息，请参阅 Khronos* Group SYCL* 1.2.1 规范。

如果需要使用更多的工作项（work item），请使用此选项的 OFF 设置，即 -fno-sycl-id-queries-fit-in-int。

**警告：** 当工作项数量较多时，应仔细评估是否应使用 OFF 设置。在这种情况下，截断为 int 数据类型通常是错误的。如果值适合 MAX_INT 范围却使用了 OFF 设置，可能导致意外的性能问题。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 189 ==== -->

### fsycl-instrument-device-code

*启用或禁用用于 VTune™ 的插桩与跟踪技术（Instrumentation and Tracing Technology，ITT）设备库的链接。*

#### 语法

Linux：

```
-fsycl-instrument-device-code
-fno-sycl-instrument-device-code
<!-- ==== PAGE 190 ==== -->

```

Windows：

```
-fsycl-instrument-device-code
-fno-sycl-instrument-device-code
```

#### 参数

无

#### 默认

ON

启用插桩与跟踪技术（ITT）所需的设备库。

#### 说明

此选项启用或禁用用于 VTune™ 的插桩与跟踪技术（ITT）设备库的链接。这提供了注释（annotation），用于拦截由即时（Just in Time，JIT）编译生成的内核中的各种事件。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。如果指定 -fno-sycl-instrument-device-code，则不会链接插桩与跟踪技术（ITT）设备库。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

### fsycl-link

*告知编译器执行设备二进制文件（device binary）的部分链接（partial link）。*

#### 语法

Linux：

```
-fsycl-link
```

Windows：

```
-fsycl-link
```

#### 参数

无

#### 默认

OFF

不执行设备二进制文件的部分链接。

#### 说明

此选项告知编译器执行设备二进制文件的部分链接。

此部分链接随后由卸载包装器（offload wrapper）包装，使设备二进制文件可以由主机编译器或链接器链接。

当仅与 -fsycl（-fsycl -fsycl-link）一起使用时，驱动程序将生成可进行主机链接的设备对象（host linkable device object）。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：Linker > General > Generate partially linked device object to be used with the host link

Eclipse

Eclipse：Linker > General > Generate partially linked device object to be used with the host link

#### 替代选项

无

<!-- ==== PAGE 191 ==== -->

### fsycl-max-parallel-link-jobs

*告知编译器，可以同时派生（spawn）最多指定数量的进程，以执行链接 SYCL 应用程序所需的操作。这是一个实验性功能。*

#### 语法

Linux：

```
-fsycl-max-parallel-link-jobs=n
```

Windows：

```
-fsycl-max-parallel-link-jobs=n
```

#### 参数

**n**

是要派生的进程数量。

<!-- ==== PAGE 192 ==== -->

#### 默认

-fsycl-max-parallel-link-jobs=1

同时派生一个进程，执行链接 SYCL 应用程序所需的操作。

#### 说明

此选项告知编译器，可以同时派生最多指定数量的进程，以执行链接 SYCL 应用程序所需的操作。这是一个实验性功能。

使用此选项时，请注意以下限制：

- 如果指定了诸如 c 或 E 之类的编译器选项，此选项无效。
- 当通过 -fsycl-device-code-split=off 选项关闭设备代码拆分（device code split）时，此选项不生效。
- -fsycl-max-parallel-link-jobs 派生的进程数量不会超过应用程序产生的设备代码模块数量。

  例如，如果应用程序包含 m 个内核（kernel），请求了 per_kernel 设备代码拆分，并且 -fsycl-max-parallel-link-jobs 请求 n > m 个进程，则派生的最大进程数为 m。

- 不保证 n 个进程始终处于活动状态。

  例如，当前实现不保证附加进程在完成对当前设备代码模块的操作后，会立即重新分配到下一个设备代码模块。

- 不保证派生设备链接进程可以与构建系统级的并行化安全地组合。

每当为设备代码链接指定大量要派生的进程时，需要注意 RAM 使用量增加、过度订阅（oversubscription）风险等问题，这些问题可能导致性能问题，甚至可能引发编译问题。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了在 Linux* 上使用此选项的方法：

```
icx -fsycl -fsycl-max-parallel-link-jobs=4 a.cpp b.cpp c.cpp d.cpp -o a.out
icx -fsycl -fsycl-max-parallel-link-jobs=8 a.o b.o c.o d.so e.a -o b.out
```

#### 另请参阅

- `fsycl` 编译器选项

<!-- ==== PAGE 193 ==== -->

### fsycl-optimize-non-user-code

*告知编译器优化 SYCL 框架实用函数，并使内核代码保持未优化状态，以便进一步调试。*

#### 语法

Linux：

```
-fsycl-optimize-non-user-code
```

Windows：

```
-fsycl-optimize-non-user-code
```

#### 参数

无

#### 默认

OFF

SYCL 框架函数和方法不进行优化。

#### 说明

此选项告知编译器优化 SYCL 框架实用函数，并使内核代码保持未优化状态，以便进一步调试。

要使用此选项，还必须指定 -O0（Linux）或 /Od（Windows）选项。请勿指定任何其他优化设置，否则会出现编译错误。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下命令可以成功编译：

```
icpx -fsycl -O0 -fsycl-optimize-non-user-code ./code.cpp
```

以下命令会产生编译错误，因为只能指定 -O0 或 /Od：

```
icpx -fsycl -O2 -fsycl-optimize-non-user-code ./code.cpp
```

以下命令会产生编译错误，因为必须指定 -O0 或 /Od：

```
icpx -fsycl -fsycl-optimize-non-user-code ./code.cpp
```

<!-- ==== PAGE 194 ==== -->

### fsycl-pstl-offload

*启用将 C++ 标准并行算法自动卸载（offload）到 SYCL 设备。*

#### 语法

Linux：

```
-fsycl-pstl-offload[=arg]
-fno-sycl-pstl-offload
```

Windows：

```
/fsycl-pstl-offload[:arg]
/fno-sycl-pstl-offload
```

#### 参数

**arg**

是以下之一：

- cpu

  告知编译器执行到 SYCL CPU 设备的卸载。

- gpu

  告知编译器执行到 SYCL GPU 设备的卸载。

#### 默认

-fno-sycl-pstl-offload

C++ 标准并行算法不会自动卸载。

#### 说明

此选项启用将使用 std::execution::par_unseq 策略调用的 C++ 标准并行算法自动卸载到 SYCL 设备。卸载的算法通过 oneAPI Data Parallel C++ 库（oneAPI Data Parallel C++ Library，oneDPL）实现。

如果未指定 arg，则告知编译器执行到默认 SYCL 设备的卸载。

卸载支持需要 oneDPL。有关如何在环境中提供 oneDPL 的信息，请参阅 oneDPL 文档。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。

使用 fsycl-pstl-offload 选项时有以下限制、要求和约束：

- 并行算法可调用对象的限制

  并行算法可调用对象与 SYCL 内核具有相同的限制：

<!-- ==== PAGE 195 ==== -->

  - 不允许异常。
  - 不允许动态内存分配。
  - 可能有不支持的 std API。

  有关内核限制的完整列表，请参阅 SYCL 2020 规范。

- 数据放置要求

  - 只有使用 C++ 标准专用设施分配的堆内存（heap memory）才能传递给标准算法进行卸载。
  - std::vector 也可以与并行算法一起用于卸载，因为它在底层动态分配内存。
  - 主机上的栈（stack）分配不能用于已卸载的并行算法，栈上的 std::array 和 C 风格数组也是如此。针对这种情况的解决方案是，通过按值捕获到算法可调用对象中进行深拷贝，或在堆上分配 std::array 或 C 风格数组。

- 其他限制：

  - 并行算法可调用对象中只能使用标准 C++ API 的子集。有关完整列表，请参阅 oneDPL 文档中关于已测试标准 C++ API（Tested Standard C++ APIs）的说明。
  - 具有相同参数的 -fsycl-pstl-offload 选项必须应用于可执行文件或动态库中的所有编译单元（translation unit，TU）。

#### 性能

如果性能不令人满意，以下环境变量可能会有所帮助：

- 使用 SYCL_PI_LEVEL_ZERO_USM_ALLOCATOR 环境变量可以改善内存分配的性能。
- 使用 SYCL_CACHE_PERSISTENT 环境变量可以改善算法的启动时间性能。

有关这些环境变量的更多信息，请参阅 GitHub 上的 Environment Variables（环境变量）。

**注意：** 此选项允许你卸载到 NVIDIA* 和 AMD* GPU，以及 Intel GPU。

要使用 AMD GPU（仅限 Linux）：

- 阅读 Codeplay 提供的《oneAPI for AMD GPUs 指南》（oneAPI for AMD GPUs Guide）。
- 下载 oneAPI for AMD GPUs。

要使用 NVIDIA GPU（Linux 和 Windows）：

- 阅读 Codeplay 提供的《oneAPI for NVIDIA® GPUs 指南》（oneAPI for NVIDIA® GPUs Guide）。
- 访问「Download oneAPI for NVIDIA® GPUs」（下载 oneAPI for NVIDIA® GPUs）页面。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下展示了使用此选项的一种方式：

```cpp
#include <algorithm>
#include <vector>
#include <execution>

int main()
{
    std::vector<int> v(1000000);
    // If this code is compiled with -fsycl-pstl-offload=gpu, the 
    // for_each algorithm is going to be offloaded to the default  
    // SYCL GPU device automatically
    std::for_each(std::execution::par_unseq, v.begin(), v.end(), [](auto& v)
    {
        // do some computation
    });
}
```

<!-- ==== PAGE 196 ==== -->

### fsycl-rdc

*确定编译器在 SYCL* 卸载目标编译期间是否生成可重定位设备代码（relocatable device code，RDC）。*

#### 语法

Linux：

```
-fsycl-rdc
-fno-sycl-rdc
```

Windows：

```
-fsycl-rdc
-fno-sycl-rdc
```

#### 参数

无

#### 默认

-fsycl-rdc

编译器在 SYCL 卸载目标编译期间生成可重定位设备代码。

#### 说明

此选项确定编译器在 SYCL* 卸载目标编译期间是否生成可重定位设备代码（RDC）。

选项 -fno-sycl-rdc 在 SYCL 卸载目标编译期间禁用可重定位设备代码。它允许编译器按编译单元（per-translation-unit）链接设备代码。指定此选项时，设备代码不能使用 SYCL_EXTERNAL 函数。

选项 -fno-sycl-rdc 可能会缩短编译时间并降低编译器内存使用量。

如果同时指定选项 -fno-sycl-rdc 和选项 -c（Linux）或 /c（Windows），编译器将在生成的胖目标文件（fat object）中生成最终设备二进制文件。

如果同时指定选项 -fno-sycl-rdc 和选项 -fsycl-max-parallel-link-jobs，则可为胖静态归档（fat static archive）启用额外的设备链接并行性。

选项 -fno-sycl-rdc 会影响选项 -fsycl-device-code-split。如果同时指定这两个选项，则 -fsycl-device-code-split=off 等效于 -fsycl-device-code-split=per_source。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `c` 编译器选项
- `fsycl-max-parallel-link-jobs` 编译器选项
- `fsycl-targets` 编译器选项
- `fsycl-device-code-split` 编译器选项

<!-- ==== PAGE 197 ==== -->


<!-- ==== PAGE 198 ==== -->

### fsycl-remove-unused-external-funcs

*确定在 SYCL 设备代码编译期间是否移除未使用的 SYCL_EXTERNAL 函数。*

#### 语法

Linux：

```
-fsycl-remove-unused-external-funcs
-fno-sycl-remove-unused-external-funcs
```

Windows：

```
-fsycl-remove-unused-external-funcs
-fno-sycl-remove-unused-external-funcs
```

#### 参数

无

#### 默认

-fsycl-remove-unused-external-funcs

编译期间移除未使用的 SYCL_EXTERNAL 函数。

#### 说明

此选项确定在 SYCL 设备代码编译期间是否移除未使用的 SYCL_EXTERNAL 函数。

指定 -fno-sycl-remove-unused-external-funcs 可禁用此移除。此选项可以提升性能，因为它可防止 SYCL_EXTERNAL 函数被当作 SYCL 设备代码的入口点（entry point）。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icpx -g -fsycl -fno-sycl-remove-unused-external-funcs test.cpp
```

Windows

```
icx /Zi -fsycl -fno-sycl-remove-unused-external-funcs test.cpp
```

<!-- ==== PAGE 200 ==== -->

### fsycl-targets

*告知编译器为指定的设备目标生成代码。*

#### 语法

Linux：

```
-fsycl-targets=T1,...,Tn
```

Windows：

```
-fsycl-targets=T1,...,Tn
```

#### 参数

**T**

是目标三元组设备名称。如果指定多个 T，必须用逗号分隔。支持以下三元组：

- spir64

  告知编译器对基于 SPIR64 的设备使用默认启发式方法。这是默认值。你也可以将此值指定为 spir64-unknown-unknown。

- spir64_x86_64

  告知编译器为 Intel® CPU 生成代码。你也可以将此值指定为 spir64_x86_64-unknown-unknown。

<!-- ==== PAGE 199 ==== -->

- x86_64

  告知编译器提前为 x86_64 CPU 生成代码；它提供更好的可调试性（debuggability）。此三元组也可以指定为 x86_64-unknown-unknown。

- spir64_gen

  告知编译器为 Intel® 处理器显卡（Processor Graphics）生成代码。你也可以将此值指定为 spir64_gen-unknown-unknown。

#### 默认

spir64

编译器将对基于 SPIR64 的设备使用默认启发式方法。

#### 说明

此选项告知编译器为指定的设备目标生成代码。

通常，在链接应用程序时指定选项 -fsycl-targets，此时提前（Ahead of Time，AOT）编译的设备二进制文件嵌入在应用程序的胖可执行文件（fat executable）中。

但是，在编译源文件时，此选项也可以与选项 -c（Linux）或 /c（Windows）以及选项 -fno-sycl-rdc 组合使用。在这种情况下，AOT 编译的设备二进制文件嵌入在胖目标文件（fat object file）中。

**注意：** 包含 -sycldevice 的长语法值（例如 spir64-unknown-unknown-sycldevice）仍受支持，但已弃用（deprecated）。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：C/C++ > General > Specify SYCL offloading targets for AOT compilation

DPC++ > General > Specify SYCL offloading targets for AOT compilation

Eclipse

Eclipse：Intel(R) C++ Compiler > General > DPC++ > Specify SYCL offloading targets for AOT compilation

Intel(R) oneAPI DPC++ Compiler > General > DPC++ > Specify SYCL offloading targets for AOT compilation

#### 替代选项

无

#### 另请参阅

- `fsycl` 编译器选项
- `fsycl-force-target` 编译器选项

<!-- ==== PAGE 201 ==== -->

### fsycl-unnamed-lambda

*启用未命名 SYCL* lambda 内核。*

#### 语法

Linux：

```
-fsycl-unnamed-lambda
-fno-sycl-unnamed-lambda
```

Windows：

```
-fsycl-unnamed-lambda
-fno-sycl-unnamed-lambda
```

#### 参数

无

#### 默认

ON

启用未命名 SYCL lambda 内核。

#### 说明

此选项启用定义为 lambda 的未命名 SYCL 内核。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。如果指定 -fno-sycl-unnamed-lambda，则禁用未命名 SYCL lambda 内核。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：DPC++ > General > Allow unnamed SYCL lambda kernels

Eclipse

Eclipse：Intel(R) oneAPI DPC++ Compiler > Language > Allow unnamed SYCL lambda kernels

#### 替代选项

无

<!-- ==== PAGE 202 ==== -->

### fsycl-use-bitcode

*告知编译器以 LLVM 中间表示（Intermediate Representation，IR）bitcode 格式将设备代码生成到胖目标文件中。*

#### 语法

Linux：

```
-fsycl-use-bitcode
```

Windows：

```
-fsycl-use-bitcode
```

#### 参数

无

#### 默认

ON

发出 LLVM IR bitcode 格式。

#### 说明

此选项告知编译器以 LLVM 中间表示（IR）bitcode 格式将设备代码生成到胖目标文件中。

**注意：** 使用此选项时，还必须指定 -fsycl 选项。有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 203 ==== -->

### ftarget-compile-fast

*告知编译器执行较不激进的优化以减少编译时间，代价是生成次优的目标代码。这是一个实验性功能。*

#### 语法

Linux：

```
-ftarget-compile-fast
```

Windows：

```
/ftarget-compile-fast
```

#### 参数

无

#### 默认

OFF

不执行较不激进的优化来减少编译时间。

#### 说明

此选项告知编译器执行较不激进的优化以减少编译时间，代价是生成次优的目标代码。这是一个实验性功能。

在以下情况下指定此选项可能很有用：

- 处于开发阶段，希望在测试时快速周转（fast turnaround）
- 为采用即时（Just in Time，JIT）编译的产品指定 O2 或 O3 选项，且编译时间和执行性能都很重要时

对于采用提前（Ahead of Time，AOT）编译的产品，不建议使用此选项；在这种产品中，为了获得最佳性能，较长但一次性的编译可能是可以接受的。

**注意：** 如果你计划将目标文件作为最终产品的一部分交付，则不建议使用此编译器选项。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icx -fsycl -fsycl-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device skl" test.cpp -ftarget-compile-fast foo.cpp -o:a.out
icpx -fiopenmp -fopenmp-targets=spir64_gen -Xsycl-target-backend=spir64_gen "-device skl" -ftarget-compile-fast foo.cpp -o a.out
```

Windows

```
icx /Qiopenmp /Qopenmp-targets:spir64_gen -Xopenmp-target-backend=spir64_gen "-device skl" /ftarget-compile-fast foo.cpp /Fo:a.out
```

### ftarget-export-symbols

*在生成的目标库中公开导出的符号，以便其他模块可以查看。*

#### 语法

Linux：

```
-ftarget-export-symbols
-fno-target-export-symbols
```

Windows：

```
-ftarget-export-symbols
-fno-target-export-symbols
```

#### 参数

无

#### 默认

fno-target-export-symbols

生成的目标库中的导出符号不会公开。

#### 说明

此选项在生成的目标库中公开导出的符号，以便其他模块可以查看。它可以用来防止运行时的未解析符号（unresolved symbol）问题。

**注意：** 启用 SYCL 或 OpenMP 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：C/C++: Linker > DPC++ > Expose exported symbols

DPC++: Linker > General > Expose exported symbols

Linux

Eclipse：C/C++: Intel C++ Linker > DPC++ > Expose exported symbols

DPC++: Linker > General > Expose exported symbols

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icpx -fsycl -fsycl-targets=spir64_gen -ftarget-export-symbols -Xsycl-target-backend "-device *"
icpx -fiopenmp -fopenmp-targets=spir64_gen -ftarget-export-symbols -Xopenmp-target-backend "-device *"
```

Windows

```
icx -fsycl -fsycl-targets=spir64_gen -ftarget-export-symbols -Xsycl-target-backend "-device *"
icx -Qopenmp -Qopenmp-targets=spir64_gen -ftarget-export-symbols -Xopenmp-target-backend "-device *"
```

<!-- ==== PAGE 204 ==== -->


<!-- ==== PAGE 205 ==== -->

### ftarget-register-alloc-mode, Qtarget-register-alloc-mode

*为受支持的目标后端指定特定硬件的寄存器分配模式（register allocation mode）。*

#### 语法

Linux：

```
-ftarget-register-alloc-mode=device-name:reg-mode[, device-name:reg-mode][,...]
```

Windows：

```
/Qtarget-register-alloc-mode:device-name:reg-mode[, device-name:reg-mode][,...]
```

#### 参数

**device-name**

是设备名称。目前，你只能指定以下设备：

- pvc

  表示 Ponte Vecchio 设备。将来可能会添加更多设备。

**reg-mode**

是寄存器分配模式。可以是以下任何一种：

- default

  告知目标后端在选择寄存器分配模式时不施加任何规范。

- small

  告知目标后端选择小型寄存器分配模式（对于 Ponte Vecchio，这意味着使用 128 个寄存器文件）。

- large

  告知目标后端选择大型寄存器分配模式（对于 Ponte Vecchio，这意味着使用 256 个寄存器文件）。

- auto

  告知目标后端根据内核分析使用内部启发式方法选择寄存器分配模式。

#### 默认

以下是在 Ponte Vecchio 硬件上的默认行为：

Linux*：

```
-ftarget-register-alloc-mode=pvc:auto
```

告知目标后端根据内核分析使用内部启发式方法选择寄存器分配模式。

Windows*：

```
/Qtarget-register-alloc-mode=pvc:default
```

告知目标后端在选择寄存器分配模式时不施加任何规范。

#### 说明

此选项为受支持的目标后端指定特定硬件的寄存器分配模式。目前，如果你针对的不是 Ponte Vecchio 硬件，此选项无效。

**警告：** 在为 Ponte Vecchio 编译 SYCL* 程序或 OpenMP*-offload 程序时，或者程序将在 Ponte Vecchio 上运行时，不应使用 -Xs 高级选项中的 Intel® 图形编译器（Intel® Graphics Compiler，IGC）选项（例如 -ze-opt-large-register-file）来指定寄存器分配模式。相反，应使用 -ftarget-register-alloc-mode（Linux）或 /Qtarget-register-alloc-mode（Windows）选项。

但是，当你针对其他硬件时，应使用 IGC 选项。

有关可用 SYCL 驱动程序的详细信息，请参阅「Invoke the Compiler」（调用编译器）。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icpx -fiopenmp -fopenmp-targets=spir64 -ftarget-register-alloc-mode=pvc:large a.cpp
icpx -fsycl -ftarget-register-alloc-mode=pvc:large -fsycl-targets=spir64_gen -Xs "-device pvc"
```

Windows

```
icx /Qiopenmp /Qopenmp-targets:spir64 /Qtarget-register-alloc-mode:pvc:large a.cpp
icx -fsycl /Qtarget-register-alloc-mode:pvc:large -fsycl-targets=spir64_gen -Xs "-device pvc"
```

<!-- ==== PAGE 206 ==== -->

### nolibsycl

*禁用 SYCL* 运行时库的链接。*

#### 语法

Linux：

```
-nolibsycl
```

Windows：

```
-nolibsycl
```

#### 参数

无

#### 默认

OFF

链接 SYCL* 运行时库。

#### 说明

此选项禁用 SYCL* 运行时库的链接。

使用 icx/icpx 编译器驱动程序时，只有在指定了 -fsycl 选项的情况下，此选项才有效。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 208 ==== -->

### qopenmp, Qopenmp

*启用对 OpenMP* 功能（如 parallel、simd 和 offloading 指令）的识别，并告知并行化器根据 OpenMP* 指令生成多线程代码。这是编译器选项 -fiopenmp（和 /Qiopenmp）的替代名称。*

#### 语法

Linux：

```
-qopenmp
-qno-openmp
```

Windows：

```
/Qopenmp
/Qopenmp-
```

#### 参数

无

#### 默认

-qno-openmp 或 /Qopenmp-

编译器不生成任何 OpenMP* 多线程代码。

<!-- ==== PAGE 207 ==== -->

#### 说明

此选项启用对 OpenMP* 功能的识别，并告知并行化器根据 OpenMP* 指令生成多线程代码。代码可以在单处理器和多处理器系统上并行执行。

此选项适用于任何优化级别。不指定优化（Linux* 上为 -O0，Windows* 上为 /Od）有助于调试 OpenMP 应用程序。

选项 -fiopenmp（和 /Qiopenmp）是选项 -qopenmp（和 /Qopenmp）的替代名称。

**注意：** 要启用对指定 GPU 目标的卸载，还必须指定选项 -fopenmp-targets（Linux*）或 /Qopenmp-targets（Windows）。

**注意：** 使用 OpenMP* API 的选项在 Intel® 微处理器和非 Intel 微处理器上都可用，但这些选项在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。

在 Intel® 微处理器上与非 Intel 微处理器上表现可能不同的主要、用户可见的 OpenMP 构造和功能列表包括：锁（内部和用户可见）、SINGLE 构造、屏障（显式和隐式）、并行循环调度、归约（reduction）、内存分配、线程亲和性（thread affinity）和绑定（binding）。

**产品与性能信息**

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

#### IDE 等效选项

Visual Studio

Visual Studio：Language > OpenMP* Support

Eclipse

Eclipse：Language > Process OpenMP Directives

#### 替代选项

Linux：-fiopenmp

Windows：/Qiopenmp

#### 示例

以下命令对 "parallel"、"loop" 和 "simd" 等 OpenMP 构造启用 OpenMP 并行化（但不进行卸载）：

```
icx -qopenmp foo.c   
```

由于未指定 -qopenmp 选项，以下命令启用 SIMD 向量化，但不启用 OpenMP 并行化或卸载：

```
icpx -qopenmp-simd foo.c 
```

以下命令启用 OpenMP 并行化和 SIMD 向量化，并卸载到 spir64 目标：

```
icpx -qopenmp -fopenmp-targets=spir64 bar1.cpp  
```

#### 另请参阅

- `fopenmp-targets`、`Qopenmp-targets` 编译器选项
- `fiopenmp`、`Qiopenmp` 编译器选项
- `fopenmp` 编译器选项

<!-- ==== PAGE 209 ==== -->

### qopenmp-link

*控制编译器链接静态还是动态 OpenMP* 运行时库。*

#### 语法

Linux：

```
-qopenmp-link=library
```

Windows：

无

#### 参数

**library**

指定要使用的 OpenMP 库。可能的值为：

- static

  告知编译器链接静态 OpenMP 运行时库。请注意，静态 OpenMP 库已弃用。

- dynamic

  告知编译器链接动态 OpenMP 运行时库。

#### 默认

-qopenmp-link=dynamic

编译器链接动态 OpenMP* 运行时库。但是，如果指定了 Linux* 选项 -static，编译器将链接静态 OpenMP 运行时库。

#### 说明

此选项控制编译器链接静态还是动态 OpenMP* 运行时库。

要链接静态 OpenMP 运行时库（RTL）并创建纯静态可执行文件，必须指定 -qopenmp-link=static。但是，我们强烈建议使用默认设置 -qopenmp-link=dynamic。

选项 -qopenmp-link=dynamic 不能与选项 -static 结合使用。如果尝试同时指定这两个选项，将显示错误。

**注意：** 编译器选项 -static-intel 和 -shared-intel（Linux*）不影响链接哪个 OpenMP 运行时库。

**注意：** 在 Linux 系统上，OpenMP 运行时库依赖于使用 libpthread 和 libc（使用 gcc 编译时为 libgcc）。libpthread 和 libc（libgcc）必须同为静态或同为动态。

如果 libpthread 和 libc（libgcc）都是静态的，则应使用静态版本的 OpenMP 运行时。如果 libpthread 和 libc（libgcc）都是动态的，则可以使用静态或动态版本的 OpenMP 运行时。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

### qopenmp-simd, Qopenmp-simd

*启用或禁用 OpenMP* SIMD 编译。*

#### 语法

Linux：

```
-qopenmp-simd
-qno-openmp-simd
```

Windows：

```
/Qopenmp-simd
/Qopenmp-simd-
```

#### 参数

无

#### 默认

-qno-openmp-simd 或 /Qopenmp-simd-

禁用 OpenMP* SIMD 编译。

#### 说明

此选项启用或禁用 OpenMP* SIMD 编译。

如果你想在不影响其他 OpenMP 功能的情况下启用或禁用 SIMD 支持，可以使用此选项。在这种情况下，无需链接 OpenMP 运行时库，编译器也无需生成 OpenMP 运行时初始化代码。

指定 [q 或 Q]openmp 时，它隐含 [q 或 Q]openmp-simd。

如果将此选项与 [q 或 Q]openmp 选项一起指定，则可能会影响其他 OpenMP 功能。

选项 -qopenmp-simd 等效于选项 -fiopenmp-simd；选项 /Qopenmp-simd 等效于选项 /Qiopenmp-simd。

**注意：** 希望使用 LLVM 社区实现的 OpenMP* 的高级用户，可以通过使用选项 -fopenmp 和 -fopenmp-simd 获得大部分此类功能。

#### IDE 等效选项

无

#### 替代选项

Linux：-fiopenmp-simd

Windows：/Qiopenmp-simd

#### 示例

以下示例中的命令行等效于仅指定 [q 或 Q]openmp-simd。在这种情况下，只提供 SIMD 支持，不链接 OpenMP* 库，并且只处理与 SIMD 相关的 omp pragma：

Linux

```
-qno-openmp -qopenmp-simd   
```

Windows

```
/Qopenmp- /Qopenmp-simd     
```

在以下示例中，提供 SIMD 支持，链接 OpenMP 库，并生成 OpenMP 运行时初始化代码：

Linux

```
-qopenmp -qopenmp-simd       
```

Windows

```
/Qopenmp /Qopenmp-simd       
```

#### 另请参阅

- `qopenmp`、`Qopenmp` 编译器选项
- `O` 编译器选项

<!-- ==== PAGE 210 ==== -->


<!-- ==== PAGE 211 ==== -->

### qopenmp-stubs, Qopenmp-stubs

*启用按顺序模式编译 OpenMP* 程序。*

#### 语法

Linux：

```
-qopenmp-stubs
```

Windows：

```
/Qopenmp-stubs
```

#### 参数

无

#### 默认

OFF

不链接 OpenMP* 函数桩（stub）库。

#### 说明

此选项启用按顺序模式编译 OpenMP* 程序。OpenMP 指令被忽略，并链接一个桩（stub）OpenMP 库。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：Language > OpenMP Support

Linux

Eclipse：Language > Process OpenMP Directives

#### 替代选项

无

#### 另请参阅

- `qopenmp`、`Qopenmp` 编译器选项

<!-- ==== PAGE 212 ==== -->

### Wno-sycl-strict

*禁用强制执行严格 SYCL* 语言兼容性的警告。*

#### 语法

Linux：

```
-Wno-sycl-strict
```

Windows：

```
-Wno-sycl-strict
```

#### 参数

无

#### 默认

OFF

启用强制执行严格 SYCL* 语言兼容性的警告。

#### 说明

此选项禁用强制执行严格 SYCL* 语言兼容性的警告。

#### IDE 等效选项

无

#### 替代选项

无

<!-- ==== PAGE 213 ==== -->

### Xopenmp-target

*允许将选项传递给 OpenMP* 目标的设备编译工具链（tool chain）中的指定工具。*

#### 语法

Linux：

```
-Xopenmp-target-tool=T "options"
```

Windows：

```
-Xopenmp-target-tool=T "options"
```

#### 参数

**tool**

可以是以下之一：

- frontend

  表示目标三元组 T 的基于标准可移植中间表示（Standard Portable Intermediate Representation，SPIR-V*）的设备编译器的前端（frontend）+ 中端（middle end）。中端是基于 SPIR-V* 的设备编译器生成 SPIR-V* 的部分。随后编译器驱动程序将该 SPIR-V* 传递给目标 T 的后端。

- backend

  表示目标三元组 T 的提前（Ahead of Time，AOT）编译，以及目标 T 在运行时的即时（Just in Time，JIT）编译。

- linker

  表示目标三元组 T 的设备代码链接器。

某些目标的前端和后端可能位于同一组件中；在这种情况下，选项会合并。

**T**

是目标三元组设备。

**options**

是要传递给工具（tool）的选项。

#### 默认

OFF

不向任何工具传递选项。

#### 说明

此选项允许将选项传递给 OpenMP 目标的设备编译工具链中的指定工具。

**注意：** 启用 OpenMP* 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：Linker > General > Pass <arg> to the backend of target device compiler specified by <triple> for OpenMP offload

DPC++ > Language > Pass <arg> to the frontend of target device compiler for OpenMP offload

C/C++ > Language [Intel C++] > Pass <arg> to the frontend of target device compiler for OpenMP offload

Linker > General > Pass <arg> to the device code linker for OpenMP offload

Linux

Eclipse：Linker(Or Intel C++ Linker) > General > Pass <arg> to the backend of target device compiler specified by <triple> for OpenMP offload

Intel(R) oneAPI DPC++ Compiler > Language > Pass <arg> to the frontend of target device compiler for OpenMP offload

Intel C++ Compiler > Language > Pass <arg> to the frontend of target device compiler for OpenMP offload

Linker(Or Intel C++ Linker) > General > Pass <arg> to the device code linker for OpenMP offload

#### 替代选项

无

#### 另请参阅

- `Xs` 编译器选项

<!-- ==== PAGE 214 ==== -->

### Xs

*将选项传递给后端工具。*

#### 语法

Linux：

```
-Xs -option 或 -Xsoption
```

Windows：

```
-Xs -option 或 -Xsoption
```

#### 参数

**option**

是要在设备编译中传递给后端工具的选项。要查看 option 可以使用的值，请指定编译器选项 -fsycl-help 以显示离线工具（offline tool）的帮助信息。

#### 默认

OFF

不向后端工具传递任何选项。

#### 说明

此选项将选项传递给后端工具。它是选项 Xsycl-target-backend 或选项 Xopenmp-target-backend 的替代形式。

例如，以下选项（使用 -Xsoption 语法形式）：

```
-Xsversion
```

以及以下选项（使用 -Xs -option 语法形式）：

```
-Xs -version
```

都等效于指定：

```
-Xsycl-target-backend -version
```

或

```
-Xopenmp-target-backend -version
```

**注意：** 使用提前（Ahead of Time，AOT）编译时，通过 -Xs 传递的选项不是编译器选项。要查看使用 AOT 时可以通过 -Xs 传递的选项列表，请在命令行上指定 -fsycl-help=gen 或 -fsycl-help=x86_64。

**注意：** 启用卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `Xsycl-target` 编译器选项
- `Xopenmp-target` 编译器选项

<!-- ==== PAGE 216 ==== -->

### Xsycl-target

*允许将选项传递给 SYCL* 目标的设备编译工具链中的指定工具。*

#### 语法

Linux：

```
-Xsycl-target-tool=T "options"
```

Windows：

```
-Xsycl-target-tool=T "options"
```

#### 参数

**tool**

可以是以下之一：

<!-- ==== PAGE 215 ==== -->

- frontend

  表示目标三元组 T 的基于标准可移植中间表示（SPIR-V*）的设备编译器的前端 + 中端。中端是基于 SPIR-V* 的设备编译器生成 SPIR-V* 的部分。随后编译器驱动程序将该 SPIR-V* 传递给目标 T 的后端。

- backend

  表示目标三元组 T 的提前（AOT）编译，以及目标 T 在运行时的即时（JIT）编译。

- linker

  表示目标三元组 T 的设备代码链接器。

某些目标的前端和后端可能位于同一组件中；在这种情况下，选项会合并。

**T**

是目标三元组设备。

**options**

是要传递给工具（tool）的选项。

#### 默认

OFF

不向任何工具传递选项。

#### 说明

此选项允许将选项传递给 SYCL 目标的设备编译工具链中的指定工具。

**注意：** 启用 SYCL 卸载时，此选项仅适用于设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：Linker > General > Pass <arg> to the backend of target device compiler specified by <triple> (target-backend)

DPC++ > General > Pass <arg> to the frontend of target device compiler (target-frontend)

Linker > General > Pass <arg> to the device code linker (target-linker)

Eclipse

Eclipse：Linker > General > Pass <arg> to the backend of target device compiler specified by <triple> (target-backend)

Intel(R) oneAPI DPC++ Compiler > General > Pass <arg> to the frontend of target device compiler (target-frontend)

Linker > General > Pass <arg> to the device code linker (target-linker)

#### 替代选项

无

#### 另请参阅

- `Xs` 编译器选项

<!-- ==== PAGE 217 ==== -->

## 过程间优化选项（Interprocedural Optimization Options）

本节包含与过程间优化（interprocedural optimization）相关的编译器选项的说明。这些选项按字母顺序列出。

### flto

*启用全程序链接时优化（link time optimization，LTO）。*

#### 语法

Linux：

```
-flto[=arg]
-fno-lto
```

Windows：

```
-flto[=arg]
-fno-lto
```

#### 参数

**arg**

是要执行的链接时优化。可能的值为：

- full

  告知编译器在执行链接时优化（LTO）之前将所有输入合并到单个模块中。如果指定不带参数的 -flto，这是默认值。

- thin

  告知编译器从摘要（summary）中读取信息，然后并行执行 LTO。这种形式的 LTO（也称为 ThinLTO）是可扩展且增量的。有关 thin LTO 的更多信息，请参阅 https://clang.llvm.org/docs/ThinLTO.html。

#### 默认

-fno-lto

不执行链接时优化。

#### 说明

此选项启用全程序链接时优化（LTO）。

如果指定选项 -fno-lto，则禁用全程序链接时优化。

如果指定 -flto 或 -flto=full，由于额外的优化，编译时间可能会增加。

Linux：

可以将选项 -ipo 指定为 -flto 的别名。-ipo 等效于 -flto。如果要指定非默认链接器，还必须指定 fuse-ld 选项。否则，将使用默认链接器 ld。

Windows：

可以将 /Qipo 指定为 -flto 的别名。/Qipo 在编译步骤中与 -flto 相同。在链接步骤中，编译器会自动添加 -fuse-ld=lld，以便选取正确的链接器（lld）来执行预期的优化。此自动添加仅对 /Qipo 执行；在 Windows 上不会对 -flto 执行。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `ipo`、`Qipo` 编译器选项
- `fuse-ld` 编译器选项

<!-- ==== PAGE 218 ==== -->

### ipo, Qipo

*启用文件之间的过程间优化。*

#### 语法

Linux：

```
-ipo
-no-ipo
```

Windows：

```
/Qipo
/Qipo-
```

#### 参数

无

#### 默认

-no-ipo 或 /Qipo-

不启用多文件过程间优化。

#### 说明

此选项启用文件之间的过程间优化。这也称为多文件过程间优化（multifile interprocedural optimization，multifile IPO）或全程序优化（Whole Program Optimization，WPO）。

指定此选项时，编译器会对在单独文件中定义的函数调用执行内联函数展开（inline function expansion）和其他过程间优化。然后它会创建一个目标文件。你不能为创建的目标文件指定名称。

Linux

选项 -ipo 会自动设置选项 -flto。

Windows

选项 /Qipo 会自动设置选项 -fuse-ld=lld。

**注意：** 当你将 [Q]ipo 选项与 [q 或 Q]opt-report 选项一起指定时，会在编译步骤中为每个被编译的文件以及链接时编译生成优化报告。编译步骤中生成的文件命名为 <file-name>.optrpt。链接步骤中生成的文件称为 ipo_out.optprt。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Windows

Visual Studio：Optimization > Interprocedural Optimization

Linux

Eclipse：Optimization > Enable Whole Program Optimization

#### 替代选项

无

#### 另请参阅

- `flto` 编译器选项
- `fuse-ld` 编译器选项

## 配置文件引导优化选项（Profile Guided Optimization Options）

本节包含与配置文件引导优化（profile-guided optimization，PGO）相关的编译器选项的说明。这些选项按字母顺序列出。

<!-- ==== PAGE 219 ==== -->

### fprofile-dwo-dir

*指定使用 fprofile-sample-generate 和 gsplit-dwarf 选项时 .dwo 文件的存储目录。这是一个实验性功能。*

#### 语法

Linux：

```
-fprofile-dwo-dir=dir
```

Windows：

```
/fprofile-dwo-dir:dir
```

#### 参数

**dir**

是存储 DWARF .dwo 文件的目录。

#### 默认

OFF

编译器将 .dwo 文件存储在默认目录中。

#### 说明

此选项指定使用 fprofile-sample-generate 和 gsplit-dwarf 选项时 .dwo 文件的存储目录。这是一个实验性功能。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 示例

以下示例在 profile_dwo 目录中创建 a.dwo、b.dwo 和 c.dwo 文件。如果该目录尚不存在，将创建该目录。

Linux

```
icpx -c -fprofile-sample-generate -gsplit-dwarf -fprofile-dwo-dir=profile_dwo a.cpp 
icx -c -fprofile-sample-generate -gsplit-dwarf -fprofile-dwo-dir=profile_dwo b.c
```

Windows

```
icx /c /fprofile-sample-generate -gsplit-dwarf /fprofile-dwo-dir:profile_dwo c.cpp
```

#### 另请参阅

- `fprofile-sample-generate` 编译器选项
- `gsplit-dwarf` 编译器选项

<!-- ==== PAGE 220 ==== -->

### fprofile-ml-use

*启用使用预训练的机器学习模型来预测分支执行概率，以驱动配置文件引导优化。这是一个已弃用的选项，将在未来的版本中移除。*

#### 语法

Linux：

```
-fprofile-ml-use
```

Windows：

```
/fprofile-ml-use
```

#### 参数

无

#### 默认

OFF

编译器对配置文件引导优化采用默认的静态启发式方法。

#### 说明

此选项启用使用预训练的机器学习模型来预测分支执行概率，以驱动配置文件引导优化。

这是一个已弃用的选项，将在未来的版本中移除。没有替代选项。

此选项取代编译器中的默认静态启发式方法，并作为单遍（single-pass）代理，通过插桩/采样（instrumentation/sampling）获得真正的两遍（2-pass）分析方法所带来的性能提升。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：DPC++ > Optimization > Use Pre-trained Machine Learning Model for Profile Guided Optimizations

C/C++ -> Optimization [Intel C++] > Use Pre-trained Machine Learning Model for Profile Guided Optimizations

Eclipse

Eclipse：Intel® oneAPI DPC++ Compiler > Optimization > Use Pre-trained Machine Learning Model for Profile Guided Optimizations (-fprofile-ml-use)

Intel C++ Compiler > Optimization > Use Pre-trained Machine Learning Model for Profile Guided Optimizations

#### 替代选项

无

#### 示例

以下示例展示了使用此选项的方法：

Linux

```
icx  -c  -fprofile-ml-use t.c 
icpx  -c  -fprofile-ml-use  t.cpp 
```

Windows

```
icx  /c  /fprofile-ml-use  t.cpp  
```

### fprofile-sample-generate

*启用编译器和链接器为硬件配置文件引导优化（Hardware Profile-Guided Optimization，HWPGO）生成信息并调整优化。*

<!-- ==== PAGE 221 ==== -->

#### 语法

Linux：

```
-fprofile-sample-generate[=level]
```

Windows：

```
/fprofile-sample-generate[:level]
```

#### 参数

**level**

指定编译器应执行的操作。可能的值为：

- none

  与不指定 fprofile-sample-generate 选项相同。

- keep-all-opt

  告知编译器和链接器为 HWPGO 生成信息，而不禁用任何优化。如果未指定 level，这是默认值。

- med-fidelity

  告知编译器和链接器为 HWPGO 生成信息，并禁用一些抑制配置文件保真度（profile fidelity）的优化。

- max-fidelity

  告知编译器和链接器为 HWPGO 生成信息，并禁用大多数编译器优化。这提供了一个以执行计数配置文件保真度为首要目标的二进制文件。

#### 默认

OFF

编译器和链接器不为 HWPGO 生成信息。

#### 说明

此选项启用编译器和链接器为硬件配置文件引导优化（HWPGO）生成信息并调整优化。

在 Windows 上，使用此选项时适用以下注意事项：

- 需要 LLD 链接器，如果 icx/icpx 未调用 LLD 链接器，则必须将 /profile-sample-generate 指定为链接选项。
- 不要将 /Ob0 或 /Ob1 选项与 /fprofile-sample-generate 或 /fprofile-sample-use 一起指定，因为它会禁用内联（inline）。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `fprofile-sample-use` 编译器选项
- `fprofile-dwo-dir` 编译器选项
- 硬件配置文件引导优化（Hardware Profile-Guided Optimization）

<!-- ==== PAGE 222 ==== -->

### fprofile-sample-use

*启用编译器和链接器使用硬件配置文件引导优化（HWPGO）的信息。这是一个实验性功能。*

#### 语法

Linux：

```
-fprofile-sample-use=profile-file
-fno-profile-sample-use
```

Windows：

```
/fprofile-sample-use:profile-file
/fno-profile-sample-use
```

#### 参数

**profile-file**

是由 llvm-profgen 生成的配置文件数据文件。

#### 默认

fno-profile-sample-use

优化期间不使用配置文件信息。

#### 说明

此选项启用编译器和链接器使用硬件配置文件引导优化（HWPGO）的信息。这是一个实验性功能。

**注意：** 在 Windows 上，不要将 /Ob0 或 /Ob1 选项与 /fprofile-sample-use 或 /fprofile-sample-generate 一起指定，因为它会禁用内联。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `fprofile-sample-generate` 编译器选项
- `fprofile-dwo-dir` 编译器选项
- 硬件配置文件引导优化（Hardware Profile-Guided Optimization）

<!-- ==== PAGE 223 ==== -->

## 优化报告选项（Optimization Report Options）

本节包含与优化报告（optimization report）相关的编译器选项的说明。这些选项按字母顺序列出。

<!-- ==== PAGE 224 ==== -->

### qopt-report, Qopt-report

*启用生成包含优化转换（transformation）信息的文本文件。*

#### 语法

Linux：

```
-qopt-report[=arg]
```

Windows：

```
/Qopt-report[=arg]
```

#### 参数

**arg**

确定报告中的详细程度。可能的值为：

- 0

  禁用优化报告的生成。这是未指定该选项时的默认值。

- 1 或 low

  告知编译器仅输出肯定性注释（positive remark）。也就是说，只报告实际发生的转换。

- 2 或 medium

  告知编译器创建低详细程度的报告，并输出否定性注释，以及转换未发生的原因。如果未指定 arg，这是默认值。

- 3 或 high

  告知编译器创建中等详细程度的报告，以及所有其他细节。

#### 默认

OFF

不生成优化报告。

#### 说明

此选项启用生成包含优化转换信息的文本文件。

该文件提供正在编译的源文件的优化信息。例如：

```
icx -fiopenmp -qopt-report foo.c
```

此命令将生成一个名为 foo.optrpt 的文件，其中包含优化报告消息。

启用卸载时，会生成两个优化报告：

- 仅进行 CPU 编译时，生成名为 foo.optrpt 的主机端优化报告。
- 生成设备端优化报告，形式为 foo-xxx-yyy.optrpt，其中 xxx 根据卸载类型为 "sycl" 或 "openmp"，"yyy" 是卸载目标的名称。

例如，如果编译时指定了 -fopenmp-targets=spir64 选项，则报告命名为 foo-openmp-spir64.optrpt。

**注意：** 在 2025.0 之前的版本中，此选项还会生成包含 LLVM 社区优化注释的 YAML 格式优化报告。从 2025.0 版本开始，此选项将不再生成 YAML 文件。但是，你仍然可以使用 Clang 选项 -fsave-optimization-record 生成 YAML 报告。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- 优化报告（Optimization Reports）
- `qopt-report-file`、`Qopt-report-file` 编译器选项
- `qopt-report-phase`、`Qopt-report-phase` 编译器选项

<!-- ==== PAGE 225 ==== -->

### qopt-report-file, Qopt-report-file

*指定生成的优化报告输出是发送到文件、stderr 还是 stdout。*

#### 语法

Linux：

```
-qopt-report-file=keyword
```

Windows：

```
/Qopt-report-file:keyword
```

#### 参数

**keyword**

指定报告输出的位置。你可以指定以下之一：

- filename

  指定生成的报告应写入的文件名。

- stderr

  表示生成的报告应发送到 stderr。

- stdout

  表示生成的报告应发送到 stdout。此设置也可以指定为 -qopt-report-stdout（Linux）或 /Qopt-report-stdout（Windows）。

#### 默认

OFF

不生成优化报告。

#### 说明

此选项指定生成的优化报告输出是发送到文件、stderr 还是 stdout。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。

指定 -qopt-report-file=stdout（Linux）或 /Qopt-report-file:stdout（Windows）与指定选项 -qopt-report-stdout（Linux）或 /qopt-report-stdout（Windows）相同。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

Visual Studio

Visual Studio：Diagnostics > Optimization Diagnostic File

Diagnostics > Emit Optimization Diagnostic to File

Eclipse

Eclipse：Compilation Diagnostics > Emit Optimization Diagnostics to File

Compilation Diagnostics > Optimization Diagnostics File

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

<!-- ==== PAGE 226 ==== -->

### qopt-report-names, Qopt-report-names

*指定优化报告中应显示 mangled（修饰）还是 unmangled（反修饰）名称。*

#### 语法

Linux：

```
-qopt-report-names=keyword
```

Windows：

```
/Qopt-report-names:keyword
```

#### 参数

**keyword**

指定名称的形式。你可以指定以下之一：

- mangled

  表示优化报告应包含 mangled（修饰）名称。

- unmangled

  表示优化报告应包含 unmangled（反修饰）名称。

#### 默认

unmangled

如果未指定此选项且生成了优化报告，则优化报告中显示 unmangled（反修饰）名称。

#### 说明

此选项指定优化报告中应显示 mangled（修饰）还是 unmangled（反修饰）名称。如果使用此选项，必须指定 mangled 或 unmangled。

如果指定 mangled，则会向优化报告中的名称添加编码（encoding，也称为修饰 decoration）。当你希望将注释与汇编列表对应起来时，此选项很适用。

如果指定 unmangled，则不会向优化报告中的名称添加编码（或修饰）。当你希望将注释与源代码列表对应起来时，此选项很适用。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

<!-- ==== PAGE 227 ==== -->

### qopt-report-phase, Qopt-report-phase

*指定为其生成优化报告的一个或多个优化器阶段。*

#### 语法

Linux：

```
-qopt-report-phase[=list]
```

Windows：

```
/Qopt-report-phase[:list]
```

#### 参数

**list**

（可选）指定要为其生成报告的一个或多个阶段。如果指定多个阶段，必须用逗号分隔。你可以指定的值为：

- cg

  代码生成阶段

- ipo

  过程间优化阶段

- loop

  循环嵌套优化阶段

- openmp

  OpenMP* 阶段

- pgo

  配置文件引导优化阶段

- vec

  向量化阶段

- all

  所有优化器阶段。如果未指定 list，这是默认值。

#### 默认

OFF

不生成优化报告。

#### 说明

此选项指定为其生成优化报告的一个或多个优化器阶段。

对于某些阶段，你还需要指定其他选项：

- 如果指定 cg 阶段，还必须指定 O1、O2（默认）或 O3 选项。
- 如果指定 loop 阶段，还必须指定 O2（默认）或 O3 选项。
- 如果指定 openmp 阶段，还必须指定 fiopenmp（或 /Qiopenmp）选项或 [q 或 Q]openmp 选项。
- 如果指定 pgo 阶段，还必须指定 Clang 选项 -fprofile-use 或 -fprofile-sample-use。有关 Clang 选项的更多信息，请参阅 Clang 文档。
- 如果指定 vec 阶段，还必须指定 O2（默认）或 O3 选项。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。但是，如果你想获取每个阶段的更多详细信息，请将此选项与 [q 或 Q]opt-report=n 选项一起指定，并为 n 指定适当的值以指示所需的详细程度。

启用优化报告时，默认值为 -qopt-report-phase=all（Linux*）或 /Qopt-report-phase:all（Windows*）。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

### qopt-report-stdout, Qopt-report-stdout

*指定生成的报告应发送到 stdout。*

#### 语法

Linux：

```
-qopt-report-stdout
```

Windows：

```
/Qopt-report-stdout
```

#### 参数

无

#### 默认

OFF

不生成优化报告。

#### 说明

此选项指定生成的优化报告输出发送到 stdout。它与指定 -qopt-report-file=stdout（Linux）或 /Qopt-report-file:stdout（Windows）相同。

如果使用此选项，则不必指定 [q 或 Q]opt-report 选项。

**注意：** 此选项仅适用于主机编译。启用卸载时，它不会影响设备专用编译。

#### IDE 等效选项

无

#### 替代选项

无

#### 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项

<!-- ==== PAGE 228 ==== -->

## 浮点选项（Floating-Point Options）

本节包含与浮点（floating-point）计算相关的编译器选项的说明。这些选项按字母顺序列出。

### ffp-accuracy, Qfp-accuracy

*允许你指定浮点运算和库调用的所需精度。*

#### 语法

Linux：

```
-ffp-accuracy=value
```

Windows：

```
/Qfp-accuracy:value
```

#### 参数

**value**

是编译器应使用的精度。可能的值为：

- high

  设置最大误差为 1 ulp。

- medium

  设置最大误差为 4 ulp。

- low

  将单精度函数的最大误差设置为 11 位精度（约 8192 ulp），将双精度函数的最大误差设置为 26 位精度。

- sycl

  由 OpenCL 规范中的数学函数精度确定，请参阅「Relative Error as ULPs」（以 ULP 表示的相对误差）。

- cuda

  由 CUDA 标准确定，请参阅「Mathematical Functions」（数学函数）。

#### 默认

OFF

如果未指定 ffp-accuracy 或 Qfp-accuracy 选项：

- 在主机上，浮点运算和库调用的精度由选项 -fp-model（Linux*）和选项 /fp（Windows*）的设置决定。
- 在卸载设备上，默认精度取决于设备。
<!-- ==== PAGE 229 ==== -->

**说明**

此选项允许您指定浮点运算和库调用所需的准确度（精度）。准确度要求应用于主机代码，如果使用了 OpenMP 和 SYCL 设备代码，也应用于这些代码。此选项仅支持使用 SYCL 和 OpenMP 的 CPU 提前编译（AOT，Ahead of Time）。

**警告：** 此选项与 `fimf-*` 和 `Qimf-*` 选项不兼容。如果将此选项与其中任何选项一起使用，将报告错误。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fp-model`、`fp` 编译器选项

### ffp-contract

控制编译器何时允许形成融合浮点运算，例如融合乘加（FMA，fused multiply-add）。融合运算可以产生比分别执行各个运算更精确的结果。

**语法**

Linux 系统：
`-ffp-contract=keyword`

Windows 系统：
无

**参数**

`keyword` 可能的值有：

- `fast`：跨语句融合浮点运算。
- `on`：在同一语句内融合浮点运算。
- `off`：不融合浮点运算。

**默认**

`-ffp-contract=fast`

跨语句融合浮点运算。但是，如果指定了选项 `-fp-model=strict`，默认值为 `-ffp-contract=off`。

<!-- ==== PAGE 230 ==== -->

**说明**

此选项控制编译器何时允许形成融合浮点运算，例如融合乘加（FMA）。融合运算可以产生比分别执行各个运算更精确的结果。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fp-model`、`fp` 编译器选项

### fimf-absolute-error, Qimf-absolute-error

定义数学库函数结果的最大允许绝对误差。

**语法**

Linux 系统：
`-fimf-absolute-error=value[:funclist]`

Windows 系统：
`/Qimf-absolute-error:value[:funclist]`

**参数**

`value` 是一个正的浮点数。如果绝对误差小于或等于 `value`，则数学库函数结果的误差可以超过最大相对误差（max-error）设置。

数字格式为 `[digits] [.digits] [ { e | E }[sign]digits]`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-absolute-error=0.00001:sin,sinf`（或 `/Qimf-absolute-error:0.00001:sin,sinf`）来同时指定单精度和双精度正弦函数的最大允许绝对误差。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-absolute-error=0.00001:/` 或 `/Qimf-absolute-error: 0.00001:/`。

**默认**

零（"0"）

绝对误差设置为 0 意味着函数受相对误差设置约束。这是默认行为。

**说明**

此选项定义数学库函数结果的最大允许绝对误差。

<!-- ==== PAGE 231 ==== -->

此选项可以提高运行时性能，但可能会降低结果的准确度。

此选项仅影响可能返回值为零的函数，例如 `log`、`sin`、`asin` 等。

特定函数的相对误差要求由设置最大相对误差（max-error）和精度的选项决定。函数的返回值必须具有小于 `max-error` 值的相对误差，或小于 `absolute-error` 值的绝对误差。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-absolute-error=0.00001:sin` 或 `/Qimf-absolute-error:0.00001:sin`，或 `-fimf-absolute-error=0.00001:sqrtf` 或 `/Qimf-absolute-error:0.00001:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

**注意：** 库 LIBM（数学库，Math Library）和 SVML（短向量数学库，Short Vector Math Library）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-accuracy-bits, Qimf-accuracy-bits

定义数学库函数结果（包括除法和平方根）的相对误差。

<!-- ==== PAGE 232 ==== -->

**语法**

Linux 系统：
`-fimf-accuracy-bits=bits[:funclist]`

Windows 系统：
`/Qimf-accuracy-bits:bits[:funclist]`

**参数**

`bits` 是一个正的浮点数，表示编译器应使用的正确位数。

数字格式为 `[digits] [.digits] [ { e | E }[sign]digits]`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-accuracy-bits=23:sin,sinf`（或 `/Qimf-accuracy-bits:23:sin,sinf`）来同时指定单精度和双精度正弦函数的相对误差。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-accuracy-bits=10.0:/f` 或 `/Qimf-accuracy-bits:10.0:/f`。

**默认**

`-fimf-precision=medium` 或 `/Qimf-precision:medium`

编译器在调用数学库函数时使用中等精度。请注意，其他选项可能会影响精度；详见下文。

**说明**

此选项以正确位数衡量，定义数学库函数结果的相对误差。

以下公式用于将位数转换为 ulps：`ulps = 2p-1-bits`，其中 p 是目标格式的尾数位数（单精度、双精度和长双精度分别为 24、53 和 64）。

此选项可能会影响运行时性能和结果的准确度。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如下所示：

Linux

- `-fimf-accuracy-bits=23:sinf,cosf,logf`
- `-fimf-accuracy-bits=52:sqrt,/,trunc`
- `-fimf-accuracy-bits=10:powf`

Windows

- `/Qimf-accuracy-bits:23:sinf,cosf,logf`
- `/Qimf-accuracy-bits:52:sqrt,/,trunc`
- `/Qimf-accuracy-bits:10:powf`

<!-- ==== PAGE 233 ==== -->

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

您可以使用三个选项来表示最大相对误差。如下所示：

Linux

- `-fimf-precision`
- `-fimf-max-error`
- `-fimf-accuracy-bits`

Windows

- `/Qimf-precision`
- `/Qimf-max-error`
- `/Qimf-accuracy-bits`

如果指定了这些选项中的多个，则最大相对误差的默认值由命令行上最后指定的一个决定。

如果未指定上述任何选项，则最大相对误差的默认值由以下选项的设置决定：

- `-fp-model`（Linux）或 `/fp`（Windows）

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-arch-consistency, Qimf-arch-consistency

确保数学库函数在同一架构的不同微架构实现上产生一致的结果。

<!-- ==== PAGE 234 ==== -->

**语法**

Linux 系统：
`-fimf-arch-consistency=value[:funclist]`

Windows 系统：
`/Qimf-arch-consistency:value[:funclist]`

**参数**

`value` 是逻辑值 "true" 或 "false" 之一。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-arch-consistency=true:sin,sinf`（或 `/Qimf-arch-consistency:true:sin,sinf`）来同时指定单精度和双精度正弦函数的一致结果。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-arch-consistency=true:/` 或 `/Qimf-arch-consistency:true:/`。

**默认**

false

某些数学库函数的实现在同一架构的不同实现上可能产生略有不同的结果。

**说明**

此选项确保数学库函数在同一架构的不同微架构实现（例如，Intel® 64 架构的不同微架构实现）上产生一致的结果。一致性仅对单个二进制文件有保证。一致性不跨不同架构保证。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如：

Linux

如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-arch-consistency=true:sin` 或 `-fimf-arch-consistency=false:sqrtf`。

Windows

<!-- ==== PAGE 235 ==== -->

如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `/Qimf-arch-consistency:true:sin` 或 `/Qimf-arch-consistency:false:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

`-fimf-arch-consistency`（Linux*）和 `/Qimf-arch-consistency`（Windows*）选项可能会降低运行时性能，但该选项将在所有 Intel® 处理器以及兼容的非 Intel 处理器上提供逐位一致的结果，无论微架构如何。此选项可能无法在不同架构之间提供逐位一致的结果。

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-domain-exclusion, Qimf-domain-exclusion

指示数学函数必须在其上提供正确结果的输入参数定义域。

<!-- ==== PAGE 236 ==== -->

**语法**

Linux 系统：
`-fimf-domain-exclusion=classlist[:funclist]`

Windows 系统：
`/Qimf-domain-exclusion:classlist[:funclist]`

**参数**

`classlist` 是以下内容之一：

- 您可以将其从函数定义域中排除的以下一个或多个浮点值类别，而不会影响程序的正确性。支持的类别名称有：

  - `extremes`：此类用于不在给定函数参数的通常定义域内的值。
  - `nans`：表示 "x=NaN"。
  - `infinities`：表示 "x=无穷大"。
  - `denormals`：表示 "x=非规格化（denormal）"。
  - `zeros`：表示 "x=0"。

  每个 `classlist` 元素对应一个 2 的幂。排除属性是相关 2 的幂的逻辑或（即一个位掩码（bitmask））。

  以下显示从 classlist 助记符到数值的当前映射：

| 类别 | 数值 |
| --- | --- |
| extremes | 1 |
| nans | 2 |
| infinities | 4 |
| denormals | 8 |
| zeros | 16 |
| none | 0 |
| all | 31 |
| common | 15 |
| other combinations | 所使用值的按位或 |

  您必须指定与要排除的类别对应的整数值。

  请注意，对于被排除的值，可能会发生意外结果。

- 以下短记号（short-hand token）之一：

  - `none`：表示没有任何支持的类别从定义域中排除。要指示此记号，请指定 0，如 `-fimf-domain-exclusion=0`（或 `/Qimf-domain-exclusion:0`）。
  - `all`：表示所有支持的类别都从定义域中排除。要指示此记号，请指定 31，如 `-fimf-domain-exclusion=31`（或 `/Qimf-domain-exclusion:31`）。

<!-- ==== PAGE 237 ==== -->

  - `common`：与指定 `extremes,nans,infinities,denormals` 相同。要指示此记号，请指定 15（1 + 2 + 4 + 8），如 `-fimf-domain-exclusion=15`（或 `/Qimf-domain-exclusion:15`）。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-domain-exclusion=4:sin,sinf`（或 `/Qimf-domain-exclusion:4:sin,sinf`）来同时指定单精度和双精度正弦函数的无穷大。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定：

`-fimf-domain-exclusion=4` 或 `/Qimf-domain-exclusion:4`

`-fimf-domain-exclusion=5:/,powf` 或 `/Qimf-domain-exclusion:5:/,powf`

`-fimf-domain-exclusion=23:log,logf,/,sin,cosf` 或 `/Qimf-domain-exclusion:23:log,logf,/,sin,cosf`

如果您不指定 `funclist` 参数，则定义域限制适用于所有数学库函数。

**默认**

零（"0"）

编译器在调用数学库函数时使用默认启发式方法。

**说明**

此选项指示数学函数必须在其上提供正确结果的输入参数定义域。它指定，如果 `funclist` 中指定的函数在数值类别上不产生符合标准的结果，您的程序仍将正常运行。

此选项可能会影响运行时性能和结果的准确度。排除的类别越多，可以使用越快的代码序列。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-domain-exclusion=denormals:sin` 或 `/Qimf-domain-exclusion:denormals:sin`，或 `-fimf-domain-exclusion=extremes:sqrtf` 或 `/Qimf-domain-exclusion:extremes:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

<!-- ==== PAGE 238 ==== -->

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**示例**

考虑函数 `exp2f` 的以下单精度序列：

运算：
`y = exp2f(x)`

准确度：
1.014 ulp

指令数：
4（无修正为 2）

以下显示没有修正的 2 指令序列：

```
vcvtfxpntps2dq  zmm1 {k1}, zmm0, 0x50      // zmm1 <-- rndToInt(2^24 * x)
vexp223ps       zmm1 {k1}, zmm1            // zmm1 <-- exp2(x)
```

但是，上述 2 指令序列无法正确处理 NaN。要正确处理 NaN，必须在上述指令序列之后包含以下修正：

```
vpxord          zmm2, zmm2, zmm2             // zmm2 <-- 0
vfixupnanps     zmm1 {k1}, zmm0, zmm2 {aaaa} // zmm1 <-- QNaN(x) if x is NaN <F>
```

如果未包含 `vfixupnanps` 指令，则该序列正确处理除 NaN 值以外的任何参数。例如，以下选项生成 2 指令序列：

```
-fimf-domain-exclusion=2:exp2f      <- NaNs are excluded (2 corresponds to NaNs)
-fimf-domain-exclusion=6:exp2f      <- NaNs and infinities are excluded (4 corresponds to infinities; 2 + 4 = 6)
-fimf-domain-exclusion=7:exp2f      <- NaNs, infinities, and extremes are excluded (1 corresponds to extremes; 2 + 4 + 1 = 7)
-fimf-domain-exclusion=15:exp2f     <- NaNs, infinities, extremes, and denormals are excluded (8 corresponds to denormals; 2 + 4 + 1 + 8 = 15)
```

如果包含 `vfixupnanps` 指令，则该序列正确处理包括 NaN 值在内的任何参数。例如，以下选项生成 4 指令序列：

```
-fimf-domain-exclusion=1:exp2f      <- only extremes are excluded (1 corresponds to extremes)
-fimf-domain-exclusion=4:exp2f      <- only infinities are excluded (4 corresponds to infinities)
-fimf-domain-exclusion=8:exp2f      <- only denormals are excluded (8 corresponds to denormals)
-fimf-domain-exclusion=13:exp2f     <- only extremes, infinities and denormals are excluded (1 + 4 + 8 = 13)
```

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项

<!-- ==== PAGE 239 ==== -->

- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-max-error, Qimf-max-error

定义数学库函数结果（包括除法和平方根）的最大允许相对误差。

**语法**

Linux 系统：
`-fimf-max-error=ulps[:funclist]`

Windows 系统：
`/Qimf-max-error:ulps[:funclist]`

**参数**

`ulps` 是一个正的浮点数，表示编译器应使用的最大允许相对误差。

数字格式为 `[digits] [.digits] [ { e | E }[sign]digits]`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-max-error=4.0:sin,sinf`（或 `/Qimf-max-error=4.0:sin,sinf`）来同时指定单精度和双精度正弦函数的最大允许相对误差。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-max-error=4.0:/` 或 `/Qimf-max-error:4.0:/`。

**默认**

`-fimf-precision=medium` 或 `/Qimf-precision:medium`

编译器在调用数学库函数时使用中等精度。请注意，其他选项可能会影响精度；详见下文。

**说明**

此选项以 ulps 衡量，定义数学库函数结果的最大允许相对误差。

此选项可能会影响运行时性能和结果的准确度。

<!-- ==== PAGE 240 ==== -->

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-max-error=4.0:sin` 或 `/Qimf-max-error:4.0:sin`，或 `-fimf-max-error=4.0:sqrtf` 或 `/Qimf-max-error:4.0:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

您可以使用三个选项来表示最大相对误差。如下所示：

Linux

- `-fimf-precision`
- `-fimf-max-error`
- `-fimf-accuracy-bits`

Windows

- `/Qimf-precision`
- `/Qimf-max-error`
- `/Qimf-accuracy-bits`

如果指定了这些选项中的多个，则最大相对误差的默认值由命令行上最后指定的一个决定。

如果未指定上述任何选项，则最大相对误差的默认值由以下选项的设置决定：

- `-fp-model`（Linux）或 `/fp`（Windows）

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
<!-- ==== PAGE 241 ==== -->

- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-precision, Qimf-precision

允许您指定编译器在确定使用哪些数学库函数时应使用的准确度（精度）级别。

**语法**

Linux 系统：
`-fimf-precision[=value[:funclist]]`

Windows 系统：
`/Qimf-precision[:value[:funclist]]`

**参数**

`value` 是表示所需准确度的以下值之一：

- `high`：等效于 max-error = 1.0。
- `medium`：等效于 max-error = 4；如果指定了该选项但省略了 `value`，这是默认设置。
- `low`：对于单精度函数，等效于 accuracy-bits = 11；对于双精度函数，等效于 accuracy-bits = 26。

Linux

在上述说明中，max-error 指选项 `-fimf-max-error`；accuracy-bits 指选项 `-fimf-accuracy-bits`。

Windows

在上述说明中，max-error 指选项 `/Qimf-max-error`（Windows*）；accuracy-bits 指选项 `/Qimf-accuracy-bits`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。

如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-precision=high:sin,sinf`（或 `/Qimf-precision:high:sin,sinf`）来同时指定单精度和双精度正弦函数的高精度。

<!-- ==== PAGE 242 ==== -->

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-precision=low:/` 或 `/Qimf-precision:low:/`，以及 `-fimf-precision=low:/f` 或 `/Qimf-precision:low:/f`。

**默认**

medium

编译器在调用数学库函数时使用中等精度。请注意，其他选项可能会影响精度；详见下文。

**说明**

此选项允许您指定编译器在确定使用哪些数学库函数时应使用的准确度（精度）级别。

如果应用程序可以接受降低的准确度，则可以使用此选项来提高运行时性能；或者可以使用它来提高编译器选定的数学库函数的准确度。

一般来说，使用较低的精度可以提高运行时性能，而使用较高的精度可能会降低运行时性能。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-precision=low:sin` 或 `/Qimf-precision:low:sin`，或 `-fimf-precision=high:sqrtf` 或 `/Qimf-precision:high:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

您可以使用三个选项来表示最大相对误差。如下所示：

Linux

- `-fimf-precision`
- `-fimf-max-error`
- `-fimf-accuracy-bits`

Windows

- `/Qimf-precision`
- `/Qimf-max-error`
- `/Qimf-accuracy-bits`

如果指定了这些选项中的多个，则最大相对误差的默认值由命令行上最后指定的一个决定。

如果未指定上述任何选项，则最大相对误差的默认值由以下选项的设置决定：

- `-fp-model`（Linux）或 `/fp`（Windows）

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

<!-- ==== PAGE 243 ==== -->

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fp-model`、`fp` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-use-svml, Qimf-use-svml

指示编译器使用短向量数学库（SVML，Short Vector Math Library）而非 Intel® oneAPI DPC++/C++ Compiler 数学库（LIBM）来实现数学库函数。

**语法**

Linux 系统：
`-fimf-use-svml=value[:funclist]`

Windows 系统：
`/Qimf-use-svml:value[:funclist]`

**参数**

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-use-svmlt=true:sin,sinf`（或 `/Qimf-use-svml:true:sin,sinf`）来指定单精度和双精度正弦函数都应使用 SVML。

<!-- ==== PAGE 244 ==== -->

**默认**

false

数学库函数使用 Intel® oneAPI DPC++/C++ Compiler 数学库实现，尽管其他编译器选项可能赋予编译器使用 LIBM 或 SVML 实现数学库函数的灵活性。

**说明**

此选项指示编译器使用短向量数学库（SVML）实现数学库函数。

Linux

当您指定选项 `-fimf-use-svml=true` 时，所选择的特定 SVML 变体受其他编译器选项（如 `-fimf-precision` 和 `-fp-model`）的影响。

Windows

当您指定选项 `/Qimf-use-svml:true` 时，所选择的特定 SVML 变体受其他编译器选项（如 `/Qimf-precision` 和 `/fp`）的影响。

此选项对在 LIBM 中实现但不在 SVML 中实现的数学库函数没有影响。

在选项 `-fp-model`（Linux）或 `/fp`（Windows）的值安全（value-safe）设置（如 precise）下，此选项会导致数学库函数的准确度略有下降，因为即使高精度的 SVML 函数也不如 LIBM 中的对应函数精确。此外，SVML 函数可能无法准确地引发浮点异常，不维护 errno，并且设计为仅在舍入到最接近偶数（round-to-nearest-even）舍入模式下正确工作。

在 `-fp-model`（Linux）或 `/fp`（Windows）的值安全设置下使用 `-fimf-use-svml=true` 或 `/Qimf-use-svml:true` 的好处是，它可以通过使编译器高效地向量化包含数学库函数调用的循环来显著提高性能。

如果您需要对特定精度的特定数学函数使用 SVML，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sqrtf`，如 `-fimf-use-svml=true:sin` 或 `/Qimf-use-svml:true:sin`，或 `-fimf-use-svml =false:sqrtf` 或 `/Qimf-use-svml:false:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

**注意：** 由于 SVML 函数可能引发意外的浮点异常，请谨慎使用在浮点异常上启用捕获（trapping）的功能。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

<!-- ==== PAGE 245 ==== -->

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fp-model`、`fp` 编译器选项

### fma, Qfma

确定如果目标处理器上存在融合乘加（FMA）指令，编译器是否生成此类指令。

**语法**

Linux 系统：
`-fma`
`-no-fma`

Windows 系统：
`/Qfma`
`/Qfma-`

**参数**

无

**默认**

`-fma` 或 `/Qfma`

如果目标处理器上存在相关指令，编译器会生成融合乘加（FMA）指令。

但是，如果您指定 `-fp-model strict`（Linux*）或 `/fp:strict`（Windows*），但未显式指定 `-fma` 或 `/Qfma`，则默认值为 `-no-fma` 或 `/Qfma-`。

**说明**

此选项确定如果目标处理器上存在融合乘加（FMA）指令，编译器是否生成此类指令。指定 `[Q]fma` 选项时，编译器可以生成 FMA 指令来组合乘法和加法运算。指定 `[Q]fma` 选项的否定形式时，编译器必须生成单独的乘法和加法指令，并进行中间舍入。

除非为选项 `[Q]x`、`-march`（Linux）或 `/arch`（Windows）指定了 CORE-AVX2 或更高设置，否则此选项无效。

**IDE 等效：** 无

**备选选项：** 无

<!-- ==== PAGE 246 ==== -->

**另请参阅**

- `fp-model`、`fp` 编译器选项
- `x`、`Qx` 编译器选项
- `ax`、`Qax` 编译器选项
- `march` 编译器选项
- `arch` 编译器选项

### fp-model, fp

控制浮点计算的语义。

**语法**

Linux 系统：
`-fp-model=keyword`

Windows 系统：
`/fp:keyword`

**参数**

`keyword` 指定要使用的语义。可能的值有：

- `precise`：禁用对浮点数据不是值安全（value-safe）的优化。
- `fast[=1|2]`：启用对浮点数据更激进的优化。如果指定 `fast` 而不带数字，则等效于 `fast=1`。
- `consistent`：禁用对浮点数据不是值安全的优化，禁用收缩（contraction，FMA），并选择在同一架构的不同微架构实现上产生一致结果的数学库函数。
- `strict`：启用 `precise`，禁用收缩（contraction），并启用 `pragma stdc fenv_access`。

**默认**

`-fp-model=fast` 或 `/fp:fast`

编译器对浮点计算使用更激进的优化。

**说明**

此选项控制浮点计算的语义。

浮点（FP）环境是一组控制 FP 机器指令行为并指示当前 FP 状态的寄存器。浮点环境可能包括舍入模式（rounding-mode）控制、异常掩码、清零（flush-to-zero）控制、异常状态标志以及其他与浮点相关的功能。

<!-- ==== PAGE 247 ==== -->

| 选项 | 说明 |
| --- | --- |
| `-fp-model=precise` 或 `/fp:precise` | 指示编译器在实现浮点计算时严格遵守值安全优化。它禁用可能改变浮点计算结果的优化，这是严格符合 ANSI 一致性所必需的。这些语义确保串行代码（包括编译器向量化或自动并行化的代码）浮点计算的可重现性，但可能会降低性能。它们不能确保其他并行代码的值安全性或逐次运行的可重现性。对于固定数量的线程，可以通过 `KMP_DETERMINISTIC_REDUCTION` 环境变量获得 OpenMP* 代码中浮点归约的逐次运行可重现性。有关此环境变量的更多信息，请参阅主题「支持的環境变量」（Supported Environment Variables）。编译器假定默认的浮点环境；您不允许修改它。 |
| `-fp-model=fast[=1|2]` 或 `/fp:fast[=1|2]` | 指示编译器在实现浮点计算时使用更激进的优化。这些优化提高了速度，但可能会影响浮点计算的准确度或可重现性。指定 `fast` 与指定 `fast=1` 相同。设置 `fast=1`（默认值）会识别并支持 NaN 和无穷大值。设置 `fast=2` 则不会；不会使用或产生 NaN 或无穷大值。 |
| `-fp-model=consistent` 或 `/fp:consistent` | 禁用对浮点数据不是值安全的优化，禁用收缩（FMA），并选择在同一架构的不同微架构实现上产生一致结果的数学库函数。有关更多信息，请参阅题为「使用 Intel® 编译器实现浮点结果的一致性」（Consistency of Floating-Point Results using the Intel® Compiler）的文章。 |
| `-fp-model=strict` 或 `/fp:strict` | 指示编译器在实现浮点计算时严格遵守值安全优化，并启用浮点异常语义。这是最严格的浮点模型。编译器不假定默认的浮点环境；您允许修改它。 |

<!-- ==== PAGE 248 ==== -->

如果未指定以下任何选项，`-fp-model` 和 `/fp` 选项决定数学库函数结果（max-error）的最大允许相对误差设置：

- `-fimf-accuracy-bits`（Linux*）或 `/Qimf-accuracy-bits`（Windows*）
- `-fimf-max-error`（Linux）或 `/Qimf-max-error`（Windows）
- `-fimf-precision`（Linux）或 `/Qimf-precision`（Windows）

选项 `-fp-model=fast`（以及 `/fp:fast`）设置选项 `-fimf-precision=medium`（`/Qimf-precision:medium`），而选项 `-fp-model=precise`（以及 `/fp:precise`）则隐含 `-fimf-precision=high`（`/Qimf-precision:high`）。

**注意：** 在 Microsoft* Visual Studio 中，当您创建 Microsoft* Visual C++ 项目时，默认设置选项 `/fp:precise`。它通过禁用某些可能降低性能的优化来设置浮点模型，以提高浮点运算的一致性。要将选项恢复为常规默认值 `/fp:fast`，请将 IDE 项目属性「浮点模型」（Floating Point Model）更改为 Fast。

**IDE 等效：**

Visual Studio
Visual Studio: Code Generation>Floating Point Model
Code Generation>Enable Floating Point Exceptions
Code Generation> Floating Point Expression Evaluation

Eclipse
Eclipse: Floating Point > Floating Point Model

**备选选项：** 无

**另请参阅**

- `O` 编译器选项（特指 `O0`）
- `Od` 编译器选项
- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- 支持的環境变量（Supported Environment Variables）
- 题为「使用 Intel® 编译器实现浮点结果的一致性」（Consistency of Floating-Point Results using the Intel® Compiler）的文章

<!-- ==== PAGE 249 ==== -->

### fp-speculation, Qfp-speculation

指示编译器在浮点运算上以何种模式进行推测（speculate）。

**语法**

Linux 系统：
`-fp-speculation=mode`

Windows 系统：
`/Qfp-speculation:mode`

**参数**

`mode` 是浮点运算的模式。可能的值有：

- `fast`：指示编译器对浮点运算进行推测。
- `safe`：如果推测可能导致浮点异常，则指示编译器禁用推测。
- `strict`：指示编译器禁用对浮点运算的推测。

**默认**

`-fp-speculation=fast` 或 `/Qfp-speculation:fast`

编译器对浮点运算进行推测。这也是启用优化时的行为。

但是，如果您指定不优化（`-O0`），默认值将更改为 `-fp-speculation=safe`（Linux）和 `/Qfp-speculation:safe`（Windows）。

**说明**

此选项指示编译器在浮点运算上以何种模式进行推测。

禁用推测可能会阻止某些包含条件语句的循环被向量化。

**IDE 等效：**

Visual Studio
Visual Studio: Optimization > Floating-Point Speculation

Eclipse
Eclipse: Floating Point > Floating-Point Speculation

**备选选项：** 无

### ftz, Qftz

将非规格化（denormal）结果清零。

<!-- ==== PAGE 250 ==== -->

**语法**

Linux 系统：
`-ftz`
`-no-ftz`

Windows 系统：
`/Qftz`
`/Qftz-`

**参数**

无

**默认**

`-ftz` 或 `/Qftz`

非规格化结果被清零。

除 `O0` 外的每个优化选项 O 级别都会设置 `[Q]ftz`。

**说明**

此选项在应用程序处于渐进下溢（gradual underflow）模式时，将非规格化结果清零。如果非规格化值对应用程序的行为不关键，它可能会提高性能。

`[Q]ftz` 选项在编译时优化期间无效。

`[Q]ftz` 选项设置或重置 FTZ 和 DAZ 硬件标志。如果 FTZ 为 ON，浮点计算产生的非规格化结果将被设置为值零。如果 FTZ 为 OFF，非规格化结果保持不变。如果 DAZ 为 ON，用作浮点指令输入的非规格化值将被视为零。如果 DAZ 为 OFF，非规格化指令输入保持不变。使用 Intel® 64 架构的系统同时具有 FTZ 和 DAZ。

如果您指定选项 `-no-ftz`（Linux）或选项 `/Qftz-`（Windows），则会阻止编译器插入任何可能设置 FTZ 或 DAZ 的代码。

`[Q]ftz` 选项仅在编译主程序时生效。它为进程设置 FTZ/DAZ 模式。初始线程以及该进程随后创建的任何线程将在 FTZ/DAZ 模式下运行。

如果此选项对您程序的数值行为产生不良结果，您可以在命令行中指定 `-no-ftz` 或 `/Qftz-` 关闭 FTZ/DAZ 模式，同时仍然受益于 `O3` 优化。

**注意：** 选项 `[Q]ftz` 是一个性能选项。设置此选项并不保证程序中的所有非规格化数都被清零。该选项仅导致运行时生成的非规格化数被清零。

**IDE 等效：**

Windows
Visual Studio: Optimization > Flush Denormal Results to Zero

<!-- ==== PAGE 251 ==== -->

Linux
Eclipse: Floating-Point > Flush Denormal Results to Zero

**备选选项：** 无

**另请参阅**

- `x`、`Qx` 编译器选项
- 设置 FTZ 和 DAZ 标志（Set the FTZ and DAZ Flags）

### pc, Qpc

启用对浮点有效数字（significand）精度的控制。

**语法**

Linux 系统：
`-pcn`

Windows 系统：
`/Qpcn`

**参数**

`n` 是浮点有效数字精度。可能的值有：

- `32`：将有效数字舍入到 24 位（单精度）。
- `64`：将有效数字舍入到 53 位（双精度）。
- `80`：将有效数字舍入到 64 位（扩展精度）。

**默认**

`-pc80` 或 `/Qpc64`

在 Linux* 系统上，浮点有效数字被舍入到 64 位。

在 Windows* 系统上，浮点有效数字被舍入到 53 位。

**说明**

此选项启用对浮点有效数字精度的控制。

某些浮点算法对有效数字（即浮点值的分数部分）的精度很敏感。例如，像除法和求平方根这样的迭代运算，如果使用此选项降低精度，可以运行得更快。

请注意，更改默认精度控制或舍入模式（例如，通过使用 `[Q]pc32` 选项或由用户干预）可能会影响某些数学函数返回的结果。

**IDE 等效：** 无

**备选选项：** 无

<!-- ==== PAGE 252 ==== -->

## 内联选项（Inlining Options）

本节包含与内联（inlining）相关的编译器选项说明。选项按字母顺序排列。

### fgnu89-inline

指示编译器在 C99 模式下对内联函数使用 C89 语义。

**语法**

Linux 系统：
`-fgnu89-inline`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

**说明**

此选项指示编译器在 C99 模式下对内联函数使用 C89 语义。

**IDE 等效：** 无

**备选选项：** 无

### finline

指示编译器内联使用 `__inline` 声明的函数，并执行 C++ 内联。

**语法**

Linux 系统：
`-finline`
`-fno-inline`

Windows 系统：
无

**参数**

无

<!-- ==== PAGE 253 ==== -->

**默认**

`-fno-inline`

编译器不内联使用 `__inline` 声明的函数。

**说明**

此选项指示编译器内联使用 `__inline` 声明的函数，并执行 C++ 内联。

**IDE 等效：** 无

**备选选项：** 无

### finline-functions

为单文件编译启用函数内联。

**语法**

Linux 系统：
`-finline-functions`
`-fno-inline-functions`

Windows 系统：
无

**参数**

无

**默认**

`-finline-functions`

会发生过程间优化（interprocedural optimizations）。但是，如果您指定 `-O0`，默认值为 OFF（关闭）。

**说明**

此选项为单文件编译启用函数内联。

它使编译器能够对当前源文件内定义的函数的调用执行内联函数展开。

编译器应用启发式方法（heuristic）来执行函数展开。

**IDE 等效：** 无

**备选选项：** 无

### inline-forceinline, Qinline-forceinline

指示编译器将内联例程视为 forceinline。

<!-- ==== PAGE 254 ==== -->

**语法**

Linux 系统：
`-inline-forceinline`

Windows 系统：
`/Qinline-forceinline`

**默认**

OFF（关闭）

编译器对内联例程展开使用默认启发式方法。

**说明**

此选项指示编译器将内联例程视为 forceinline。它强制内联建议内联的函数。

**警告：** 当您使用此选项将 `inline` 的含义更改为 "forceinline" 时，编译器将激进地内联这些函数，因此它可能会耗尽内存并以 "out of memory"（内存不足）消息终止。

**IDE 等效：** 无

**备选选项：** 无

## 输出、调试和预编译头文件选项（Output, Debug, and Precompiled Header Options）

本节包含与输出、调试或预编译头文件（PCH，precompiled headers）相关的编译器选项说明。选项按字母顺序排列。

### c

使编译器仅生成目标文件（object file）而不进行链接。

**语法**

Linux 系统：
`-c`

Windows 系统：
`/c`

**参数**

无

**默认**

OFF（关闭）

会执行链接。

<!-- ==== PAGE 255 ==== -->

**说明**

此选项使编译器仅生成目标文件而不进行链接。生成目标文件后编译停止。

编译器为每个 C 或 C++ 源文件或预处理源文件生成一个目标文件。它还会获取汇编文件并调用汇编器来生成目标文件。

**IDE 等效：** 无

**备选选项：** 无

### debug (Linux*)

启用或禁用调试信息的生成。

**语法**

Linux 系统：
`-debug[=keyword]`

Windows 系统：
无

**参数**

`keyword` 是要生成的调试信息的类型。可能的值有：

- `none`：禁用调试信息的生成。
- `full` 或 `all`：生成完整的调试信息。与指定不带关键字的 `-debug` 相同。
- `minimal`：生成用于调试的行号信息。
- `[no]emit-column`：确定编译器是否生成用于调试的列号信息。
- `extended`：生成完整的调试信息，并同时设置关键字值 `semantic-stepping` 和 `variable-locations`。
- `[no]parallel`：确定编译器是否生成并行调试代码插桩（instrumentations），这些插桩对线程数据共享和可重入调用检测很有用。此关键字只能在 Linux 系统上指定。

有关这些关键字的非默认设置的信息，请参阅「说明」部分。

**默认**

`-debug none`

不生成调试信息。

**说明**

此选项启用或禁用调试信息的生成。

<!-- ==== PAGE 256 ==== -->

默认情况下，启用调试会禁用优化。要同时启用调试和优化，请将 `-debug` 选项与其中一个优化级别选项（`-O3`、`-O2` 或 `-O3`）一起使用。

关键字 `inline-debug-info`、`variable-locations` 和 `extended` 可以相互组合使用。如果组合使用冲突的关键字，命令行上最后指定的一个具有优先权。

| 选项 | 说明 |
| --- | --- |
| `-debug none` | 禁用调试信息的生成。 |
| `-debug full` 或 `-debug all` | 生成完整的调试信息。与指定不带关键字的 `-debug` 相同。 |
| `-debug minimal` | 生成用于调试的行号信息。 |
| `-debug emit-column` | 生成用于调试的列号信息。 |
| `-debug extended` | 设置关键字 `variable-locations`。它还指示编译器在行信息中包含列号。生成完整的调试信息。这是比 `-debug full` 或 `-debug all` 更强大的设置。 |
| `-debug parallel` | 生成线程数据共享和可重入调用检测所需的并行调试代码插桩。对于共享数据和可重入性检测，必须设置选项 `-qopenmp`。 |

在 Linux* 系统上，调试器从可执行文件映像中读取调试信息。因此，信息被写入目标文件，然后由链接器添加到可执行文件中。

**IDE 等效：**

Windows
Visual Studio: None

Linux
Eclipse: Advanced Debugging > Enable Parallel Debug Checks (-debug parallel)
Debug > Enable Expanded Line Number Information (-debug expr-source-pos)

**备选选项：**

对于 `-debug full`、`-debug all` 或 `-debug`：

Linux: `-g`
Windows: `/debug:full`、`/debug:all` 或 `/debug`

**另请参阅**

- `debug`（Windows*）编译器选项
- `qopenmp`、`Qopenmp` 编译器选项

### debug (Windows*)

启用或禁用调试信息的生成。

<!-- ==== PAGE 257 ==== -->

**语法**

Linux 系统：
无

Windows 系统：
`/debug[:keyword]`

**参数**

`keyword` 是要生成的调试信息的类型。可能的值有：

- `none`：禁用调试信息的生成。
- `full` 或 `all`：生成完整的调试信息。
- `minimal`：生成用于调试的行号信息。
- `partial`：已弃用（Deprecated）。生成链接所需的全局符号表信息。
- `[no]expr-source-pos`：确定编译器是否在表达式粒度级别生成源位置信息。
- `[no]inline-debug-info`：确定编译器是否为内联代码生成增强的调试信息。

有关这些关键字的非默认设置的信息，请参阅「说明」部分。

**默认**

`/debug:none`

这是命令行和 IDE 中 release（发布）配置的默认设置。

`/debug:all`

这是 IDE 中 debug（调试）配置的默认设置。

**说明**

此选项启用或禁用调试信息的生成。它被传递给链接器。

默认情况下，启用调试会禁用优化。要同时启用调试和优化，请将 `/debug` 选项与其中一个优化级别选项（`/O3`、`/O2` 或 `/O3`）一起使用。

如果组合使用冲突的关键字，命令行上最后指定的一个具有优先权。

| 选项 | 说明 |
| --- | --- |
| `/debug:none` | 禁用调试信息的生成。 |
| `/debug:full` 或 `/debug:all` | 生成完整的调试信息。它生成对未优化代码进行完整符号化调试所需的符号表信息，以及链接所需的全局符号信息。与指定不带关键字的 `/debug` 相同。 |
| `/debug:minimal` | 生成用于调试的行号信息。 |
| `/debug:partial` | 生成链接所需的全局符号表信息，但不生成调试所需的局部符号表信息。此选项已弃用（deprecated），在 IDE 中不可用。 |

<!-- ==== PAGE 258 ==== -->

| 选项 | 说明 |
| --- | --- |
| `/debug:expr-source-pos` | 在语句粒度级别生成源位置信息。 |
| `/debug:inline-debug-info` | 为内联代码生成增强的调试信息。在内联函数上，（默认情况下）符号与调用方相关联。此选项使内联函数的符号与所调用函数的源代码相关联。 |

**IDE 等效：**

Windows
Visual Studio: Debugging > Enable Expanded Line Number Information (/debug:expr-source-pos)

Linux
Eclipse: None

**备选选项：**

对于 `/debug:all` 或 `/debug`：

Linux: None
Windows: `/Zi`

**另请参阅**

- `debug`（Linux*）编译器选项

### Fa

指定应生成汇编列表文件（assembly listing file）。

**语法**

Linux 系统：
无

Windows 系统：
`/Fa[filename|dir]`

**参数**

`filename` 是汇编列表文件的名称。

`dir` 是文件应放置的目录。它可以包含 `filename`。

**默认**

OFF（关闭）

不生成汇编列表文件。

**说明**

此选项指定应生成汇编列表文件（可选地命名为 `filename`）。

<!-- ==== PAGE 259 ==== -->

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Output Files > ASM List Location

Linux
Eclipse: Output > Generate Assembler Source and Binary Files

**备选选项：**

Linux: `-S`
Windows: `/S`

### fasm-blocks

启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

**语法**

Linux 系统：
`-fasm-blocks`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

编译器允许 GNU*-风格的内联汇编格式。

**说明**

此选项启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

它允许 Microsoft* MASM 风格的内联汇编块，而非 GNU*-风格的内联汇编块。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：**

- `-use-msasm`

<!-- ==== PAGE 260 ==== -->

### Fe

指定构建的程序或动态链接库（dynamic-link library）的名称。

**语法**

Linux 系统：
无

Windows 系统：
`/Fe[[:]filename|dir]`

**参数**

`filename` 是构建的程序或动态链接库的名称。

`dir` 是构建的程序或动态链接库应放置的目录。它可以包含 `file`。

**默认**

OFF（关闭）

文件名称是命令行上第一个带有 .exe 文件扩展名的源文件的名称，因此 `file.f` 变为 `file.exe`。

**说明**

此选项指定构建的程序（.EXE）或动态链接库（.DLL）的名称。

您可以使用此选项为可执行文件指定备用名称。这在编译和链接一组输入文件时特别有用。您可以使用该选项为生成的文件指定一个不同于命令行上第一个输入文件（源文件或目标文件）的名称。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：**

Linux: `-o`
Windows: None

**示例**

在以下示例中，该命令编译并链接三个文件（一个目标文件和两个 C++ 源文件），生成名为 outfile.exe 的可执行文件。

```
prompt> icx /Feoutfile.exe file1.obj file2.cpp file3.cpp
```

未使用 `/Fe` 选项时，此命令生成名为 file1.exe 的可执行文件。

**另请参阅**

- `o` 编译器选项

<!-- ==== PAGE 261 ==== -->

### Fo

指定目标文件的名称。

**语法**

Linux 系统：
请参阅选项 `o`。

Windows 系统：
`/Fo[[:]filename|dir]`

**参数**

`filename` 是目标文件的名称。

`dir` 是目标文件应放置的目录。它可以包含 `filename`。

**默认**

OFF（关闭）

目标文件与第一个源文件同名，文件扩展名为 .obj。

**说明**

此选项指定目标文件的名称。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Output Files > Object File Name

**备选选项：** 无

**另请参阅**

- `o` 编译器选项

### Fp

允许您为预编译头文件（precompiled header file）指定备用路径或文件名。

**语法**

Linux 系统：
无

Windows 系统：
`/Fp{filename|dir}`

<!-- ==== PAGE 262 ==== -->

**参数**

`filename` 是预编译头文件的名称。

`dir` 是预编译头文件应放置的目录。它可以包含 `filename`。

**默认**

OFF（关闭）

除非您指示编译器创建或使用预编译头文件，否则编译器不会创建或使用它们。

**说明**

此选项允许您为预编译头文件指定备用路径或文件名。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Precompiled Headers > Precompiled Header Output File

Linux
Eclipse: None

**备选选项：** 无

### fsystem-debug

启用或禁用系统头文件中声明的调试信息的生成。

**语法**

Linux 系统：
`-fsystem-debug`
`-fno-system-debug`

Windows 系统：
`-fsystem-debug`
`-fno-system-debug`

**参数**

无

**默认**

`-fsystem-debug`

为系统头文件中的声明生成调试信息。

<!-- ==== PAGE 263 ==== -->

**说明**

此选项启用或禁用系统头文件中声明的调试信息的生成。

指定选项 `-fno-system-debug` 可禁用系统头文件中声明的调试信息的生成。此选项可用于减少由 Linux 调试选项 `-g` 或 MSVC 调试选项（如 `/Z7`）生成的调试信息量。

**备选选项：** 无

**示例**

以下显示了如何指定此选项的示例：

```
icpx -fsycl -fsystem-debug test.cpp
icpx -fsycl -g -fno-system-debug test.cpp
```

### fverbose-asm

生成带有编译器注释的汇编列表，包括选项和版本信息。

**语法**

Linux 系统：
`-fverbose-asm`
`-fno-verbose-asm`

Windows 系统：
无

**参数**

无

**默认**

`-fno-verbose-asm`

如果生成了汇编列表文件，其中不出现源代码注释。

**说明**

此选项生成带有编译器注释的汇编列表文件，包括选项和版本信息。

要使用此选项，您还必须指定 `-S`，它会设置 `-fverbose-asm`。

如果您在指定 `-S` 时不想要此默认行为，请指定 `-fno-verbose-asm`。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

<!-- ==== PAGE 264 ==== -->

**备选选项：** 无

**另请参阅**

- `S` 编译器选项

### g

指示编译器在目标文件中生成一定级别的调试信息。

**语法**

Linux 系统：
`-g[n]`

Windows 系统：
请参阅选项 `Zi`、`Z7`、`ZI`。

**参数**

`n` 是要生成的调试信息的级别。可能的值有：

- `0`：禁用符号化调试信息的生成。
- `1`：生成执行堆栈跟踪（stack trace）所需的最少调试信息。
- `2`：生成完整的调试信息。与指定不带 `n` 的 `-g` 相同。
- `3`：生成可能对某些工具有用的额外信息。

**默认**

`-g` 或 `-g2`

编译器生成完整的调试信息。

**说明**

选项 `-g` 指示编译器在目标文件中生成符号化调试信息，这会增加目标文件的大小。

编译器不支持在可汇编文件中生成调试信息。如果您指定此选项，生成的目标文件将包含调试信息，但可汇编文件不会包含。

此选项关闭选项 `-O2`，并使 `-O0` 成为默认值，除非在同一个命令行中显式指定了选项 `-O2`（或更高）。

指定 `-g` 或 `-O0` 选项会设置 `-fno-omit-frame-pointer` 选项。

Linux

对于 C++，如果您使用优化（选项 `-O2` 或更高）编译，并且使用选项 `-g` 启用了调试，则默认启用 `-debug inline-debug-info` 选项。

<!-- ==== PAGE 265 ==== -->

**注意：** 指定选项 `-g` 时，调试信息以 DWARF Version 4 格式生成。某些分析工具的旧版本可能要求使用 `-gdwarf-2` 选项构建应用程序，以确保正确运行。

**IDE 等效：**

Visual Studio
Visual Studio: None

Eclipse
Eclipse: General > Include Debug Information

**备选选项：**

Linux: None
Windows: `/Zi`、`/Z7`、`/ZI`

**另请参阅**

- `gdwarf` 编译器选项
- `Zi`、`Z7`、`ZI` 编译器选项
- `debug`（Linux*）编译器选项

### gdwarf

允许您在生成调试信息时指定 DWARF Version 格式。

**语法**

Linux 系统：
`-gdwarf-n`

Windows 系统：
无

**参数**

`n` 是表示要使用的 DWARF Version 格式的值。可能的值有：

- `2`：使用 DWARF Version 2 格式生成调试信息。
- `3`：使用 DWARF Version 3 格式生成调试信息。
- `4`：使用 DWARF Version 4 格式生成调试信息。
- `5`：使用 DWARF Version 5 格式生成调试信息。

<!-- ==== PAGE 266 ==== -->

**默认**

OFF（关闭）

不生成调试信息。但是，如果指定了编译器选项 `-g`，调试信息将以 DWARF Version 4 格式生成。

**说明**

此选项允许您在生成调试信息时指定 DWARF Version 格式。

请注意，某些分析工具的旧版本可能要求使用 `-gdwarf-2` 选项构建应用程序，以确保正确运行。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `g` 编译器选项

### grecord-gcc-switches

使调用编译器时使用的命令行选项被追加到 DWARF 调试信息中的 DW_AT_producer 属性。

**语法**

Linux 系统：
`-grecord-gcc-switches`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

调用编译器时使用的命令行选项不会被追加到 DWARF 调试信息中的 DW_AT_producer 属性。

**说明**

此选项使调用编译器时使用的命令行选项被追加到 DWARF 调试信息中的 DW_AT_producer 属性。

这些选项以空白分隔彼此以及与编译器版本连接。

**IDE 等效：** 无

<!-- ==== PAGE 267 ==== -->

**备选选项：** 无

### gsplit-dwarf

创建包含 DWARF 调试信息的单独目标文件。

**语法**

Linux 系统：
`-gsplit-dwarf`

Windows 系统：
`-gsplit-dwarf`

**参数**

无

**默认**

OFF（关闭）

不创建包含 DWARF 调试信息的单独目标文件。

**说明**

此选项创建包含 DWARF 调试信息的单独目标文件。它使调试信息在生成的目标（.o）文件和新 DWARF 目标（.dwo）文件之间拆分。

DWARF 目标文件不被链接器使用，因此这减少了链接器必须处理的调试信息量，并产生更小的可执行文件。

要使此选项正确运行，您必须使用 binutils-2.24 或更高版本。要调试生成的可执行文件，您必须使用 gdb-7.6.1 或更高版本。

**注意：** 如果您将拆分后的可执行文件与不支持拆分 DWARF 格式的工具一起使用，则其行为将如同 DWARF 调试信息不存在一样。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

### o

指定输出文件的名称。

<!-- ==== PAGE 268 ==== -->

**语法**

Linux 系统：
`-o filename`

Windows 系统：
请参阅选项 `Fo`。

**参数**

`filename` 是输出文件的名称。`filename` 前的空格是可选的。

**默认**

OFF（关闭）

编译器为输出文件使用默认文件名。

**说明**

此选项按如下方式指定输出文件的名称：

- 如果指定了 `-c`，则指定生成的目标文件的名称。
- 如果指定了 `-S`，则指定生成的汇编列表文件的名称。
- 如果指定了 `-P`，则指定生成的预处理文件的名称。

否则，它指定可执行文件的名称。

**IDE 等效：** 无

**备选选项：**

Linux: None
Windows: `/Fe`

**另请参阅**

- `Fo` 编译器选项
- `Fe` 编译器选项

### S

使编译器仅编译为汇编文件而不进行链接。

**语法**

Linux 系统：
`-S`

Windows 系统：
`/S`

**参数**

无

<!-- ==== PAGE 269 ==== -->

**默认**

OFF（关闭）

执行正常的编译和链接。

**说明**

此选项使编译器仅编译为汇编文件而不进行链接。

在 Linux* 系统上，汇编文件名称具有 .s 后缀。在 Windows* 系统上，汇编文件名称具有 .asm 后缀。

**IDE 等效：**

Windows
Visual Studio: None

Linux
Eclipse: Output Files > Generate Assembler Source File

**备选选项：**

Linux: None
Windows: `/Fa`

**另请参阅**

- `Fa` 编译器选项

### use-msasm

启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

**语法**

Linux 系统：
`-use-msasm`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

编译器允许 GNU*-风格的内联汇编格式。

**说明**

此选项启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

它允许 Microsoft* MASM 风格的内联汇编块，而非 GNU*-风格的内联汇编块。

**IDE 等效：** 无

<!-- ==== PAGE 270 ==== -->

**备选选项：**

- `-fasm-blocks`

### Y-

指示编译器忽略所有其他预编译头文件。

**语法**

Linux 系统：
无

Windows 系统：
`/Y-`

**参数**

无

**默认**

OFF（关闭）

当指定某些编译器选项时，编译器会识别预编译头文件。

**说明**

此选项指示编译器忽略所有其他预编译头文件。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `Yc` 编译器选项
- `Yu` 编译器选项

### Yc

指示编译器创建预编译头文件。

**语法**

Linux 系统：
无

Windows 系统：
`/Yc[filename]`

<!-- ==== PAGE 271 ==== -->

**参数**

`filename` 是 C/C++ 头文件的名称，该头文件通过 `#include` 预处理指令包含在源文件中。

**默认**

OFF（关闭）

除非您指示编译器创建或使用预编译头文件，否则编译器不会创建或使用它们。

**说明**

此选项指示编译器创建预编译头文件（PCH）。它仅支持单源文件编译。

指定 `filename` 时，编译器从 C/C++ 程序中包含到（并包括）指定 C/C++ 头文件的头文件创建预编译头文件。

如果您不指定 `filename`，编译器将编译所有代码，直到源文件末尾，或源文件中出现 `hdrstop` 的位置。生成文件的默认名称是源文件名加上 .pch 扩展名。

此选项不能与 `/Yu` 选项在同一编译中使用。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Precompiled Headers > Precompiled Header File

Linux
Eclipse: None

**备选选项：** 无

**示例**

如果使用了选项 `/Fp`，它将为 PCH 文件命名。考虑以下示例命令：

```
icx /c /Ycheader.h /Fpprecomp foo.cpp
icx /c /Yc /Fpprecomp foo.cpp
```

PCH 文件的名称是 precomp.pch。

如果指定了头文件名称，文件名基于头文件名称。例如：

```
icx /c /Ycheader.h foo.cpp
```

PCH 文件的名称是 header.pch。

如果未指定头文件名称，文件名基于源文件名称。例如：

```
icx /c /Yc foo.cpp
```

PCH 文件的名称是 foo.pch。

<!-- ==== PAGE 272 ==== -->

**另请参阅**

- `Yu` 编译器选项
- `Fp` 编译器选项

### Yu

指示编译器使用预编译头文件。

**语法**

Linux 系统：
无

Windows 系统：
`/Yu[filename]`

**参数**

`filename` 是 C/C++ 头文件的名称，该头文件通过 `#include` 预处理指令包含在源文件中。

**默认**

OFF（关闭）

除非指示编译器使用预编译头文件，否则编译器不会使用它们。

**说明**

此选项指示编译器使用预编译头文件（PCH）。

当所有源文件使用相同的 .pch 文件时，它支持多个源文件。

编译器将头文件之前的所有代码视为已预编译。它跳转到与头文件关联的 `#include` 指令之后，使用 PCH 文件中包含的代码，然后编译 `filename` 之后的所有代码。

如果您不指定 `filename`，编译器将使用名称基于源文件名的 PCH。如果您指定选项 `/Fp`，它将使用该选项指定的 PCH。

指定此选项时，编译器忽略指定文件的 `#include` 语句之前的所有文本，包括声明。

此选项不能与 `/Yc` 选项在同一编译中使用。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Precompiled Headers > Precompiled Header

Linux
Eclipse: None

<!-- ==== PAGE 273 ==== -->

<!-- ==== PAGE 274 ==== -->

- 编译器创建程序数据库 project.pdb。如果在没有项目的情况下编译文件，编译器会创建一个名为 vcx0.pdb 的数据库，其中 x 表示 Visual C++ 的主版本号，例如 vc140.pdb。该文件存储各个目标文件的全部调试信息，并驻留在与项目 makefile 相同的目录中。如果要更改此名称，请使用 `/Fd` 选项。
- 链接器（linker）创建程序数据库 executablename.pdb。该文件存储 .exe 文件的所有调试信息，并驻留在 debug 子目录中。它包含完整的调试信息，包括函数原型，而不仅仅是 vcx0.pdb 中的类型信息。

两个 PDB 文件都支持增量更新（incremental updates）。链接器还会将 .pdb 文件的路径嵌入到它创建的 .exe 或 .dll 文件中。
编译器不支持在可汇编文件中生成调试信息。如果指定这些选项，生成的目标文件将包含调试信息，但可汇编文件不会。
这些选项会关闭 `/O2` 选项，并使 `/Od` 成为默认值，除非在同一命令行中显式指定了 `/O2`（或更高）选项。
有关 `/Z7`、`/Zi` 和 `/ZI` 选项的更多信息，请参阅 Microsoft 文档。

**IDE 等效项（IDE Equivalent）**

- Visual Studio：General > Generate Debug Information
- Eclipse：无

**备用选项（Alternate Options）**

- Linux：`-g`
- Windows：无

另请参阅
- g 编译器选项
- debug（Windows*）编译器选项

## Preprocessor Options（预处理器选项）

本节包含与预处理相关的编译器选项说明。这些选项按字母顺序列出。

### B

指定可用于查找包含文件（include files）、库和可执行文件的目录。

**语法（Syntax）**

- Linux OS：`-Bdir`
- Windows OS：无

<!-- ==== PAGE 275 ==== -->

**参数（Arguments）**

- `dir` — 要使用的目录。如有必要，编译器会在 dir 末尾添加目录分隔符。

**默认（Default）**

- OFF — 编译器在 PATH 环境变量（environment variable）中指定的目录中查找文件。

**说明（Description）**

此选项指定一个可用于查找包含文件、库和可执行文件的目录。
编译器使用 dir 作为前缀。
对于包含文件，dir 转换为 `-I/dir/include`。此命令添加到传递给预处理器（preprocessor）的包含项的前面。
对于库，dir 转换为 `-L/dir`。此命令在添加系统库之前添加到标准 `-L` 包含项的前面。
对于可执行文件，如果 dir 包含工具名称（如 ld 或 as），编译器将使用该工具，而不是默认目录中的工具。
编译器在 dir/include 中查找包含文件，而库文件在 dir 中查找。
在 Linux* 系统上，实现此选项行为的另一种方式是使用环境变量 GCC_EXEC_PREFIX。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### C

在预处理后的源输出中保留注释。

**语法（Syntax）**

- Linux OS：`-C`
- Windows OS：`/C`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 预处理后的源输出中不保留注释。

**说明（Description）**

此选项在预处理后的源输出中放置（或保留）注释。
但预处理指令之后的注释不会被保留。

<!-- ==== PAGE 276 ==== -->

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Keep Comments
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

以下命令使编译器在 prog1.i 预处理文件中保留注释。

- Linux：

```text
icpx -C -P prog1.cpp prog2.cpp
```

- Windows：

```text
icx /C /P prog1.cpp prog2.cpp
```

### D

定义可与可选值关联的宏名称。

**语法（Syntax）**

- Linux OS：`-Dname[=value]`
- Windows OS：`/Dname[=value]`

**参数（Arguments）**

- `name` — 宏的名称。
- `value` — 可选的整数或用双引号分隔的可选字符串；例如 Dname=string。

**默认（Default）**

- OFF — 仅定义默认符号或宏。

**说明（Description）**

定义可与可选值关联的宏名称。此选项等效于 `#define` 预处理器指令。
如果未指定值，则 name 被定义为 "1"。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Preprocessor Definitions

<!-- ==== PAGE 277 ==== -->

- Linux：Eclipse：Preprocessor > Preprocessor Definitions

**备用选项（Alternate Options）**

- 无

**示例（Example）**

要定义名为 SIZE、值为 100 的宏，请输入以下命令：

- Linux：

```text
icpx -DSIZE=100 prog1.cpp
```

- Windows：

```text
icx /DSIZE=100 prog1.cpp
```

如果定义宏但未赋值，编译器默认宏的值为 1。

另请参阅
- 附加预定义宏（Additional Predefined Macros）

### dD, QdD

与 `-dM` 选项相同，但在预处理后的源中输出 `#define` 指令。

**语法（Syntax）**

- Linux OS：`-dD`
- Windows OS：`/QdD`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不输出 `#define` 指令。

**说明（Description）**

与 `-dM` 相同，但在预处理后的源中输出 `#define` 指令。要使用此选项，还必须指定 E 选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### dM, QdM

告诉编译器输出预处理后生效的宏定义。

<!-- ==== PAGE 278 ==== -->

**语法（Syntax）**

- Linux OS：`-dM`
- Windows OS：`/QdM`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器在预处理后不输出宏定义。

**说明（Description）**

此选项告诉编译器输出预处理后生效的宏定义。要使用此选项，还必须指定 E 选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- E 编译器选项

### E

使预处理器将输出发送到 stdout。

**语法（Syntax）**

- Linux OS：`-E`
- Windows OS：`/E`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 预处理后的源文件输出到编译器。

**说明（Description）**

此选项使预处理器将输出发送到 stdout。文件完成预处理后，编译停止。
指定此选项时，编译器的预处理器会展开源模块并将结果写入 stdout。预处理后的源包含 `#line` 指令，编译器使用这些指令来确定源文件和行号。

<!-- ==== PAGE 279 ==== -->

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

要对两个源文件进行预处理并将其写入 stdout，请输入以下命令：

- Linux：

```text
icpx -E prog1.cpp prog2.cpp
```

- Windows：

```text
icx /E prog1.cpp prog2.cpp
```

### EP

使预处理器将输出发送到 stdout，省略 `#line` 指令。

**语法（Syntax）**

- Linux OS：`-EP`
- Windows OS：`/EP`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 预处理后的源文件输出到编译器。

**说明（Description）**

此选项使预处理器将输出发送到 stdout，省略 `#line` 指令。
如果还指定了 P 选项，预处理器将把结果（不含 `#line` 指令）写入文件，而不是 stdout。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Preprocess Suppress Line Numbers
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 280 ==== -->

**示例（Example）**

要在省略 `#line` 指令的情况下预处理到 stdout，请输入以下命令：

- Linux：

```text
icpx -EP prog1.cpp prog2.cpp
```

- Windows：

```text
icx /EP prog1.cpp prog2.cpp
```

### FI

告诉预处理器将指定文件名作为头文件包含。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/FIfilename`

**参数（Arguments）**

- `filename` — 要作为头文件包含的文件名。

**默认（Default）**

- OFF — 编译器使用默认头文件。

**说明（Description）**

此选项告诉预处理器将指定文件名作为头文件包含。
使用 `/FI` 指定的文件在主源文件第一行之前包含到编译中。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Advanced > Forced Include File
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

### H, QH

告诉编译器显示包含文件顺序并继续编译。

**语法（Syntax）**

- Linux OS：`-H`

<!-- ==== PAGE 281 ==== -->

- Windows OS：`/QH`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 照常编译。

**说明（Description）**

此选项告诉编译器显示包含文件顺序并继续编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### I

指定搜索包含文件的附加目录。

**语法（Syntax）**

- Linux OS：`-Idir`
- Windows OS：`/Idir`

**参数（Arguments）**

- `dir` — 用于搜索的附加目录。

**默认（Default）**

- OFF — 搜索默认目录以查找包含文件。

**说明（Description）**

此选项指定搜索包含文件的附加目录。要在命令行上指定多个目录，请为每个目录重复包含选项。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：General > Additional Include Directories
- Linux：Eclipse：Preprocessor > Additional Include Directories

<!-- ==== PAGE 282 ==== -->

**备用选项（Alternate Options）**

- 无

### idirafter

将目录添加到第二个包含文件搜索路径。

**语法（Syntax）**

- Linux OS：`-idirafterdir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 要添加的目录名称。

**默认（Default）**

- OFF — 包含文件搜索路径包括某些默认目录。

**说明（Description）**

此选项将目录添加到第二个包含文件搜索路径（在 `-I` 之后）。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### imacros

允许指定在翻译单元（translation unit）中其他头文件之前包含的头文件。

**语法（Syntax）**

- Linux OS：`-imacros filename`
- Windows OS：无

**参数（Arguments）**

- `filename` — 头文件名称。

**默认（Default）**

- OFF

<!-- ==== PAGE 283 ==== -->

**说明（Description）**

允许指定在翻译单元中其他头文件之前包含的头文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### iprefix

允许指示引用包含头文件的目录的前缀。

**语法（Syntax）**

- Linux OS：`-iprefix prefix`
- Windows OS：无

**参数（Arguments）**

- `prefix` — 要使用的前缀。

**默认（Default）**

- OFF — 不包含前缀。

**说明（Description）**

用于指示引用包含头文件的目录的前缀的选项。将 prefix 与 `-iwithprefix` 选项一起用作前缀。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### iquote

将目录添加到用引号（而非尖括号）包含的文件的包含文件搜索路径前面。

**语法（Syntax）**

- Linux OS：`-iquote dir`
- Windows OS：无

<!-- ==== PAGE 284 ==== -->

**参数（Arguments）**

- `dir` — 要添加的目录名称。

**默认（Default）**

- OFF — 编译器不会将目录添加到包含文件搜索路径前面。

**说明（Description）**

将目录添加到用引号（而非尖括号）包含的文件的包含文件搜索路径前面。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### isystem

指定要添加到系统包含路径开头的目录。

**语法（Syntax）**

- Linux OS：`-isystemdir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 要添加到系统包含路径的目录。

**默认（Default）**

- OFF — 使用默认系统包含路径。

**说明（Description）**

此选项指定要添加到系统包含路径的目录。编译器在搜索 `-I` 编译器选项指定的所有目录之后、搜索标准系统目录之前，在指定目录中查找包含文件。
在 Linux* 系统上，此选项用于与 gcc 兼容。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 285 ==== -->

### iwithprefix

将目录追加到 `-iprefix` 传入的前缀，并将其放在包含目录末尾的包含搜索路径上。

**语法（Syntax）**

- Linux OS：`-iwithprefixdir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 包含目录。

**默认（Default）**

- OFF

**说明（Description）**

此选项将目录追加到 `-iprefix` 传入的前缀，并将其放在包含目录末尾的包含搜索路径上。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### iwithprefixbefore

与 `-iwithprefix` 类似，只是包含目录与 `-I` 命令行包含目录放在同一位置。

**语法（Syntax）**

- Linux OS：`-iwithprefixbeforedir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 包含目录。

**默认（Default）**

- OFF

<!-- ==== PAGE 286 ==== -->

**说明（Description）**

与 `-iwithprefix` 类似，只是包含目录与 `-I` 命令行包含目录放在同一位置。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### M, QM

告诉编译器为每个源文件生成 makefile 依赖行。

**语法（Syntax）**

- Linux OS：`-M`
- Windows OS：`/QM`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不会为每个源文件生成 makefile 依赖行。

**说明（Description）**

此选项告诉编译器根据源文件中找到的 `#include` 行为每个源文件生成 makefile 依赖行。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MD, QMD

预处理并编译，生成包含以 .d 扩展名结尾的依赖信息的输出文件。

**语法（Syntax）**

- Linux OS：`-MD`
- Windows OS：`/QMD`

<!-- ==== PAGE 287 ==== -->

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不生成依赖信息。

**说明（Description）**

预处理并编译，生成包含以 .d 扩展名结尾的依赖信息的输出文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MF, QMF

告诉编译器在文件中生成 makefile 依赖信息。

**语法（Syntax）**

- Linux OS：`-MFfilename`
- Windows OS：`/QMFfilename`

**参数（Arguments）**

- `filename` — 应放置 makefile 依赖信息的文件名。

**默认（Default）**

- OFF — 编译器不会在文件中生成 makefile 依赖信息。

**说明（Description）**

此选项告诉编译器在文件中生成 makefile 依赖信息。要使用此选项，还必须指定 `/QM` 或 `/QMM`。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- QM 编译器选项
- QMM 编译器选项

<!-- ==== PAGE 288 ==== -->

### MG, QMG

告诉编译器为每个源文件生成 makefile 依赖行。

**语法（Syntax）**

- Linux OS：`-MG`
- Windows OS：`/QMG`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不会在文件中生成 makefile 依赖信息。

**说明（Description）**

此选项告诉编译器为每个源文件生成 makefile 依赖行。它与 `/QM` 类似，但将缺失的头文件视为生成的文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- QM 编译器选项

### MM, QMM

告诉编译器为每个源文件生成 makefile 依赖行。

**语法（Syntax）**

- Linux OS：`-MM`
- Windows OS：`/QMM`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不会在文件中生成 makefile 依赖信息。

**说明（Description）**

此选项告诉编译器为每个源文件生成 makefile 依赖行。它与 `/QM` 类似，但不包括系统头文件。

<!-- ==== PAGE 289 ==== -->

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- QM 编译器选项

### MMD, QMMD

告诉编译器生成包含依赖信息的输出文件。

**语法（Syntax）**

- Linux OS：`-MMD`
- Windows OS：`/QMMD`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不生成包含依赖信息的输出文件。

**说明（Description）**

此选项告诉编译器预处理并编译文件，然后生成包含依赖信息的输出文件（扩展名为 .d）。
它与 `/QMD` 类似，但不包括系统头文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MQ, QMQ

更改依赖生成的默认目标规则。

**语法（Syntax）**

- Linux OS：`-MQtarget`
- Windows OS：`/QMQtarget`

<!-- ==== PAGE 290 ==== -->

**参数（Arguments）**

- `target` — 要使用的目标规则。

**默认（Default）**

- OFF — 默认目标规则适用于依赖生成。

**说明（Description）**

此选项更改依赖生成的默认目标规则。它与 `-MT`（和 `/QMT`）类似，但会引用特殊 Make 字符。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MT, QMT

更改依赖生成的默认目标规则。

**语法（Syntax）**

- Linux OS：`-MTtarget`
- Windows OS：`/QMTtarget`

**参数（Arguments）**

- `target` — 要使用的目标规则。

**默认（Default）**

- OFF — 默认目标规则适用于依赖生成。

**说明（Description）**

此选项更改依赖生成的默认目标规则。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### nostdinc++

不要在 C++ 的标准目录中搜索头文件，但搜索其他标准目录。

<!-- ==== PAGE 291 ==== -->

**语法（Syntax）**

- Linux OS：`-nostdinc++`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF

**说明（Description）**

不要在 C++ 的标准目录中搜索头文件，但搜索其他标准目录。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### P

告诉编译器停止编译过程并将结果写入文件。

**语法（Syntax）**

- Linux OS：`-P`
- Windows OS：`/P`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 执行正常编译。

**说明（Description）**

此选项告诉编译器在 C 或 C++ 源文件完成预处理后停止编译过程，并将结果写入按编译器默认文件命名约定命名的文件。
在 Linux 系统上，此选项使预处理器展开源模块并将输出定向到 .i 文件，而不是 stdout。与 `-E` 选项不同，在 Linux 上 `-P` 的输出不包含 `#line` 行号指令。默认情况下，预处理器使用源文件名的前缀加 .i 扩展名创建输出文件名。可以使用 `-o` 选项更改此设置。

<!-- ==== PAGE 292 ==== -->

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Generate Preprocessed File
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- Linux：`-F`
- Windows：无

### TP

告诉编译器将所有源文件或无法识别的文件类型作为 C++ 源文件处理。这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/TP`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器使用默认规则确定文件是否为 C++ 源文件。

**说明（Description）**

此选项告诉编译器将所有源文件或无法识别的文件类型作为 C++ 源文件处理。
这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。Kc++ 的替代选项是 `-x c++`；`/TP` 的替代选项是 `/Tp<file>`。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Advanced > Compile As
- Linux：Eclipse：无

<!-- ==== PAGE 293 ==== -->

**备用选项（Alternate Options）**

- Linux：`-x c++`
- Windows：`/Tp`

### U

取消指定宏当前生效的任何定义。

**语法（Syntax）**

- Linux OS：`-Uname`
- Windows OS：`/Uname`

**参数（Arguments）**

- `name` — 要取消定义的宏名称。

**默认（Default）**

- OFF — 宏定义在取消定义之前一直生效。

**说明（Description）**

此选项取消指定宏当前生效的任何定义。它等效于 `#undef` 预处理指令。
在 Windows 系统上，使用 `/u` 选项取消所有先前定义的预处理器值。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Undefine Preprocessor Definitions
- Linux：Eclipse：Preprocessor > Undefine Preprocessor Definitions

**备用选项（Alternate Options）**

- 无

**示例（Example）**

要取消定义宏，请输入以下命令：

- 在 Windows 系统上：

```text
icx /Uia64 prog1.cpp
```

- 在 Linux 系统上：

```text
icpx -Uia64 prog1.cpp
```

如果尝试取消定义 ANSI C 宏，编译器将发出错误：

```text
invalid macro undefinition: <name of macro>
```

另请参阅

<!-- ==== PAGE 294 ==== -->

### undef

禁用所有预定义宏。

**语法（Syntax）**

- Linux OS：`-undef`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 已定义的宏在取消定义之前一直生效。

**说明（Description）**

此选项禁用所有预定义宏。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### X

从包含文件搜索路径中移除标准目录。

**语法（Syntax）**

- Linux OS：`-X`
- Windows OS：`/X`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 标准目录在包含文件搜索路径中。

**说明（Description）**

此选项从包含文件搜索路径中移除标准目录。
在 Linux* 系统上，指定 `-X`（或 `-noinclude`）可防止编译器在 /usr/include 中搜索 INCLUDE 语句中指定的文件。

<!-- ==== PAGE 295 ==== -->

可以将此选项与 I 选项一起使用，以防止编译器搜索包含文件的默认路径，并指示它使用备用路径。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Ignore Standard Include Path
- Linux：Eclipse：Preprocessor > Ignore Standard Include Path

**备用选项（Alternate Options）**

- Linux：`-nostdinc`
- Windows：无

另请参阅
- I 编译器选项

## Component Control Options（组件控制选项）

本节包含与组件控制相关的编译器选项说明。这些选项按字母顺序列出。

### Qoption

将选项传递给指定工具。

**语法（Syntax）**

- Linux OS：`-Qoption,string,options`
- Windows OS：`/Qoption,string,options`

**参数（Arguments）**

- `string` — 工具的名称。
- `options` — 为指定工具提供的一个或多个以逗号分隔的有效选项。请注意，某些工具可能要求选项出现在引号（" "）内。

**默认（Default）**

- OFF — 不向工具传递选项。

**说明（Description）**

此选项将选项传递给指定工具。
如果参数包含空格或制表符，必须将整个参数括在引号（" "）中。必须用逗号分隔多个参数。
string 可以是以下任一值：

<!-- ==== PAGE 296 ==== -->

- cpp — 表示编译器的预处理器。
- c — 表示 Intel® oneAPI DPC++/C++ Compiler。
- asm — 表示汇编器。
- link — 表示链接器。
- 在 Windows* 系统上，还提供以下值：
- masm — 表示 Microsoft 汇编器。
- 在 Linux* 系统上，还提供以下值：
- as — 表示汇编器。
- gas — 表示 GNU 汇编器。
- ld — 表示加载器（loader）。
- gld — 表示 GNU 加载器。
- lib — 表示附加库。
- crt — 表示链接到可执行文件中的 crt%.o 文件，它们包含执行开始的位置。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

## Language Options（语言选项）

本节包含与语言兼容性、一致性（合规）等相关的编译器选项说明。这些选项按字母顺序列出。

### ansi

启用与 gcc ansi 选项的语言兼容性。

**语法（Syntax）**

- Linux OS：`-ansi`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 对 GNU C++ 的支持强于对 ANSI C 的支持。

**说明（Description）**

此选项启用与 gcc 的 `-ansi` 选项的语言兼容性，并提供与该选项相同级别的 ANSI 标准一致性（合规）。

<!-- ==== PAGE 297 ==== -->

如果需要严格的 ANSI 一致性，请使用 `-strict-ansi` 选项。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Language > ANSI Conformance

**备用选项（Alternate Options）**

- 无

### fno-gnu-keywords

告诉编译器不要将 typeof 识别为关键字。

**语法（Syntax）**

- Linux OS：`-fno-gnu-keywords`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 识别关键字 typeof。

**说明（Description）**

告诉编译器不要将 typeof 识别为关键字。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fno-operator-names

禁用对标准中指定的运算符名称的支持。

**语法（Syntax）**

- Linux OS：`-fno-operator-names`
- Windows OS：无

<!-- ==== PAGE 298 ==== -->

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 支持标准中指定的运算符名称。

**说明（Description）**

此选项禁用对标准中指定的运算符名称的支持。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fno-rtti

禁用对运行时类型信息（RTTI）的支持。

**语法（Syntax）**

- Linux OS：`-fno-rtti`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 启用对运行时类型信息（RTTI）的支持。

**说明（Description）**

此选项禁用对运行时类型信息（RTTI）的支持。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fpermissive

告诉编译器允许不合规的代码。

**语法（Syntax）**

- Linux OS：`-fpermissive`

<!-- ==== PAGE 299 ==== -->

- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不允许不合规的代码。

**说明（Description）**

告诉编译器允许不合规的代码。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fshort-enums

告诉编译器为枚举类型（enumerated types）分配所需数量的字节。

**语法（Syntax）**

- Linux OS：`-fshort-enums`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器为枚举类型分配默认数量的字节。

**说明（Description）**

此选项告诉编译器为枚举类型分配所需数量的字节。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Data > Associate as Many Bytes as Needed for Enumerated Types

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 300 ==== -->

### fsyntax-only, Zs

告诉编译器仅检查语法是否正确。

**语法（Syntax）**

- Linux OS：`-fsyntax-only`
- Windows OS：`/Zs`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 执行正常编译。

**说明（Description）**

此选项告诉编译器仅检查语法是否正确。不生成目标文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### funsigned-char, J

将默认字符类型设置为无符号。

**语法（Syntax）**

- Linux OS：`-funsigned-char`
- Windows OS：`/J`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 默认字符类型为有符号。

**说明（Description）**

此选项将默认字符类型设置为无符号。此选项对显式声明为有符号的字符值没有影响。此选项设置 `_CHAR_UNSIGNED = 1`。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Language > Default Char Unsigned

<!-- ==== PAGE 301 ==== -->

- Linux：Eclipse：Data > Change default char type to unsigned

**备用选项（Alternate Options）**

- 无

### std, Qstd

告诉编译器遵循特定的语言标准（language standard）。

**语法（Syntax）**

- Linux OS：`-std=val`
- Windows OS：
  - `/Qstd:val`
  - `/std:val`（用于 Microsoft* 兼容性）

**参数（Arguments）**

- `val` — 指定要遵循的语言标准。在 Windows* 上，`/Qstd` 选项支持的取值多于 `/std` 选项。`/std` 选项遵循 Microsoft `/std` 选项允许的取值。有关 Microsoft `/std` 选项的最新信息，请参阅 Microsoft 文档。
- 以下取值可在 Linux* 和 Windows* 上指定：

| 取值 | 说明 |
| ---- | ---- |
| c++2b | 启用对 ISO C++ 2023 DIS 标准工作草案（Working Draft）的支持。在 Windows 上，此设置仅受 `/Qstd` 选项支持。 |
| c++20 | 启用对 2020 ISO C++ DIS 标准的支持。 |
| c++17 | 启用对带修订的 2017 ISO C++ 标准的支持。 |
| c++14 | 启用对带修订的 2014 ISO C++ 标准的支持。 |
| c18 和 c17 | 两种设置均启用对 2017 ISO C 标准的支持。在 Windows 上，设置 c18 仅受 `/Qstd` 选项支持。也可以通过取值 iso9899:2017 启用对 c17 的支持。也可以通过取值 iso9899:2018 启用对 c18 的支持。 |
| c11 | 启用对 2011 ISO C 标准的支持。也可以通过取值 iso9899:2011 启用对此标准的支持。 |

- 在 Windows 上，只能为 `/std` 选项指定以下取值：

<!-- ==== PAGE 302 ==== -->

| 取值 | 说明 |
| ---- | ---- |
| c++latest | 启用所有当前已实现的、为下一个草案标准提议的编译器和标准库功能，以及一些进行中和实验性的功能。有关更多详细信息，请参阅 Microsoft 文档。 |

- 以下取值只能为 Linux 指定：

| 取值 | 说明 |
| ---- | ---- |
| c++11 | 启用对带修订的 2011 ISO C++ 标准的支持。 |
| c++98 和 c++03 | 启用对带修订的 1998 ISO C++ 标准的支持。 |
| c2x | 启用对 ISO C2x 标准工作草案的支持。 |
| c99 | 启用对 1999 ISO C 标准的支持。也可以通过取值 iso9899:1999 启用对此标准的支持。 |
| c90 和 c89 | 启用对 1990 ISO C 标准的支持。也可以通过取值 iso9899:1990 启用对此标准的支持。 |
| gnu++2b | 启用对 ISO C++ 2023 DIS 标准工作草案以及 GNU 扩展的支持。 |
| gnu++20 | 启用对 2020 ISO C++ DIS 标准以及 GNU 扩展的支持。 |
| gnu++17 | 启用对带修订的 2017 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu++14 | 启用对带修订的 2014 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu++11 | 启用对带修订的 2011 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu++98 和 gnu++03 | 启用对带修订的 1998 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu2x | 启用对 ISO C2x 标准工作草案以及 GNU 扩展的支持。 |
| gnu18 和 gnu17 | 启用对 2017 ISO C 标准以及 GNU 扩展的支持。 |
| gnu11 | 启用对 2011 ISO C 标准以及 GNU 扩展的支持。 |
| gnu99 | 启用对 1999 ISO C 标准以及 GNU 扩展的支持。 |
| gnu90 和 gnu89 | 启用对 1990 ISO C 标准以及 GNU 扩展的支持。 |

<!-- ==== PAGE 303 ==== -->

**默认（Default）**

- c++17 或 c17 — 对于 C++，编译器遵循 2017 ISO C++ 标准。对于 C，编译器遵循 2017 ISO C 标准。

**说明（Description）**

此选项告诉编译器遵循特定的语言标准。

**IDE 等效项（IDE Equivalent）**

- Visual Studio：Language > C/C++ Language Support
- Eclipse：Language > ANSI Conformance

**备用选项（Alternate Options）**

- 无

### strict-ansi

告诉编译器实现严格的 ANSI 一致性（合规）方言。

**语法（Syntax）**

- Linux OS：`-strict-ansi`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器遵循默认标准。

**说明（Description）**

此选项告诉编译器实现严格的 ANSI 一致性（合规）方言。在 Linux* 系统上，如果需要与 gcc 兼容，请使用 `-ansi` 选项。
此选项设置 fmath-errno 选项，该选项告诉编译器假定程序在调用数学库函数后测试 errno。这会限制优化，因为它使编译器将大多数数学函数视为具有副作用。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

<!-- ==== PAGE 304 ==== -->

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Language > ANSI Conformance

**备用选项（Alternate Options）**

- 无

### vd

启用或抑制 C++ 对象中的隐藏 vtordisp 成员。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/vdn`

**参数（Arguments）**

- `n` — 可能的值：
  - 0：抑制在 C++ 对象中创建隐藏的 vtordisp 成员。
  - 1：在必要时启用 C++ 对象中隐藏的 vtordisp 成员的创建。
  - 2：为所有带虚函数的虚拟基类（virtual base classes）启用隐藏的 vtordisp 成员。在以下情况下建议使用此设置：
    - 虚拟基类中唯一的虚函数（virtual function）是析构函数时
    - 希望确保 dynamic_cast 运算符在部分构造的对象上的正确行为时

**默认（Default）**

- `/vd1` — 编译器在必要时启用 C++ 对象中隐藏的 vtordisp 成员的创建。

**说明（Description）**

此选项启用或抑制 C++ 对象中的隐藏 vtordisp 成员。
这是 Microsoft Visual C++* `/vdn` 选项的兼容选项。有关此编译器选项的完整详细信息，请参阅 Microsoft* 文档。

**IDE 等效项（IDE Equivalent）**

- 无

<!-- ==== PAGE 305 ==== -->

**备用选项（Alternate Options）**

- 无

### vmg

选择编译器用于指向成员的指针（pointers to members）的通用表示形式。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/vmg`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器使用默认规则来表示指向成员的指针。

**说明（Description）**

此选项选择编译器用于指向成员的指针的通用表示形式。如果在定义相应类之前声明指向成员的指针，请使用此选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### x（type 选项）

告诉编译器，`-x type` 之后发现的所有源文件都应识别为特定类型。

**语法（Syntax）**

- Linux OS：`-x type`
- Windows OS：无

**参数（Arguments）**

- `type` — 源文件类型。可能的值：
  - c++：C++ 源文件
  - c++-header：C++ 头文件

<!-- ==== PAGE 306 ==== -->

  - c++-cpp-output：C++ 预处理文件
  - c：C 源文件
  - c-header：C 头文件
  - cpp-output：C 预处理文件
  - assembler：汇编文件
  - assembler-with-cpp：需要预处理的汇编文件
  - none：禁用识别，恢复为文件扩展名。

**默认（Default）**

- OFF — 源文件类型不更改。

**说明（Description）**

告诉编译器，`-x type` 之后发现的所有源文件都应识别为特定类型。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

假设要编译以下扩展名未被编译器识别的 C 和 C++ 源文件：

| 文件名 | 语言 |
| ------ | ---- |
| file1.c99 | C |
| file2.cplusplus | C++ |

并且还要包含这些扩展名已被识别的文件：

| 文件名 | 语言 |
| ------ | ---- |
| file3.c | C |
| file4.cpp | C++ |

以下是命令行调用：

```text
icpx -x c file1.c99 -x c++ file2.cplusplus -x none file3.c file4.cpp
```

### Zc

允许为某些语言功能指定 ANSI C 标准一致性（合规）。

**语法（Syntax）**

- Linux OS：无

<!-- ==== PAGE 307 ==== -->

- Windows OS：`/Zc:arg`

**参数（Arguments）**

- `arg` — 需要标准一致性的语言功能。这些设置与 Microsoft* 对 `/Zc` 选项的设置兼容。有关受支持设置的列表，请参阅本主题「说明」部分中的表格。

**默认（Default）**

- varies — 请参阅本主题「说明」部分中的表格。

**说明（Description）**

此选项允许为某些语言功能指定 ANSI C 标准一致性（合规）。
如果不希望一个或多个设置采用默认行为，必须指定该设置的否定形式。例如，如果不希望 threadSafeInit 的默认行为，应指定 `/Zc:threadSafeInit-`。
下表显示了 `/Zc` 选项支持的 Microsoft 设置。

| /Zc 设置名称 | 说明 |
| ------------ | ---- |
| alignedNew[-] | 启用 C++17 对齐分配（aligned allocation）函数（C++17 默认）。由 `/Zc:alignedNew-` 禁用。 |
| char8_t[-] | 启用 C++2a 的 char8_t。由 `/Zc:char8_t-` 禁用（默认）。 |
| cplusplus[-] | 启用 __cplusplus 预处理器宏来报告受支持的标准。由 `/Zc:cplusplus-` 禁用（默认）。 |
| dllexportInlines[-] | 启用 dllexport/dllimport 类的 dllexport/dllimport 内联成员函数（默认）。由 `/Zc:dllexportInlines-` 禁用。 |
| sizedDealloc[-] | 启用 C++14 指定大小全局释放（sized deallocation）函数（默认）。由 `/Zc:sizedDealloc-` 禁用。 |
| strictStrings[-] | 强制字符串字面量（string literals）的 const 限定。由 `/Zc:strictStrings-` 禁用（默认）。 |
| threadSafeInit[-] | 启用局部静态变量的线程安全（thread-safe）初始化（默认）。由 `/Zc:threadSafeInit-` 禁用。 |
| trigraphs[-] | 启用三字符组（trigraph）字符序列。由 `/Zc:trigraphs-` 禁用（默认）。 |
| twoPhase[-] | 启用模板中的两阶段名称查找（two-phase name lookup）。由 `/Zc:twoPhase-` 禁用（默认）。 |

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Language > Treat wchar_t as Built-in Type / Force Conformance In For Loop Scope；Language > Enforce type conversion rules (rvalueCast)

<!-- ==== PAGE 308 ==== -->

- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

### Zg

告诉编译器生成函数原型。这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/Zg`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不创建函数原型。

**说明（Description）**

此选项告诉编译器生成函数原型。
这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。没有替代选项。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### Zp

指定结构体在字节边界上的对齐。

**语法（Syntax）**

- Linux OS：`-Zp[n]`
- Windows OS：`/Zp[n]`

<!-- ==== PAGE 309 ==== -->

**参数（Arguments）**

- `n` — 字节大小边界。可能的值是 1、2、4、8 或 16。

**默认（Default）**

- Zp16 — 结构体在 16 边界或自然对齐它们的边界上对齐。

**说明（Description）**

此选项指定结构体在字节边界上的对齐。
如果不指定 n，则得到 Zp16。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Code Generation > Struct Member Alignment
- Linux：Eclipse：Data > Structure Member Alignment

**备用选项（Alternate Options）**

- 无

## Data Options（数据选项）

本节包含与数据处理相关的编译器选项说明。这些选项按字母顺序列出。

### fcommon

确定编译器是否将公共符号（common symbol）视为全局定义。

**语法（Syntax）**

- Linux OS：
  - `-fcommon`
  - `-fno-common`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- `-fcommon` — 编译器不将公共符号视为全局定义。

**说明（Description）**

此选项确定编译器是否将公共符号视为全局定义，并在编译时为每个符号分配内存。

<!-- ==== PAGE 310 ==== -->

`-fno-common` 选项告诉编译器将公共符号视为全局定义。使用此选项时，公共变量只能在一个模块中声明；否则，多个定义符号将导致链接时（link time）错误。
通常，没有初始化器且没有 extern 或 static 关键字的文件作用域声明 "int i;" 表示为公共符号。这样的符号被视为外部引用（external reference）。但是，如果其他编译单元没有该名称的全局定义，链接器会为其分配内存。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Data > Allow gprel Addressing of Common Data Variables

**备用选项（Alternate Options）**

- 无

### fkeep-static-consts, Qkeep-static-consts

告诉编译器保留源中未引用的变量的分配。

**语法（Syntax）**

- Linux OS：
  - `-fkeep-static-consts`
  - `-fno-keep-static-consts`
- Windows OS：
  - `/Qkeep-static-consts`
  - `/Qkeep-static-consts-`

**参数（Arguments）**

- 无

**默认（Default）**

- `-fno-keep-static-consts` 或 `/Qkeep-static-consts-` — 如果变量在例程中从未被引用，则丢弃该变量，除非优化被 `-O0`（Linux*）或 `/Od`（Windows*）选项禁用。

**说明（Description）**

此选项告诉编译器保留源中未引用的变量的分配。
启用优化时，否定形式有助于减少静态数据的内存使用。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 311 ==== -->

### fmaintain-32-byte-stack-align, Qmaintain-32-byte-stack-align

告诉编译器：对于具有外部链接（external linkage）的函数，如果栈对齐不确定，则重新对齐栈到 32 字节，并对其余函数保持 32 字节对齐。

**语法（Syntax）**

- Linux OS：
  - `-fmaintain-32-byte-stack-align`
  - `-fno-maintain-32-byte-stack-align`
- Windows OS：
  - `/Qmaintain-32-byte-stack-align`
  - `/Qmaintain-32-byte-stack-align-`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 除非指定了影响栈对齐的选项，否则编译器假定系统对齐。

**说明（Description）**

此选项告诉编译器：对于具有外部链接的函数，如果栈对齐不确定，则重新对齐栈到 32 字节，并对其余函数保持 32 字节对齐。
如果指定 Clang 选项 `-mstack-alignment` 或 `-mstackrealign`，则不应使用此选项。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fmath-errno

告诉编译器在调用标准数学库函数后可以可靠地测试 errno。

**语法（Syntax）**

- Linux OS：
  - `-fmath-errno`
  - `-fno-math-errno`

<!-- ==== PAGE 312 ==== -->

- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- `-fno-math-errno` — 编译器假定程序在调用标准数学库函数后不测试 errno。

**说明（Description）**

此选项告诉编译器假定程序在调用数学库函数后测试 errno。这会限制优化，因为它使编译器将大多数数学函数视为具有副作用。
`-fno-math-errno` 选项告诉编译器假定程序在调用数学库函数后不测试 errno。这通常允许编译器生成更快的代码。依赖 IEEE 异常而不是 errno 来检测错误的浮点（floating-point）代码可以安全地使用此选项来提高性能。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fpack-struct

指定结构体成员应紧凑打包。

**语法（Syntax）**

- Linux OS：`-fpack-struct`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF

**说明（Description）**

指定结构体成员应紧凑打包。

注意：使用此选项可能导致代码无法与标准（系统）C 和 C++ 库一起使用。

<!-- ==== PAGE 313 ==== -->

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- Linux：`-Zp1`
- Windows：无

### fpic

确定编译器是否生成位置无关代码（position-independent code）。

**语法（Syntax）**

- Linux OS：
  - `-fpic`
  - `-fno-pic`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- `-fno-pic` — 编译器不生成位置无关代码。

**说明（Description）**

此选项确定编译器是否生成位置无关代码。
`-fpic` 选项指定完全符号抢占（full symbol preemption）。全局符号定义以及全局符号引用都获得默认（即可抢占）可见性，除非明确指定其他可见性。
构建共享库（shared object）时必须使用 `-fpic` 选项。
此选项也可以指定为 `-fPIC`。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Code Generation > Generate Position Independent Code

**备用选项（Alternate Options）**

- 无

### fpie

告诉编译器生成位置无关代码。生成的代码只能链接到可执行文件中。

<!-- ==== PAGE 314 ==== -->

**语法（Syntax）**

- Linux OS：`-fpie`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不为仅可执行文件的对象生成位置无关代码。

**说明（Description）**

此选项告诉编译器生成位置无关代码。它与 `-fpic` 类似，但 `-fpie` 生成的代码只能链接到可执行文件中。
由于对象链接到可执行文件中，此选项可以对某些符号引用进行更好的优化。
为确保可执行文件的运行时库正确设置，还应在链接命令行上向编译器驱动程序指定 `-pie` 选项。
`-fpie` 选项也可以指定为 `-fPIE`。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- fpic 编译器选项
- pie 编译器选项

### fstack-protector

启用或禁用栈溢出安全检查。

**语法（Syntax）**

- Linux OS：
  - 无
  - `-fno-stack-protector[-keyword]`
- Windows OS：无

**参数（Arguments）**

- `keyword` — 可能的值：

<!-- ==== PAGE 315 ==== -->

  - strong：指定 `-fstack-protector-strong` 选项时，为具有任何类型缓冲区的例程启用栈溢出安全检查。
  - all：指定 `-fstack-protector-all` 选项时，为每个例程启用栈溢出安全检查。
  - 如果未指定 `-keyword`，则 `-fstack-protector` 选项为具有字符串缓冲区的例程启用栈溢出安全检查。

**默认（Default）**

- `-fno-stack-protector`、`-fno-stack-protector-strong` — 不为相关例程启用栈溢出安全检查。
- `-fno-stack-protector-all` — 不为任何例程启用栈溢出安全检查。

**说明（Description）**

此选项为某些（或所有）例程启用或禁用栈溢出安全检查。当程序在执行栈的变量中存储的数据多于分配给该变量的数据时，就会发生栈溢出。写入超出字符串缓冲区末尾或使用超出数组边界的索引可能导致栈溢出和安全违规。
`-fstack-protector` 选项用于与 gcc 兼容。如果 gcc/glibc 实现可用，则使用它；否则，使用 Intel 实现。
有关此功能的 Intel 专用版本，请参阅 `-fstack-security-check` 选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- fstack-security-check 编译器选项
- GS 编译器选项

### fstack-security-check

确定编译器是否生成检测某些缓冲区越界（buffer overrun）的代码。

**语法（Syntax）**

- Linux OS：
  - `-fstack-security-check`
  - `-fno-stack-security-check`
- Windows OS：无

**参数（Arguments）**

- 无

<!-- ==== PAGE 316 ==== -->

**默认（Default）**

- `-fno-stack-security-check` — 编译器不检测缓冲区越界。

**说明（Description）**

此选项确定编译器是否生成检测某些覆盖返回地址的缓冲区越界的代码。这是利用不强制执行缓冲区大小限制的代码的常见技术。
此选项始终使用 Intel 实现。
有关此功能的 gcc 兼容版本，请参阅 fstack-protector 选项。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- Linux：无
- Windows：`/GS`

另请参阅
- fstack-protector 编译器选项
- GS 编译器选项

### fvisibility

指定全局符号的默认可见性（visibility），或声明、函数、变量中符号的可见性。

**语法（Syntax）**

- Linux OS：
  - `-fvisibility=arg`
  - `-fvisibility-global-new-delete-hidden`
  - `-fvisibility-inlines-hidden`
  - `-f[no]visibility-inlines-hidden-static-local-var`
  - `-fvisibility-ms-compat`
- Windows OS：无

**参数（Arguments）**

- `arg` — 指定可见性设置。可能的值：
<!-- ==== PAGE 317 ==== -->

### fvisibility

指定全局符号的默认可见性，或声明、函数或变量中符号的可见性。

语法

- Linux 操作系统：
  - `-fvisibility=arg`
  - `-fvisibility-global-new-delete-hidden`
  - `-fvisibility-inlines-hidden`
  - `-f[no]visibility-inlines-hidden-static-local-var`
  - `-fvisibility-ms-compat`
- Windows 操作系统：
  - 无

参数

`arg`

指定可见性设置。可能的值有：

- `default`
  - 将可见性设置为 default。符号在此共享对象（shared object）外部可见。
  - 这意味着其他组件可以引用该符号，并且该符号定义可以被另一组件中同名的定义覆盖（preempted）。
- `hidden`
  - 将可见性设置为 hidden。符号在此共享对象外部不可见。
  - 这意味着其他组件不能直接引用该符号。
- `internal`
  - 与指定 `hidden` 相同。
- `protected`
  - 将可见性设置为 protected。符号可被动态链接器（dynamic linker）看到，但始终在此共享对象内动态解析。
  - 这意味着其他组件可以引用该符号，但不能被另一组件中同名的定义覆盖。
  - 并非所有目标平台都支持此值。

默认

`-fvisibility=default`

编译器将符号的可见性设置为 default。

说明

此选项指定全局符号的默认可见性（语法 `-fvisibility=arg`），或声明、函数或变量中符号的可见性。

下表显示了受支持的 `-fvisibility` 选项：

| 选项 | 说明 |
| ---- | ---- |
| `-fvisibility=arg` | 为所有全局声明设置符号的可见性。如上文「参数」中所述，arg 可以是以下值之一：hidden、internal、default、protected。 |
| `-fvisibility-global-new-delete-hidden` | 为全局 C++ `operator new` 和 `delete` 声明设置 hidden 可见性。 |
| `-fvisibility-inlines-hidden` | 默认情况下为内联 C++ 成员函数设置 hidden 可见性。 |
| `-fvisibility-inlines-hidden-static-local-var` / `-fno-visibility-inlines-hidden-static-local-var` | 启用 `-fvisibility-inlines-hidden` 时，内联 C++ 成员函数中的静态变量默认也会被赋予 hidden 可见性。要禁用选项 `-fvisibility-inlines-hidden-static-local-var`，请指定选项 `-fno-visibility-inlines-hidden-static-local-var`。 |
| `-fvisibility-ms-compat` | 为全局类型设置 default 可见性，并为全局函数和变量设置 hidden 可见性。 |

<!-- ==== PAGE 318 ==== -->

如果在命令行上多次指定 `-fvisibility` 选项，则以最后一次指定的设置为准。

以下显示了可见性设置的优先级（从最大可见性到最小可见性）：

- `default`
- `protected`
- `hidden`

注意：
还支持 Clang 的 fvisibility 选项。有关这些选项的更多信息，请参阅 Clang 文档。

IDE 等效选项

无

替代选项

无

### fzero-initialized-in-bss、Qzero-initialized-in-bss

确定编译器是否将显式初始化为零的任何变量放入 DATA 段。

语法

- Linux 操作系统：
  - `-fzero-initialized-in-bss`
  - `-fno-zero-initialized-in-bss`
- Windows 操作系统：
  - `/Qzero-initialized-in-bss`
  - `/Qzero-initialized-in-bss-`

参数

无

默认

`-fno-zero-initialized-in-bss` 或 `/Qzero-initialized-in-bss-`

显式初始化为零的变量放在 BSS 段中。这可以节省生成代码中的空间。

说明

此选项确定编译器是否将显式初始化为零的任何变量放入 DATA 段。

如果指定选项 `-fno-zero-initialized-in-bss`（Linux*）或 `/Qzero-initialized-in-bss-`（Windows*），编译器会将初始化为零的变量放入 DATA 段。

<!-- ==== PAGE 319 ==== -->

IDE 等效选项

- Windows
  - Visual Studio: 无
- Linux
  - Eclipse: Data > Disable Placement of Zero-Initialized Variables in .bss - place in .data instead

替代选项

无

### GA

启用对某些线程局部存储（thread-local storage，TLS）变量的更快访问。

语法

- Linux 操作系统：
  - `-ftls-model=local-exec`
- Windows 操作系统：
  - `/GA`

参数

无

默认

OFF

采用默认的 TLS 变量访问方式。

说明

此选项启用对某些线程局部存储（TLS）变量的更快访问。当您使用此选项编译主可执行文件（.EXE）程序时，它可以更快地访问使用 `__declspec(thread)` 声明说明符声明的 TLS 变量。

请注意，如果您使用此选项编译 .DLL，可能会发生程序错误。

选项 `-ftls-model=local-exec` 是 Clang 选项。有关此选项的更多信息，请参阅 Clang 文档。

IDE 等效选项

- Windows
  - Visual Studio: Optimization > Optimize for Windows Applications
- Linux
  - Eclipse: 无

替代选项

无

<!-- ==== PAGE 320 ==== -->

### Gs

允许您控制调用或不调用堆栈检查例程的阈值。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/Gs[n]`

参数

`n`

是本地变量和编译器临时变量在激活堆栈检查之前可以占用的字节数。这称为阈值。

默认

`/Gs`

对于需要超过 4KB（4096 字节）堆栈空间的例程，会发生堆栈检查。如果您不指定 n，这也是默认值。

说明

此选项允许您控制调用或不调用堆栈检查例程的阈值。如果例程的本地堆栈分配超过阈值（n），编译器会在例程的前言（prologue）中插入 `__chkstk()` 调用。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 321 ==== -->

### GS

告诉编译器提供完整的堆栈安全检查级别。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/GS`
  - `/GS-`

参数

无

默认

`/GS-`

编译器不检测缓冲区溢出。

说明

此选项告诉编译器提供完整的堆栈安全检查级别。

添加此选项是为了与 Microsoft 兼容。有关选项 `/GS` 的更多详细信息，请参阅 Microsoft 文档。

IDE 等效选项

- Visual Studio
  - Visual Studio: Code Generation > Security Check
- Eclipse
  - Eclipse: 无

替代选项

- SYCL: 无
- C++: Linux: `-fstack-security-check`
- C++: Windows: 无

另请参阅

- `fstack-security-check` 编译器选项
- `fstack-protector` 编译器选项

### mcmodel

告诉编译器使用特定的内存模型来生成代码和存储数据。

语法

- Linux 操作系统：
  - `-mcmodel=mem_model`
- Windows 操作系统：
  - 无

参数

`mem_model`

是要使用的内存模型。可能的值有：

- `small`
  - 告诉编译器将代码和数据限制在地址空间的前 2GB 内。对代码和数据的所有访问都可以使用指令指针（Instruction Pointer，IP）相对寻址完成。

<!-- ==== PAGE 322 ==== -->

- `medium`
  - 告诉编译器将代码限制在前 2GB 内；对数据不施加内存限制。对代码的访问可以使用 IP 相对寻址，但对数据的访问必须使用绝对寻址。
- `large`
  - 对代码或数据不施加内存限制。对代码和数据的所有访问都必须使用绝对寻址。

默认

`-mcmodel=small`

在使用 Intel® 64 架构的系统上，编译器将代码和数据限制在地址空间的前 2GB 内。可以使用指令指针（IP）相对寻址来访问代码和数据。

说明

此选项告诉编译器使用特定的内存模型来生成代码和存储数据。它会影响代码大小和性能。如果您的程序具有总大小小于 2GB 的全局数据和静态数据，则 `-mcmodel=small` 就足够了。大于 2GB 的全局数据和静态数据需要 `-mcmodel=medium` 或 `-mcmodel=large`。无论 `-mcmodel` 的设置如何，都可以分配大于 2GB 的内存。

IP 相对寻址只需要 32 位，而绝对寻址需要 64 位。IP 相对寻址速度稍快。因此，small 内存模型对性能的影响最小。

注意：
此内容不适用于 SYCL。

当您指定选项 `-mcmodel=medium` 或 `-mcmodel=large` 时，它会设置选项 `-shared-intel`。这可确保使用 Intel 运行时库的正确动态版本。

如果在设置了 `-mcmodel=medium` 或 `-mcmodel=large` 的同时指定选项 `-static-intel`，将显示错误。

IDE 等效选项

无

替代选项

无

示例

以下示例演示如何使用 `-mcmodel` 进行编译：

此内容不适用于 SYCL。

```
icx -shared-intel -mcmodel=medium -o prog prog.c
```

另请参阅

- `shared-intel` 编译器选项
- `fpic` 编译器选项

<!-- ==== PAGE 323 ==== -->

### Qlong-double

更改 `long double` 数据类型的默认大小。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/Qlong-double`

参数

无

默认

OFF

`long double` 数据类型的默认大小为 64 位。

说明

此选项将 `long double` 数据类型的默认大小更改为 80 位。

但是，该数据类型的对齐要求是 16 字节，并且其大小必须是对齐的倍数，因此 Windows* 上 `long double` 的大小也是 16 字节。16 字节空间中只有较低的 10 个字节（80 位）会存储有效数据。

注意：
在 Windows* 平台上使用 `Qlong-double` 命令行选项要求，任何使用双扩展精度浮点类型（FP80）的源代码必须与未考虑或不支持使用它们的源代码仔细隔离。使用此选项时，对 FP80 值的大小或布局做出假设或有要求的源代码可能会在编译时、链接时或运行时遇到各种失败。

Microsoft* C 标准库和 Microsoft* C++ 标准模板库不支持 FP80 数据类型。在任何您想使用此选项的情况下，请咨询您的库供应商，以确定他们是否支持 FP80 数据类型格式。

例如，Microsoft* 编译器和 Microsoft* 提供的库例程（例如 `printf` 或 `long double` 数学函数）不支持 80 位浮点值，不应从使用 `Qlong-double` 命令行选项编译的代码中调用。

从 Microsoft Visual Studio 2019 版本 16.10 开始，在直接或间接包含 `<complex>` 头文件、`<xutility>` 头文件或 `<cmath>` 头文件的程序中将选项 `/std:c++latest` 与 `/Qlong-double` 一起使用时，可能会遇到编译错误。有关示例，请参阅下面的「示例」部分。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 324 ==== -->

示例

在上面的「注意」中，我们提到了在直接或间接包含 `<complex>`、`<xutility>` 或 `<cmath>` 头文件的程序中将选项 `/std:c++latest` 与 `/Qlong-double` 一起使用的问题。以下显示了此问题的一个示例：

```
#include <iostream>
#include <complex>
int main()
{long double ld2 = 1256789.98765432106L;int iNan = isnan(ld2);std::cout << "Hello World!\n"; }
ksh-3.2$ icx -c -EHsc -GR    -std:c++latest /Qlong-double /MD  test1.cpp
test1.cpp
c:/Program files (x86)/Microsoft Visual Studio/2019/Professional/VC/Tools/MSVC/14.29.30133/
include\xutility(5971,24): error:
      no matching function for call to '_Bit_cast'
    const auto _Bits = _Bit_cast<_Uint_type>(_Xx);
                       ^
c:/Program files (x86)/Microsoft Visual Studio/2019/Professional/VC/Tools/MSVC/14.29.30133/
include\xutility(6014,12): note:
      in instantiation of function template specialization
      'std::_Float_abs_bits<long double, 0>' requested here
    return _Float_abs_bits(_Xx) < _Traits::_Shifted_exponent_mask;
           ^
c:/Program files (x86)/Microsoft Visual Studio/2019/Professional/VC/Tools/MSVC/14.29.30133/
include\cmath(1239,31): note:
      in instantiation of function template specialization 'std::_Is_finite<long
      double, 0>' requested here
    const bool _T_is_finite = _Is_finite(_ArgT);
                              ^
c:/Program files (x86)/Microsoft Visual Studio/2019/Professional/VC/Tools/MSVC/14.29.30133/
include\cmath(1324,12): note:
      in instantiation of function template specialization
      'std::_Common_lerp<long double>' requested here
    return _Common_lerp(_ArgA, _ArgB, _ArgT);
           ^
c:/Program files (x86)/Microsoft Visual Studio/2019/Professional/VC/Tools/MSVC/14.29.30133/
include\xutility(66,36): note:
      candidate template ignored: requirement
      'conjunction_v<std::integral_constant<bool, false>,
      std::is_trivially_copyable<unsigned long long>,
      std::is_trivially_copyable<long double>>' was not satisfied [with _To =
      _Uint_type, _From = long double]
_NODISCARD _CONSTEXPR_BIT_CAST _To _Bit_cast(const _From& _Val) noexcept {
```

## 编译器诊断选项

本部分包含与编译器诊断（diagnostics）相关的编译器选项的说明。它们按字母顺序列出。

<!-- ==== PAGE 325 ==== -->

### qunknown-option-as-warning

告诉编译器将 Linux* 上未知的编译器选项视为警告而不是错误。

语法

- Linux 操作系统：
  - `-qunknown-option-as-warning`
  - `-qno-unknown-option-as-warning`
- Windows 操作系统：
  - 无

参数

无

默认

`-qno-unknown-option-as-warning`

在 Linux 上遇到未知编译器选项时，编译器会发出诊断错误。

说明

此选项告诉编译器将 Linux 上未知的编译器选项视为警告而不是错误。

如果指定了 `qno-unknown-option-as-warning`，则 Linux 上未知的编译器选项将被视为错误。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

示例

以下显示了命令行中的未知编译器选项：

```
icpx -qunknown-option-as-warning -fbad-opt file.cpp
```

在这种情况下，编译器将发出以下诊断信息：

```
icpx: warning: unknown argument ignored: '-fbad-opt' [-Wunknown-argument]
```

### w

禁用所有警告消息。

语法

- Linux 操作系统：
  - `-w`
- Windows 操作系统：
  - `/w`

<!-- ==== PAGE 326 ==== -->

参数

无

默认

OFF

默认的警告消息已启用。

说明

此选项禁用所有警告消息。

IDE 等效选项

- Windows
  - Visual Studio: General > Warning Level
- Linux
  - Eclipse: General > Warning Level

替代选项

- Linux: 无
- Windows: `/W0`

### W

指定编译器生成的诊断消息的级别。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/Wn`

参数

`n`

是要生成的诊断消息的级别。可能的值有：

- `0`
  - 启用错误诊断。禁用警告诊断。
- `1`
  - 启用警告和错误诊断。
- `2`
  - 启用警告和错误诊断。在 Linux* 系统上，还会启用其他警告。在 Windows* 系统上，此设置等效于级别 1（n = 1）。
- `3`
  - 启用 remark、警告和错误诊断。还会启用级别 2（n = 2）以上的其他警告。建议将此级别用于生产环境。

<!-- ==== PAGE 327 ==== -->

- `4`
  - 启用级别 3（n = 3）的所有警告，加上信息性警告和 remark，在大多数情况下可以安全地忽略。此值仅在 Windows* 系统上可用。
- `5`
  - 启用所有 remark、警告和错误诊断。此设置产生最多的诊断消息。此值仅在 Windows* 系统上可用。

默认

n=1

编译器显示警告和错误诊断。

说明

此选项指定编译器生成的诊断消息的级别。

在 Windows 系统上，选项 `/W4` 等效于选项 `/Wall`。

`/Wn` 和 `Wall` 选项可以相互覆盖。命令行上最后指定的选项优先。

IDE 等效选项

- Windows
  - Visual Studio: General > Warning Level

替代选项

无

另请参阅

- `Wall` 编译器选项

<!-- ==== PAGE 328 ==== -->

### Wabi

确定在生成的代码不符合 C++ ABI（应用二进制接口，Application Binary Interface）时是否发出警告。

语法

- Linux 操作系统：
  - `-Wabi`
  - `-Wno-abi`
- Windows 操作系统：
  - `/Wabi`
  - `/Wno-abi`

参数

无

默认

`Wno-abi`

当生成的代码不符合 C++ ABI 时，不发出警告。

说明

此选项确定在生成的代码不符合 C++ ABI 时是否发出警告。

IDE 等效选项

无

替代选项

无

### Wall

启用警告和错误诊断。

语法

- Linux 操作系统：
  - `-Wall`
- Windows 操作系统：
  - `/Wall`

参数

无

默认

OFF

仅启用默认的警告诊断。

说明

此选项启用许多警告和错误诊断。

在 Windows* 系统上，此选项等效于 `/W4` 选项。它启用级别 3 的所有警告，加上信息性警告和 remark。

但是，在 Linux* 系统上，此选项类似于 gcc 选项 `-Wall`。它显示所有错误以及 gcc 选项 `-Wall` 通常报告的部分警告。如果要显示所有警告，请指定 `-w2` 或 `-w3` 选项。

`Wall`、`-wn` 和 `/Wn` 选项可以相互覆盖。命令行上最后指定的选项优先。

IDE 等效选项

无

替代选项

无

另请参阅

- `W` 编译器选项

<!-- ==== PAGE 329 ==== -->

### Wcheck-unicode-security

确定编译器是否执行 Unicode 漏洞（vulnerabilities）的源代码检查。

语法

- Linux 操作系统：
  - `-Wcheck-unicode-security`
  - `-Wno-check-unicode-security`
- Windows 操作系统：
  - `/Wcheck-unicode-security`
  - `/Wno-check-unicode-security`

参数

无

默认

`Wno-check-unicode-security`

编译器不执行 Unicode 漏洞的源代码检查。

说明

此选项确定编译器是否执行 Unicode 漏洞的源代码检查。

选项 `Wcheck-unicode-security` 启用 Unicode 检查。编译器将检测并警告可通过使用双向格式代码（bi-directional formatting codes）、字符串中的零宽度字符（zero-width characters）以及在标识符中使用零宽度字符和同形异义字（homoglyphs）来利用的 Unicode 结构。

选项 `Wno-check-unicode-security` 禁用 Unicode 检查。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

- Windows
  - Visual Studio: DPC++: DPC++ > Diagnostics > Check Unicode Security
  - C/C++: C/C++ > Diagnostics [Intel C++] > Check Unicode Security
- Linux
  - Eclipse: DPC++: Intel(R) oneAPI DPC++ Compiler > Diagnostics > Check Unicode Security
  - C/C++: Intel C++ Compiler > Compilation Diagnostics > Check Unicode Security

替代选项

无

<!-- ==== PAGE 330 ==== -->

### Wcomment

确定当 `/* */` 注释中间出现 `/*` 时是否发出警告。

语法

- Linux 操作系统：
  - `-Wcomment`
  - `-Wno-comment`
- Windows 操作系统：
  - `/Wcomment`
  - `/Wno-comment`

参数

无

默认

`Wno-comment`

当 `/* */` 注释中间出现 `/*` 时，不发出警告。

说明

此选项确定当 `/* */` 注释中间出现 `/*` 时是否发出警告。

IDE 等效选项

无

替代选项

无

### Wdeprecated

确定是否对已弃用的 C++ 头文件发出警告。

语法

- Linux 操作系统：
  - `-Wdeprecated`
  - `-Wno-deprecated`
- Windows 操作系统：
  - `/Wdeprecated`
  - `/Wno-deprecated`

参数

无

默认

`Wdeprecated`

编译器对已弃用的 C++ 头文件发出警告。

<!-- ==== PAGE 331 ==== -->

说明

此选项确定是否对已弃用的 C++ 头文件发出警告。它在 C 编译模式下无效。

选项 `Wdeprecated` 通过为预处理器（preprocessor）定义 `__DEPRECATED` 宏（macro）来启用这些警告。

要禁用对已弃用 C++ 头文件的警告，请指定 `Wno-deprecated`。

IDE 等效选项

无

替代选项

无

### Werror、WX

将所有警告更改为错误。

语法

- Linux 操作系统：
  - `-Werror`
- Windows 操作系统：
  - `/WX`

参数

无

默认

OFF

编译器照常返回诊断信息。

说明

此选项将所有警告更改为错误。

IDE 等效选项

- Windows
  - Visual Studio: General > Treat Warnings As Errors
- Linux
  - Eclipse: Compilation Diagnostics > Treat Warnings As Errors

替代选项

无

<!-- ==== PAGE 332 ==== -->

### Werror-all

使所有警告和当前启用的 remark 作为错误报告。

语法

- Linux 操作系统：
  - `-Werror-all`
- Windows 操作系统：
  - `/Werror-all`

参数

无

默认

OFF

编译器照常返回诊断信息。

说明

此选项使所有警告和当前启用的 remark 作为错误报告。

IDE 等效选项

无

替代选项

无

### Wextra-tokens

确定是否对预处理器指令（directive）末尾的多余 token 发出警告。

语法

- Linux 操作系统：
  - `-Wextra-tokens`
  - `-Wno-extra-tokens`
- Windows 操作系统：
  - `/Wextra-tokens`
  - `/Wno-extra-tokens`

参数

无

默认

`Wno-extra-tokens`

编译器不会对预处理器指令末尾的多余 token 发出警告。

说明

此选项确定是否对预处理器指令末尾的多余 token 发出警告。

IDE 等效选项

无

<!-- ==== PAGE 333 ==== -->

替代选项

无

### Wformat

确定是否对 `printf`、`scanf` 等调用启用参数检查。

语法

- Linux 操作系统：
  - `-Wformat`
  - `-Wno-format`
- Windows 操作系统：
  - `/Wformat`
  - `/Wno-format`

参数

无

默认

`Wno-format`

未对 `printf`、`scanf` 等调用启用参数检查。

说明

此选项确定是否对 `printf`、`scanf` 等调用启用参数检查。

IDE 等效选项

无

替代选项

无

### Wformat-security

确定在格式函数的使用可能导致安全问题（security problems）时编译器是否发出警告。

语法

- Linux 操作系统：
  - `-Wformat-security`
  - `-Wno-format-security`
- Windows 操作系统：
  - `/Wformat-security`
  - `/Wno-format-security`

<!-- ==== PAGE 334 ==== -->

参数

无

默认

`Wno-format-security`

在格式函数的使用可能导致安全问题时，不发出警告。

说明

此选项确定在格式函数的使用可能导致安全问题时编译器是否发出警告。

指定 `Wformat-security` 时，它会警告以下格式函数使用情况：格式字符串不是字符串字面量（string literal）且没有格式参数。

IDE 等效选项

无

替代选项

无

### Wmain

确定在 `main` 的返回类型不符合预期时是否发出警告。

语法

- Linux 操作系统：
  - `-Wmain`
  - `-Wno-main`
- Windows 操作系统：
  - `/Wmain`
  - `/Wno-main`

参数

无

默认

`Wno-main`

在 `main` 的返回类型不符合预期时不发出警告。

说明

此选项确定在 `main` 的返回类型不符合预期时是否发出警告。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 335 ==== -->

### Wmissing-declarations

确定是否对没有预先声明的全局函数和变量发出警告。

语法

- Linux 操作系统：
  - `-Wmissing-declarations`
  - `-Wno-missing-declarations`
- Windows 操作系统：
  - `/Wmissing-declarations`
  - `/Wno-missing-declarations`

参数

无

默认

`Wno-missing-declarations`

对没有预先声明的全局函数和变量不发出警告。

说明

此选项确定是否对没有预先声明的全局函数和变量发出警告。

IDE 等效选项

无

替代选项

无

### Wmissing-prototypes

确定是否对缺少原型（prototype）发出警告。

语法

- Linux 操作系统：
  - `-Wmissing-prototypes`
  - `-Wno-missing-prototypes`
- Windows 操作系统：
  - `/Wmissing-prototypes`
  - `/Wno-missing-prototypes`

参数

无

<!-- ==== PAGE 336 ==== -->

默认

`Wno-missing-prototypes`

对缺少原型不发出警告。

说明

确定是否对缺少原型发出警告。

如果指定了 `Wmissing-prototypes`，它会告诉编译器检测在没有预先原型声明的情况下定义的全局函数。

IDE 等效选项

无

替代选项

无

### Wpointer-arith

确定是否对可疑的指针运算（pointer arithmetic）发出警告。

语法

- Linux 操作系统：
  - `-Wpointer-arith`
  - `-Wno-pointer-arith`
- Windows 操作系统：
  - `/Wpointer-arith`
  - `/Wno-pointer-arith`

参数

无

默认

`Wno-pointer-arith`

对可疑的指针运算不发出警告。

说明

确定是否对可疑的指针运算发出警告。

IDE 等效选项

无

替代选项

无

### Wreorder

告诉编译器在成员初始化器（member initializer）的顺序与必须执行的顺序不匹配时发出警告。

语法

- Linux 操作系统：
  - `-Wreorder`
- Windows 操作系统：
  - `/Wreorder`

<!-- ==== PAGE 337 ==== -->

参数

无

默认

OFF

编译器不发出警告。

说明

此选项告诉编译器在成员初始化器的顺序与必须执行的顺序不匹配时发出警告。此选项仅支持 C++。

IDE 等效选项

无

替代选项

无

### Wreturn-type

确定在以下情况下是否发出警告：函数声明时没有返回类型、返回 void 的函数的定义包含带表达式的 `return` 语句，或者到达返回非 void 的函数的右花括号。

语法

- Linux 操作系统：
  - `-Wreturn-type`
  - `-Wno-return-type`
- Windows 操作系统：
  - `/Wreturn-type`
  - `/Wno-return-type`

参数

无

默认

对一种情况为 ON

到达返回非 void 的函数的右花括号时发出警告。

<!-- ==== PAGE 338 ==== -->

说明

此选项确定是否对以下情况发出警告：

- 函数声明时没有返回类型
- 返回 void 的函数的定义包含带表达式的 `return` 语句
- 到达返回非 void 的函数的右花括号

如果您不想看到上述诊断信息的警告，请指定 `Wno-return-type`。

IDE 等效选项

无

替代选项

无

### Wshadow

确定在变量声明隐藏先前的声明时是否发出警告。

语法

- Linux 操作系统：
  - `-Wshadow`
  - `-Wno-shadow`
- Windows 操作系统：
  - `/Wshadow`
  - `/Wno-shadow`

参数

无

默认

`Wno-shadow`

在变量声明隐藏先前的声明时不发出警告。

说明

此选项确定在变量声明隐藏先前的声明时是否发出警告。

与 `-ww1599` 相同。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 339 ==== -->

### Wsign-compare

确定当有符号（signed）值与无符号（unsigned）值之间的比较可能在有符号值转换为无符号值时产生错误结果时，是否发出警告。

语法

- Linux 操作系统：
  - `-Wsign-compare`
  - `-Wno-sign-compare`
- Windows 操作系统：
  - `/Wsign-compare`
  - `/Wno-sign-compare`

参数

无

默认

`Wno-sign-compare`

编译器不发出这些警告。

说明

此选项确定当有符号值与无符号值之间的比较可能在有符号值转换为无符号值时产生错误结果时，是否发出警告。

在 Linux* 系统上，提供此选项是为了与 gcc 兼容。

IDE 等效选项

无

替代选项

无

### Wstrict-aliasing

确定是否对可能违反优化器严格别名规则（strict aliasing rules）的代码发出警告。

语法

- Linux 操作系统：
  - `-Wstrict-aliasing`
  - `-Wno-strict-aliasing`
- Windows 操作系统：
  - `/Wstrict-aliasing`
  - `/Wno-strict-aliasing`

参数

无

<!-- ==== PAGE 340 ==== -->

默认

`Wno-strict-aliasing`

对可能违反优化器严格别名规则的代码不发出警告。

说明

此选项确定是否对可能违反优化器严格别名规则的代码发出警告。

选项 `-fstrict-aliasing` 和 `-Ofast` 也会启用严格别名（strict aliasing）。

IDE 等效选项

无

替代选项

无

### Wstrict-prototypes

确定是否对声明或定义时未指定参数类型的函数发出警告。

语法

- Linux 操作系统：
  - `-Wstrict-prototypes`
  - `-Wno-strict-prototypes`
- Windows 操作系统：
  - `/Wstrict-prototypes`
  - `/Wno-strict-prototypes`

参数

无

默认

`Wno-strict-prototypes`

对声明或定义时未指定参数类型的函数不发出警告。

说明

此选项确定是否对声明或定义时未指定参数类型的函数发出警告。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 341 ==== -->

### Wtrigraphs

确定在遇到可能更改程序含义的任何三字符组（trigraph）时是否发出警告。

语法

- Linux 操作系统：
  - `-Wtrigraphs`
  - `-Wno-trigraphs`
- Windows 操作系统：
  - `/Wtrigraphs`
  - `/Wno-trigraphs`

参数

无

默认

`Wno-trigraphs`

在遇到可能更改程序含义的任何三字符组时不发出警告。

说明

此选项确定在遇到可能更改程序含义的任何三字符组时是否发出警告。

IDE 等效选项

无

替代选项

无

### Wuninitialized

确定在变量被初始化之前使用该变量时是否发出警告。

语法

- Linux 操作系统：
  - `-Wuninitialized`
  - `-Wno-uninitialized`
- Windows 操作系统：
  - `/Wuninitialized`
  - `/Wno-uninitialized`

参数

无

<!-- ==== PAGE 342 ==== -->

默认

`Wno-uninitialized`

在变量被初始化之前使用该变量时不发出警告。

说明

此选项确定在变量被初始化之前使用该变量时是否发出警告。

IDE 等效选项

无

替代选项

无

### Wunknown-pragmas

确定在使用未知的 `#pragma` 指令时是否发出警告。

语法

- Linux 操作系统：
  - `-Wunknown-pragmas`
  - `-Wno-unknown-pragmas`
- Windows 操作系统：
  - `/Wunknown-pragmas`
  - `/Wno-unknown-pragmas`

参数

无

默认

`Wunknown-pragmas`

在使用未知的 `#pragma` 指令时发出警告。

说明

此选项确定在使用未知的 `#pragma` 指令时是否发出警告。

IDE 等效选项

无

替代选项

无

### Wunused-function

确定在声明的函数未被使用（not used）时是否发出警告。

语法

- Linux 操作系统：
  - `-Wunused-function`

<!-- ==== PAGE 343 ==== -->

  - `-Wno-unused-function`
- Windows 操作系统：
  - `/Wunused-function`
  - `/Wno-unused-function`

参数

无

默认

`Wno-unused-function`

在声明的函数未被使用时不发出警告。

说明

此选项确定在声明的函数未被使用时是否发出警告。

IDE 等效选项

无

替代选项

无

### Wunused-variable

确定在声明的本地变量或非常量静态变量声明后未被使用时是否发出警告。

语法

- Linux 操作系统：
  - `-Wunused-variable`
  - `-Wno-unused-variable`
- Windows 操作系统：
  - `/Wunused-variable`
  - `/Wno-unused-variable`

参数

无

默认

`Wno-unused-variable`

在声明的本地变量或非常量静态变量声明后未被使用时不发出警告。

说明

此选项确定在声明的本地变量或非常量静态变量声明后未被使用时是否发出警告。

IDE 等效选项

无

<!-- ==== PAGE 344 ==== -->

替代选项

无

### Wwrite-strings

如果 `const char *` 转换为（非常量）`char *`，则发出诊断消息。

语法

- Linux 操作系统：
  - `-Wwrite-strings`
- Windows 操作系统：
  - `/Wwrite-strings`

参数

无

默认

OFF

如果 `const char *` 转换为（非常量）`char*`，则不发出诊断消息。

说明

如果 `const char*` 转换为（非常量）`char *`，则此选项发出诊断消息。

IDE 等效选项

无

替代选项

无

## 兼容性选项

本部分包含与语言兼容性相关的编译器选项的说明。

### gcc-toolchain

允许您指定基础工具链（base toolchain）的位置。

语法

- Linux 操作系统：
  - `--gcc-toolchain=dir`
- Windows 操作系统：
  - 无

参数

`dir`

是基础工具链的位置。

<!-- ==== PAGE 345 ==== -->

默认

OFF

编译器使用启发式方法（heuristics）定位基础工具链。

说明

此选项允许您指定基础工具链的位置。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

### vmv

启用指向任何继承类型的成员（pointers to members）的指针。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/vmv`

参数

无

默认

OFF

编译器使用默认规则来表示指向成员的指针。

说明

此选项启用指向任何继承类型的成员的指针。要使用此选项，您还必须指定选项 `/vmg`。

IDE 等效选项

无

替代选项

无

## 链接或链接器选项

本部分包含与链接或链接器（linker）相关的编译器选项的说明。它们按字母顺序列出。

<!-- ==== PAGE 346 ==== -->

### F（Windows*）

为程序指定堆栈保留量（stack reserve amount）。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/Fn`

参数

`n`

是以字节数指定的堆栈保留量。可以指定为十进制整数，或使用 C 风格的约定指定为十六进制常量（例如，`/F0x1000`）。

默认

OFF

堆栈大小默认值由操作系统选择。

说明

此选项为程序指定堆栈保留量（以字节为单位）。该量（n）会传递给链接器。

请注意，链接器属性页有它们自己的选项来执行此操作。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 347 ==== -->

### fixed

使链接器创建一个只能在其首选基址（preferred base address）加载的程序。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/fixed`

参数

无

默认

OFF

编译器使用默认方法加载程序。

说明

此选项传递给链接器，使其创建一个只能在其首选基址加载的程序。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

### fortlib

告诉 C/C++ 编译器驱动程序链接 Fortran 库。此选项主要用于 C/C++ 的混合语言编程（mixed-language programming）。

语法

- Linux 操作系统：
  - `-fortlib`
- Windows 操作系统：
  - 无

参数

无

默认

OFF

C/C++ 编译器驱动程序不链接 Fortran 库。

说明

此选项告诉 C/C++ 编译器驱动程序链接 Fortran 库。此选项主要用于 C/C++ 的混合语言编程。

它对于构建 Fortran 和 C/C++ 混合应用程序很有用，并且仅在链接时有效。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 348 ==== -->

示例

假设一个 C/C++ 程序包含以下行：

```
icx  mymain.c -c
…
ifx sub1.f90 -c
icx -fortlib mymain.o sub1.o
```

在这种情况下，C/C++ 程序将在链接时链接到 Fortran 库。

### fuse-ld

告诉编译器使用不同的链接器，而不是默认的链接器（Linux 上为 `ld`，Windows 上为 `link`）。

语法

- Linux 操作系统：
  - `-fuse-ld=keyword`
- Windows 操作系统：
  - `-fuse-ld=keyword`

参数

`keyword`

告诉编译器使用哪个非默认链接器。可能的值有：

- `bfd`
  - 告诉编译器使用 bfd 链接器。此设置仅适用于 Linux。
- `gold`
  - 告诉编译器使用 gold 链接器。此设置仅适用于 Linux。
- `lld`
  - 告诉编译器使用 lld 链接器。
- `llvm-lib`
  - 告诉编译器使用 LLVM 库管理器（librarian）。此设置仅适用于 Windows。

默认

- Linux: ld
  - 编译器默认使用 `ld` 链接器。
- Windows: link
  - 编译器默认使用 `link` 链接器。

说明

此选项告诉编译器使用不同的链接器，而不是默认的链接器（Linux 上为 `ld`，Windows 上为 `link`）。

在 Linux 上，提供此选项是为了与 gcc 兼容。

注意：
在 Windows 上，选项 `/Qipo` 会自动设置选项 `-fuse-ld=lld`。

<!-- ==== PAGE 349 ==== -->

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

另请参阅

- `flto` 编译器选项
- `ipo`、`Qipo` 编译器选项

### l

告诉链接器在链接时搜索指定的库。

语法

- Linux 操作系统：
  - `-lstring`
- Windows 操作系统：
  - 无

参数

`string`

指定链接器应搜索的库（`libstring`）。

默认

OFF

链接器在标准目录中搜索标准库。

说明

此选项告诉链接器在链接时搜索指定的库。

解析引用时，链接器通常会在几个标准目录中搜索库，在 `L` 选项指定的目录中搜索，然后在 `l` 选项指定的库中搜索。

链接器按指定的顺序搜索和处理库和对象文件。因此，您应该将此选项指定在其所适用的最后一个对象文件之后。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

<!-- ==== PAGE 350 ==== -->

替代选项

无

另请参阅

- `L` 编译器选项

### L

告诉链接器在搜索标准目录之前，先在指定目录中搜索库。

语法

- Linux 操作系统：
  - `-Ldir`
- Windows 操作系统：
  - 无

参数

`dir`

是要搜索库的目录名称。

默认

OFF

链接器在标准目录中搜索库。

说明

此选项告诉链接器在搜索标准目录之前，先在指定目录中搜索库。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

另请参阅

- `l` 编译器选项

### LD

指定程序应作为动态链接（DLL）库进行链接。

语法

- Linux 操作系统：
  - 无

<!-- ==== PAGE 351 ==== -->

- Windows 操作系统：
  - `/LD`
  - `/LDd`

参数

无

默认

OFF

程序不作为动态链接（DLL）库进行链接。

说明

此选项指定程序应作为动态链接（DLL）库进行链接，而不是作为可执行文件（.exe）进行链接。您也可以指定 `/LDd`，其中 d 表示调试版本。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

### link

在编译时将用户指定的选项直接传递给链接器。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/link`

参数

无

默认

OFF

没有用户指定的选项直接传递给链接器。

说明

此选项在编译时将用户指定的选项直接传递给链接器。

`/link` 之后出现的所有选项都直接传递给链接器。

<!-- ==== PAGE 352 ==== -->

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

- Linux: `-Wl` 或 `-Xlinker`
- Windows: 无

另请参阅

- `Wl` 编译器选项
- `Xlinker` 编译器选项

### MD

告诉链接器在多线程动态链接运行时库中搜索未解析的引用。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/MD`
  - `/MDd`

参数

无

默认

OFF

链接器在多线程静态运行时库中搜索未解析的引用。

说明

此选项告诉链接器在多线程动态链接（DLL）运行时库中搜索未解析的引用。您也可以指定 `/MDd`，其中 d 表示调试版本。

此选项由编译器处理，编译器会向编译后的对象文件中添加由链接器处理的指令。

注意：
如果指定选项 `-fsycl`，它会设置选项 `/MD`。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

<!-- ==== PAGE 353 ==== -->

IDE 等效选项

- Visual Studio
  - Visual Studio: Code Generation > Runtime Library
- Eclipse
  - Eclipse: 无

替代选项

无

### MT

告诉链接器在多线程静态运行时库中搜索未解析的引用。

语法

- Linux 操作系统：
  - 无
- Windows 操作系统：
  - `/MT`
  - `/MTd`

参数

无

默认

`/MT`

链接器在多线程静态运行时库中搜索未解析的引用。

说明

此选项告诉链接器在多线程静态运行时库中搜索未解析的引用。您也可以指定 `/MTd`，其中 d 表示调试版本。

此选项由编译器处理，编译器会向编译后的对象文件中添加由链接器处理的指令。

注意：
如果指定选项 `-fsycl`，它会设置选项 `/MD`，并且您不能指定选项 `/MT`。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

<!-- ==== PAGE 354 ==== -->

IDE 等效选项

- Visual Studio
  - Visual Studio: Code Generation > Runtime Library
- Eclipse
  - Eclipse: 无

替代选项

无

另请参阅

- `nodefaultlibs` 编译器选项

### nodefaultlibs

防止编译器在链接时使用标准库。

语法

- Linux 操作系统：
  - `-nodefaultlibs`
- Windows 操作系统：
  - 无

参数

无

默认

OFF

链接标准库。

说明

此选项防止编译器在链接时使用标准库。

在 Linux* 系统上，提供此选项是为了与 GNU 兼容。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

- Windows
  - Visual Studio: 无
- Linux
  - Eclipse: Libraries > Use no system libraries

替代选项

无

<!-- ==== PAGE 355 ==== -->

另请参阅

- `nostdlib` 编译器选项

### no-intel-lib、Qno-intel-lib

禁用与指定的 Intel® 库或所有 Intel® 库的链接。

语法

- Linux 操作系统：
  - `-no-intel-lib[=library]`
- Windows 操作系统：
  - `/Qno-intel-lib[:library]`

参数

`library`

指示不应链接哪个 Intel® 库。可能的值有：

- `libirc`
  - 禁用与 Intel® C/C++ 库的链接。
- `libimf`
  - 禁用与 Intel® oneAPI DPC++/C++ Compiler Math library 的链接。
- `libm`
  - 此设置仅在 Windows 上可用。它等效于指定 `libimf`。
- `libsvml`
  - 禁用与 Intel® Short Vector Math library 的链接。
- `libirng`
  - 禁用与 Random Number Generator library 的链接。

如果您指定多个库，则必须用逗号分隔。

如果省略 `library`，编译器将不链接上面显示的任何 Intel® 库。

默认

OFF

如果未指定此选项，编译器将使用默认启发式方法链接库。

说明

此选项禁用与指定的 Intel® 库或所有 Intel® 库的链接。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 356 ==== -->

### nostartfiles

防止编译器在链接时使用标准启动文件。

语法

- Linux 操作系统：
  - `-nostartfiles`
- Windows 操作系统：
  - 无

参数

无

默认

OFF

编译器在链接时使用标准启动文件。

说明

此选项防止编译器在链接时使用标准启动文件。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

另请参阅

- `nostdlib` 编译器选项

### nostdlib

防止编译器在链接时使用标准库和启动文件。

语法

- Linux 操作系统：
  - `-nostdlib`
- Windows 操作系统：
  - 无

参数

无

<!-- ==== PAGE 357 ==== -->

默认

OFF

编译器在链接时使用标准启动文件和标准库。

说明

此选项防止编译器在链接时使用标准库和启动文件。

提供此选项是为了与 GNU 兼容。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

另请参阅

- `nodefaultlibs` 编译器选项
- `nostartfiles` 编译器选项

### pie

确定编译器是否生成将链接到可执行文件中的位置无关代码（position-independent code）。

语法

- Linux 操作系统：
  - `-pie`
  - `-no-pie`
- Windows 操作系统：
  - 无

参数

无

默认

`-no-pie`

编译器不生成将链接到可执行文件中的位置无关代码。

说明

此选项确定编译器是否生成将链接到可执行文件中的位置无关代码。要启用将链接到可执行文件中的位置无关代码的生成，请指定 `-pie`。

要禁用将链接到可执行文件中的位置无关代码的生成，请指定 `-no-pie`。

<!-- ==== PAGE 358 ==== -->

IDE 等效选项

无

替代选项

无

另请参阅

- `fpic` 编译器选项

### pthread

告诉编译器使用 pthread 库进行多线程支持。

语法

- Linux 操作系统：
  - `-pthread`
- Windows 操作系统：
  - 无

参数

无

默认

OFF

编译器不使用 pthread 库进行多线程支持。

说明

告诉编译器使用 pthread 库进行多线程支持。此选项也可以拼写为 `-pthreads`。

以下选项也会设置与 pthread 库的链接：

- `-fiopenmp`（用于 OpenMP）
- `-qmkl`
- `-debug=parallel`
- `-fortlib`

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

<!-- ==== PAGE 359 ==== -->

### shared

告诉编译器生成动态共享对象（dynamic shared object），而不是可执行文件。

语法

- Linux 操作系统：
  - `-shared`
- Windows 操作系统：
  - 无

参数

无

默认

OFF

编译器生成可执行文件。

说明

此选项告诉编译器生成动态共享对象（DSO），而不是可执行文件。这包括动态链接所有库并将 `-shared` 传递给链接器。

您必须为要包含在共享库中的每个对象文件的编译指定选项 `fpic`。

注意：
指定 `shared` 选项时，Intel® 库会动态链接。如果您希望它们被静态链接，还必须指定选项 `static-intel`。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

无

另请参阅

- `fpic` 编译器选项
- `Xlinker` 编译器选项

### shared-intel

使 Intel 提供的库动态链接。

语法

- Linux 操作系统：
  - `-shared-intel`

<!-- ==== PAGE 360 ==== -->

- Windows 操作系统：
  - 无

参数

无

默认

OFF

Intel® 库静态链接，但 Intel 的 OpenMP* 运行时支持库除外，该库动态链接，除非您指定选项 `-qopenmp-link=static`。

说明

此选项使 Intel 提供的库动态链接。它与 `-static-intel` 相反。

此选项由启动链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

如果指定选项 `-mcmodel=medium` 或 `-mcmodel=large`，它会设置选项 `-shared-intel`。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

- Visual Studio
  - Visual Studio: 无
- Eclipse
  - Eclipse: 无

替代选项

无

另请参阅

- `static-intel` 编译器选项
- `qopenmp-link` 编译器选项

### shared-libgcc

动态链接 GNU libgcc 库。

语法

- Linux 操作系统：
  - `-shared-libgcc`
- Windows 操作系统：
  - 无

参数

无
<!-- ==== PAGE 361 ==== -->

**默认：**

`-shared-libgcc` — 编译器以动态方式链接 libgcc 库。

**描述：**

此选项以动态方式链接 GNU libgcc 库，与选项 `static-libgcc` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

当您希望覆盖静态选项的默认行为（该行为会使所有库以静态方式链接）时，此选项非常有用。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- static-libgcc 编译器选项

### static

阻止与共享库链接。

**语法：**

Linux OS：

```
-static
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 除 `-static-intel` 或其默认值另行指定的情况外，编译器与共享库链接。

**描述：**

此选项阻止与共享库链接，它会使可执行文件以静态方式链接所有库。

> **注意：** 此选项不会导致没有静态版本的库进行静态链接。这些库只能以动态方式链接。

<!-- ==== PAGE 362 ==== -->

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Visual Studio：无

Eclipse：Libraries > Link with static libraries

**备选选项：**

无

**另请参阅：**

- static-intel 编译器选项

### static-intel

使 Intel 提供的库以静态方式链接。

**语法：**

Linux OS：

```
-static-intel
```

Windows OS：

无

**参数：**

无

**默认：**

ON — Intel 提供的库以静态方式链接，以下情况除外：

- Intel OpenMP* 运行时支持库以动态方式链接。要防止此行为，请指定选项 `-qopenmp-link=static`。
- 当您指定选项 `shared` 时，Intel 库以动态方式链接。要防止此行为，当您指定 `shared` 时，还必须同时指定选项 `static-intel`。

**描述：**

此选项使 Intel 提供的库以静态方式链接，但存在某些例外情况（参见上述「默认」）。它与 `-shared-intel` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

如果在设置了选项 `-mcmodel=medium` 或 `-mcmodel=large` 时指定选项 `-static-intel`，将显示错误。

如果指定了选项 `-static-intel`，而某些 Intel 提供的库没有静态版本，将显示诊断信息。

<!-- ==== PAGE 363 ==== -->

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- shared-intel 编译器选项
- qopenmp-link 编译器选项

### static-libgcc

以静态方式链接 GNU libgcc 库。

**语法：**

Linux OS：

```
-static-libgcc
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器以动态方式链接 GNU libgcc 库。

**描述：**

此选项以静态方式链接 GNU libgcc 库，与选项 `-shared-libgcc` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

当您希望覆盖默认行为（该行为会使库以动态方式链接）时，此选项非常有用。

> **注意：** 如果您想使用 traceback（回溯），还必须链接 libgcc 库的静态版本。该库支持打印回溯（backtrace）信息。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

<!-- ==== PAGE 364 ==== -->

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- shared-libgcc 编译器选项
- static-libstdc++ 编译器选项

### static-libstdc++

以静态方式链接 GNU libstdc++ 库。

**语法：**

Linux OS：

```
-static-libstdc++
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器以动态方式链接 GNU libstdc++ 库。

**描述：**

此选项以静态方式链接 GNU libstdc++ 库。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

当您希望覆盖默认行为（该行为会使库以动态方式链接）时，此选项非常有用。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- static-libgcc 编译器选项

<!-- ==== PAGE 365 ==== -->

### T

指示链接器从文件中读取链接命令。

**语法：**

Linux OS：

```
-Tfilename
```

Windows OS：

无

**参数：**

filename — 文件名。

**默认：**

OFF — 链接器不从文件中读取链接命令。

**描述：**

此选项指示链接器从文件中读取链接命令。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

### u (Linux*)

告知编译器指定的符号未定义。

**语法：**

Linux OS：

```
-u symbol
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 变量采用标准规则。

**描述：**

此选项告知编译器指定的符号未定义。

<!-- ==== PAGE 366 ==== -->

**IDE 等价项：**

无

**备选选项：**

无

### v

指定显示并执行驱动程序工具命令。

**语法：**

Linux OS：

```
-v [filename]
```

Windows OS：

无

**参数：**

filename — 要编译的源文件的名称。文件名前必须有一个空格。

**默认：**

OFF — 不显示任何工具命令。

**描述：**

此选项指定显示并执行驱动程序工具命令。

如果您在不指定源文件名的情况下使用此选项，编译器将仅显示编译器的版本。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- dryrun 编译器选项

### Wa

将选项传递给汇编器处理。

**语法：**

Linux OS：

```
-Wa,option1[,option2,...]
```

<!-- ==== PAGE 367 ==== -->

Windows OS：

无

**参数：**

option — 汇编器选项。此选项不由驱动程序处理，而是直接传递给汇编器。

**默认：**

OFF — 不向汇编器传递任何选项。

**描述：**

此选项将一个或多个选项传递给汇编器处理。如果未调用汇编器，这些选项将被忽略。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

### Wl

将选项传递给链接器处理。

**语法：**

Linux OS：

```
-Wl,option1[,option2,...]
```

Windows OS：

参见 link 选项。

**参数：**

option — 链接器选项。此选项不由驱动程序处理，而是直接传递给链接器。

**默认：**

OFF — 不向链接器传递任何选项。

**描述：**

选项 `-Wl` 将一个或多个选项传递给链接器处理。如果未调用链接器，这些选项将被忽略。

`-Wl` 选项等同于指定选项 `-Qoption,link,options`。

<!-- ==== PAGE 368 ==== -->

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

Linux：无

Windows：/link

**另请参阅：**

- Qoption 编译器选项
- link 编译器选项

### Wp

将选项传递给预处理器。

**语法：**

Linux OS：

```
-Wp,option1[,option2,...]
```

Windows OS：

无

**参数：**

option — 预处理器选项。此选项不由驱动程序处理，而是直接传递给预处理器。

**默认：**

OFF — 不向预处理器传递任何选项。

**描述：**

此选项将一个或多个选项传递给预处理器。如果未调用预处理器，这些选项将被忽略。

此选项等同于指定选项 `-Qoption,cpp, options`。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

<!-- ==== PAGE 369 ==== -->

**另请参阅：**

- Qoption 编译器选项

### Xlinker

将链接器选项直接传递给链接器。

**语法：**

Linux OS：

```
-Xlinker option
```

Windows OS：

参见 link 选项。

**参数：**

option — 链接器选项。

**默认：**

OFF — 不直接向链接器传递任何选项。

**描述：**

此选项将链接器选项直接传递给链接器。如果指定了 `-Xlinker -shared`，则仅将 `-shared` 传递给链接器，不会为生成共享对象而做任何特殊工作来确保正确链接。`-Xlinker` 只是获取所提供的任何参数并将它们直接传递给链接器。

如果您想向链接器传递复合选项，例如 `"-L $HOME/lib"`，则必须使用以下方法：

```
-Xlinker -L -Xlinker $HOME/lib
```

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Windows

Visual Studio：无

Linux

Eclipse：Linker > Miscellaneous > Other Options

**备选选项：**

Linux：无

Windows：/link

**另请参阅：**

- shared 编译器选项
- link 编译器选项

<!-- ==== PAGE 370 ==== -->

### Zl

使库名称不出现在目标文件中。

**语法：**

Linux OS：

无

Windows OS：

```
/Zl
```

**参数：**

无

**默认：**

OFF — 默认或指定的库名称包含在目标文件中。

**描述：**

此选项使库名称不出现在目标文件中。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Windows

Visual Studio：Advanced > Omit Default Library Names

Linux

Eclipse：无

**备选选项：**

无

## 其他选项（Miscellaneous Options）

本节包含不属于特定类别的编译器选项的描述，按字母顺序列出。

### dryrun

指定仅显示而不执行驱动程序工具命令。

**语法：**

Linux OS：

```
-dryrun
```

<!-- ==== PAGE 371 ==== -->

Windows OS：

无

**参数：**

无

**默认：**

OFF — 不显示工具命令，但会执行它们。

**描述：**

此选项指定仅显示而不执行驱动程序工具命令。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- v 编译器选项

### dumpmachine

显示目标机器和操作系统配置。

**语法：**

Linux OS：

```
-dumpmachine
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器不显示目标机器或操作系统信息。

**描述：**

此选项显示目标机器和操作系统配置。不执行编译。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

<!-- ==== PAGE 372 ==== -->

**备选选项：**

无

**另请参阅：**

- dumpversion 编译器选项

### dumpversion

显示编译器的版本号。

**语法：**

Linux OS：

```
-dumpversion
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器不显示编译器版本号。

**描述：**

此选项显示编译器的版本号。它不编译您的源文件。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- dumpmachine 编译器选项

### fpreview-breaking-changes

允许用户告知编译器愿意放弃向后兼容保证，并让编译器启用将在下一主版本中出现的新的向后不兼容更改。

**语法：**

Linux OS：

```
-fpreview-breaking-changes
```

<!-- ==== PAGE 373 ==== -->

Windows OS：

```
-fpreview-breaking-changes
```

**参数：**

无

**默认：**

OFF — 编译器遵循向后兼容的默认启发式规则。

**描述：**

此选项允许用户告知编译器愿意放弃向后兼容保证，并让编译器启用将在下一主版本中出现的新的向后不兼容更改。

指定的破坏性更改将在下一主版本中成为默认行为。因此，如果您愿意，可以使用此选项为那一版本做准备。

指定此选项时，它会设置宏 `__INTEL_PREVIEW_BREAKING_CHANGES`。

当此选项与选项 `-fsycl` 一起使用时，驱动程序将链接 libsycl 的另一种形式，即 libsycl-preview。

> **注意：** 要决定是否选择使用开发者所做的最新更改，请参阅发行说明（Release Notes），其中会显示每个发行版中选项 `-fpreview-breaking-release` 实际启用的内容。

**IDE 等价项：**

无

**备选选项：**

无

**示例：**

以下为使用此选项的示例：

```
> icpx -fpreview-breaking-changes -fsycl a.cpp -o a.out
> icx -fpreview-breaking-changes a.cpp -o a.out
> icpx -fpreview-breaking-changes -fiopenmp -fopenmp-targets=spir64 test.cpp
```

### help

按字母顺序显示受支持的编译器选项列表。

**语法：**

Linux OS：

```
-help
```

Windows OS：

```
/help
```

<!-- ==== PAGE 374 ==== -->

**参数：**

无

**默认：**

OFF — 除非指定了此编译器选项，否则不显示任何列表。

**描述：**

此选项按字母顺序显示受支持的编译器选项列表。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

### MP

创建多个进程，用于同时编译大量源文件。

**语法：**

Linux OS：

无

Windows OS：

```
/MP[processMax]
```

**参数：**

processMax — 可选。编译器应创建的最大进程数。

**默认：**

OFF — 使用单个进程编译源文件。

**描述：**

此选项创建多个进程，用于同时编译大量源文件。

它会使编译器创建一个或多个自身的副本，每个副本位于单独的进程中，然后这些实例同时编译源文件。在某些情况下，构建源文件的总时间可以显著缩短，从而提高性能。

如果不指定 processMax，编译器会从操作系统获取计算机上的有效处理器数，并为每个处理器创建一个进程。

此选项适用于编译，但不适用于链接或链接时代码生成。

<!-- ==== PAGE 375 ==== -->

**IDE 等价项：**

无

**备选选项：**

无

### nologo

告知编译器不显示编译器版本信息。

**语法：**

Linux OS：

无

Windows OS：

```
/nologo
```

**参数：**

无

**默认：**

OFF

**描述：**

告知编译器不显示编译器版本信息。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Windows

Visual Studio：General > Suppress Startup Banner

Linux

Eclipse：无

**备选选项：**

无

### save-temps, Qsave-temps

告知编译器保存编译过程中创建的中间文件。

<!-- ==== PAGE 376 ==== -->

**语法：**

Linux OS：

```
-save-temps
-no-save-temps
```

Windows OS：

```
/Qsave-temps（仅限 C++）
/Qsave-temps-（仅限 C++）
无（仅限 SYCL）
```

**参数：**

无

**默认：**

Linux 系统：`-no-save-temps` — 在 Linux 系统上，编译完成后编译器会删除中间文件。

Windows 系统：保存 `.obj` 文件 — 在 Windows 系统上，编译完成后编译器仅保存中间目标文件。

**描述：**

此选项告知编译器保存编译过程中创建的中间文件。所保存文件的名称基于源文件的名称；文件保存在当前工作目录中。

如果指定了选项 `-save-temps`（Linux）或选项 `/Qsave-temps`（Windows），则会发生以下情况：

- 在 Linux 上，保存目标 `.o` 文件。
- 在 Windows 上，保存 `.obj` 目标文件。

如果在 Linux 系统上指定 `-no-save-temps`，则会发生以下情况：

- `.o` 文件被放入 /tmp 中，并在调用 ld 后删除。
- 预处理文件在编译器使用后不会被保存。

如果在 Windows 系统上指定 `/Qsave-temps-`，则会发生以下情况：

- `.obj` 文件在链接器步骤后不会被保存。
- 预处理文件在编译器使用后不会被保存。

> **注意：** 此选项仅保存编译过程中通常创建的中间文件。

**IDE 等价项：**

无

**备选选项：**

无

<!-- ==== PAGE 377 ==== -->

### showIncludes

告知编译器显示包含文件列表。

**语法：**

Linux OS：

无

Windows OS：

```
/showIncludes
```

**参数：**

无

**默认：**

OFF — 编译器不显示包含文件列表。

**描述：**

此选项告知编译器显示包含文件列表。嵌套的包含文件（从您包含的文件中再次包含的文件）也会显示。

**IDE 等价项：**

Windows

Visual Studio：Advanced > Show Includes

Linux

Eclipse：无

**备选选项：**

无

### sox

告知编译器将编译选项保存在可执行文件中。

**语法：**

Linux OS：

```
-sox[=keyword[,keyword]]
-no-sox
```

Windows OS：

无

**参数：**

keyword — 要包含的例程信息。可能的值有：

- inline — 包含每个对象中被内联的函数列表。

<!-- ==== PAGE 378 ==== -->

- profile — 当 profile 用于那些使用启用配置文件引导优化（PGO）的 Clang 选项（如 `-fprofile-use` 和 `-fprofile-instr-use`）编译的函数时，包含相关数据。
- secure — 去除目录名称以及使用这些目录名称的选项。
- secure-defines — 去除命令行中列出的定义（-D）。

**默认：**

`-no-sox` — 编译器不将这些信息字符串保存在目标文件中。

**描述：**

此选项告知编译器将编译选项保存在可执行文件中。该信息以字符串形式嵌入到每个目标文件或汇编输出中。

如果您指定不带关键字的选项 `sox`，编译器将保存组成可执行文件的对象在编译时所使用的编译器选项和版本号。

指定此选项时，磁盘上可执行文件的大小会略微增加。当您将目标文件链接为可执行文件时，链接器会将每个信息字符串放入可执行文件的头部。然后就可以使用 strings 之类的工具来确定构建可执行文件时使用了哪些选项。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**示例：**

以下为使用此选项的示例：

```
icpx -sox file.cpp
icpx -sox=inline,profile file.cpp
icpx -sox=inline -sox=profile file.cpp          // same as -sox=inline,profile
icpx -sox=inline -no-sox -sox=profile file.cpp  // same as -sox=profile
icpx -sox=secure-defines simple.cpp -D_HELLO_  // Skip including -D_HELLO_ in the .comment 
section in the ELF object file
icpx -sox=secure,secure-defines simple.cpp -I/tmp/dir -D_HELLO_    // Skip including -I/tmp/dir 
and -D_HELLO_ in the .comment section in the ELF object file
```

<!-- ==== PAGE 379 ==== -->

### sysroot

指定头文件和库所在的根目录。

**语法：**

Linux OS：

```
--sysroot=dir
```

Windows OS：

无

**参数：**

dir — 指定包含相应子目录中目标库副本的本地目录。

**默认：**

OFF — 编译器使用默认设置搜索头文件和库。

**描述：**

此选项指定头文件和库所在的根目录。

例如，如果头文件和库通常分别位于 /usr/include 和 /usr/lib，则 `--sysroot=/mydir` 会使编译器在 /mydir/usr/include 和 /mydir/usr/lib 中搜索头文件和库。

提供此选项是为了与 gcc 兼容。

> **注意：** 尽管此选项不支持 Windows 到 Windows 的本机编译器，但它支持 Windows 主机到 Linux 目标的编译器。

**IDE 等价项：**

无

**备选选项：**

无

### Tc

告知编译器将文件作为 C 源文件处理。

**语法：**

Linux OS：

无

Windows OS：

```
/Tcfilename
```

<!-- ==== PAGE 380 ==== -->

**参数：**

filename — 要作为 C 源文件处理的文件名。

**默认：**

OFF — 编译器使用默认规则来确定文件是否为 C 源文件。

**描述：**

此选项告知编译器将文件作为 C 源文件处理。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- TC 编译器选项
- Tp 编译器选项

### TC

告知编译器将所有源文件或无法识别的文件类型作为 C 源文件处理。

**语法：**

Linux OS：

无

Windows OS：

```
/TC
```

**参数：**

无

**默认：**

OFF — 编译器使用默认规则来确定文件是否为 C 源文件。

**描述：**

此选项告知编译器将所有源文件或无法识别的文件类型作为 C 源文件处理。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

<!-- ==== PAGE 381 ==== -->

**IDE 等价项：**

Windows

Visual Studio：Advanced > Compile As

Linux

Eclipse：无

**备选选项：**

无

**另请参阅：**

- TP 编译器选项
- Tc 编译器选项

### Tp

告知编译器将文件作为 C++ 源文件处理。

**语法：**

Linux OS：

无

Windows OS：

```
/Tpfilename
```

**参数：**

filename — 要作为 C++ 源文件处理的文件名。

**默认：**

OFF — 编译器使用默认规则来确定文件是否为 C++ 源文件。

**描述：**

此选项告知编译器将文件作为 C++ 源文件处理。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- TP 编译器选项
- Tc 编译器选项

### version

告知编译器显示 GCC 风格的版本信息。

<!-- ==== PAGE 382 ==== -->

**语法：**

Linux OS：

```
--version
```

Windows OS：

无

**参数：**

无

**默认：**

OFF

**描述：**

告知编译器显示 GCC 风格的版本信息。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

## 已弃用和已移除的编译器选项

有时，编译器选项会被标记为「已弃用」（deprecated）。已弃用的选项在当前发行版中仍受支持，但在未来的发行版中可能不再受支持。

某些编译器选项已不再受支持并被移除。如果您使用这些选项之一，编译器会发出警告，忽略该选项，然后继续编译。

本主题列出已弃用和已移除的编译器选项，并建议可用的替换选项（如果有）。

有关编译器选项的更多信息，请参阅各个选项的详细描述。

### SYCL 的已弃用选项

下表列出了当前已弃用的选项。请注意，已弃用的选项不仅限于此列表。

| 已弃用的 Linux 和 Windows 选项 | 建议替换 |
| --- | --- |
| fsycl-explicit-simd | 无 |

### 其他已弃用选项

以下两个表列出了当前已弃用的选项。请注意，已弃用的选项不仅限于这些列表。

<!-- ==== PAGE 383 ==== -->

| 已弃用的 Linux 选项 | 建议替换 |
| --- | --- |
| daal | qdaal |
| device-math-lib | 无 |
| tbb | qtbb |

| 已弃用的 Windows 选项 | 建议替换 |
| --- | --- |
| device-math-lib | 无 |
| TP | 无 |
| Zg | 无 |

### 已移除的选项

以下两个表列出了不再受支持的选项。请注意，已移除的选项不仅限于这些列表。

| 已移除的 Linux 选项 | 建议替换 |
| --- | --- |
| c99 | std=c99 |
| check-uninit | check=uninit |
| foffload-static-lib | 无 |
| fsycl-add-targets | 无 |
| fsycl-link-huge-device-code | flink-huge-device-code |
| fsycl-link-targets | 无 |
| gcc-name and gxx-name | 无精确替换；使用 gcc-toolchain |
| std=c9x | std=c99 |
| syntax | fsyntax-only |

| 已移除的 Windows 选项 | 建议替换 |
| --- | --- |
| Qc99 | Qstd=c99 |

**产品与性能信息：** 性能因使用方式、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。公告修订版本 #20201201。

## 显示选项信息

要显示所有可用编译器选项的列表，请在命令行上指定选项 help。

要显示编译器选项的功能分组，请为选项 help 指定一个功能类别。例如，要显示影响诊断消息的选项列表，请输入以下命令之一：

<!-- ==== PAGE 384 ==== -->

Linux

```
-help diagnostics
```

Windows

```
/help diagnostics
```

有关您可以指定的其他类别的详细信息，请参见 help。

## 备选编译器选项

这些选项对 SYCL 应用程序无效。

本主题列出编译器选项的备选名称并显示主选项名称。某些备选选项名称已弃用，可能会在未来的发行版中移除。

有关编译器选项的更多信息，请参阅各个主选项的详细描述。

其中某些选项已弃用。有关更多信息，请参见「已弃用和已移除的编译器选项」。

Linux

| 备选 Linux* 选项 | 主选项名称 |
| --- | --- |
| **代码生成：** | |
| -fp | -fomit-frame-pointer |
| **高级优化：** | |
| -funroll-loops | -unroll |
| **OpenMP* 与并行处理选项：** | |
| **链接或链接器：** | |
| -i-dynamic | -shared-intel |
| -i-static | -static-intel |

Windows

| 备选 Windows* 选项 | 主选项名称 |
| --- | --- |
| **OpenMP* 与并行处理选项：** | |
| /openmp | /Qopenmp |

## 可移植性与 GCC 兼容警告选项

本节讨论可移植性选项和 GCC 兼容的警告选项。

此内容不适用于 SYCL。

### 可移植性选项

将应用程序从一种编译器移植到另一种编译器的一个挑战是确保支持您用来构建应用程序的编译器选项。Intel 编译器支持您可能正在使用的其他编译器上的许多有效选项。

第一个表列出了 Intel 编译器和 GCC 编译器均支持的编译器选项。该表之后，您会看到有关 GCC 兼容警告选项的信息。

<!-- ==== PAGE 385 ==== -->

第二个表列出了 Intel 编译器和 Microsoft C++ 编译器均支持的编译器选项。

两个编译器中任何一方独有的选项不在此主题中列出。

Linux

此表列出了 Intel 编译器和 GCC 编译器均支持的编译器选项。

```
-ansi
-B
-C
-c
-D
-dD
-dM
-E
-fargument-noalias
-fargument-noalias-global
-fcf-protection
-fdata-sections
-ffunction-sections
-f[no-]builtin
-f[no-]common
-f[no-]freestanding
-f[no-]gnu-keywords
-f[no-]inline
-f[no-]inline-functions
-f[no-]math-errno
-f[no-]operator-names
-f[no-]stack-protector
-f[no-]unsigned-bitfields
-fpack-struct
-fpermissive
-fPIC
-fpic
-fshort-enums
-fsyntax-only
```

<!-- ==== PAGE 386 ==== -->

```
-funroll-loops
-funsigned-char
-fverbose-asm
-H
-help
-I
-idirafter
-imacros
-iprefix
-iwithprefix
-iwithprefixbefore
-l
-L
-M
-march
-mcpu
-MD
-MF
-MG
-MM
-MMD
-m[no-]ieee-fp
-MP
-MQ
-msse
-msse2
-msse3
-MT
-nodefaultlibs
-nostartfiles
-nostdinc
-nostdinc++
-nostdlib
```

<!-- ==== PAGE 387 ==== -->

```
-o
-O
-O0
-O1
-O2
-O3
-Os
-p
-P
-S
-shared
-static
-std
-trigraphs
-U
-u
-v
-V
-Wall
-Werror
-W[no-]cast-qual
-W[no-]comment
-W[no-]comments
-W[no-]deprecated
-W[no-]fatal-errors
-W[no-]format-security
-W[no-]main
-W[no-]missing-declarations
-W[no-]missing-prototypes
-W[no-]overflow
-W[no-]overloaded-virtual
-W[no-]pointer-arith
-W[no-]return-type
```

<!-- ==== PAGE 388 ==== -->

```
-W[no-]strict-prototypes
-W[no-]trigraphs
-W[no-]uninitialized
-W[no-]unknown-pragmas
-W[no-]unused-function
-W[no-]unused-variable
-X
-x assembler-with-cpp
-x c
-x c++
-Xlinker
```

Intel 编译器识别许多 GCC 兼容的警告选项，但其中许多并未记录在案。

一般来说，如果编译器接受但未记录某个 GCC 兼容选项，则该选项的实现与 GCC 文档中的描述相同。

要查找有关 GCC 警告选项的 GCC 文档，您可以执行以下任一操作：

- 输入命令：`man gcc`
- 查看 GCC 网站。
- 在网上搜索「gcc warning options」。

Windows

此表列出了 Intel 编译器和 Microsoft C++ 编译器均支持的编译器选项。

有关这些选项的完整详细信息（例如下文出现 `<n>` 时其可能的值），请参阅 Microsoft Visual Studio C++ 文档。

```
/C
/c
/D<name>{=|#}<text>
/E
/EH{a|s|c|r}
/EP
/F<n>
/Fa[file]
/FA[{c|s|cs}]
/FC
/Fe<file>
/FI<file>
```

<!-- ==== PAGE 389 ==== -->

```
/Fo<file>
/fp:<model>
/Fp<file>
/FR[<file>]
/GA
/Gd
/GF
/GR[-]
/GS[-]
/Gs[<n>]
/Gy[-]
/GZ
/H<n>
/help
/I<dir>
/J
/LD
/LDd
/link
/MD
/MDd
/MT
/MTd
/nologo
/O1
/O2
/Od
/Oi[-]
/Os
/Ot
/Ox
/P
/QIfist[-]
```
