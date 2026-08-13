<!-- ==== PAGE 49 ==== -->

调用约定（Calling Conventions）

## 另请参阅

- 代码覆盖率（Code Coverage）对话框
- 在 Microsoft Visual Studio* IDE 中使用代码覆盖率（Use Code Coverage）

## 编译器参考（Compiler Reference）

本节包含编译器参考信息。例如，其中包含编译器选项（compiler option）、编译器限制和库的信息。

# C/C++/SYCL 调用约定

有多种 calling convention（调用约定）规定了参数如何传递给函数以及值如何从函数返回。

## Linux 上的调用约定

下表总结了 Linux 上受支持的调用约定：

| 调用约定 | 编译器选项 | 说明 |
| --- | --- | --- |
| __attribute((cdecl)) | 无 | C/C++/SYCL 程序的默认调用约定。可指定在具有可变参数（variable arguments）的函数上。 |
| __attribute((stdcall)) | 无 | 指定参数在栈（stack）上传递的调用约定。不能指定在具有可变参数的函数上。 |
| __attribute__((regcall)) | -regcall 指定 __regcall 为该编译中函数的默认调用约定，除非在某个声明上指定了其他调用约定。 | 指定应尽可能多地在寄存器（register）中传递参数的调用约定；同样，__regcall 尽可能使用寄存器返回值。如果指定在具有可变参数的函数上，此调用约定将被忽略。 |
| __attribute__((vectorcall)) | 无 | 指定传递向量类型参数的函数应使用向量寄存器的调用约定。 |

## Windows 上的调用约定

下表总结了 Windows 上受支持的调用约定：

| 调用约定 | 编译器选项 | 说明 |
| --- | --- | --- |
| __cdecl | /Gd | 这是 C/C++/SYCL 程序的默认调用约定。可指定在具有可变参数的函数上。 |
| __stdcall | /Gz | 用于 Win32 API 函数的标准调用约定。 |

<!-- ==== PAGE 50 ==== -->


| 调用约定 | 编译器选项 | 说明 |
| --- | --- | --- |
| __fastcall | /Gr | 快速调用约定，指定参数在寄存器中而非栈中传递。 |
| __regcall | /Qregcall 指定 __regcall 为该编译中函数的默认调用约定，除非在某个声明上指定了其他调用约定。 | 指定应尽可能多地在寄存器中传递参数的调用约定；同样，__regcall 尽可能使用寄存器返回值。如果指定在具有可变参数的函数上，此调用约定将被忽略。有关 Intel 兼容向量函数 ABI 的更多信息，请下载 Vector Function Application Binary Interface PDF。 |
| __thiscall | 无 | 不使用可变参数的 C++ 成员函数所使用的默认调用约定。 |
| __vectorcall | /Gv | 指定传递向量类型参数的函数应使用向量寄存器的调用约定。 |

## __regcall 调用约定

__regcall 调用约定是 Intel oneAPI DPC++/C++ 编译器独有的，需要额外说明。

要使用 __regcall，请将该关键字放在函数声明之前。例如：

Linux

```c
__attribute__((regcall)) foo (int I, int j);
```

Windows

```c
__regcall int foo (int i, int j);
```

### 可用的 __regcall 寄存器

__regcall 函数中的所有寄存器都可用于参数传递/返回值，编译器保留的寄存器除外。下表列出了根据编译的默认 ABI（应用二进制接口）每个寄存器类中可用的寄存器。寄存器按下表所示顺序使用。

| 寄存器类/架构 | Intel® 64（Linux） | Intel® 64（Windows） |
| --- | --- | --- |
| GPR | RAX、RCX、RDX、RDI、RSI、R8、R9、R10、R11、R12、R14、R15 | RAX、RCX、RDX、RDI、RSI、R8、R9、R11、R12、R14、R15 |
| FP | ST0 | ST0 |

<!-- ==== PAGE 51 ==== -->


| 寄存器类/架构 | Intel® 64（Linux） | Intel® 64（Windows） |
| --- | --- | --- |
| MMX | 无 | 无 |
| XMM | XMM0 - XMM15 | XMM0 - XMM15 |
| YMM | YMM0 - YMM15 | YMM0 - YMM15 |
| ZMM | ZMM0 - YMM15 | ZMM0 - YMM15 |

### __regcall 数据类型分类

__regcall 的参数和返回值按数据类型分类，并在下表所示类别的寄存器中传递。

注意：在非 SSE 目标上，分配给 XMM、YMM 或 ZMM 的所有类型都在栈中传递。

| 类型（有符号和无符号） | Intel® 64 |
| --- | --- |
| bool、char、int、enum、_Decimal32、long、pointer | GPR |
| short、__mmask{8,16,64} | GPR |
| long long、__int64 | GPR |
| _Decimal64 | GPR |
| long double | FP |
| float、double、float128、_Decimal128 | XMM |
| __m128、__m128i、__m128d | XMM |
| __m256、__m256i、__m256d | YMM |
| __m512、__m512i、__m512d | ZMM |
| complex type、struct、union | 参见「__regcall 结构化数据类型分类规则」 |

注意：对于结构化类型，使用 GPR 类的分类。

尺寸小于其所属类寄存器大小的类型在这些寄存器的低位部分中传递；例如，float 在 XMM 寄存器的低 4 个字节中传递。

### __regcall 结构化数据类型分类规则

结构体/联合体和 complex type（复数类型）的分类方式与 x86_64 ABI 中描述的类似，但有以下例外：

- 结构体的总大小没有限制。
- 基本类型的寄存器类别在数据类型分类（Data Type Classifications）中给出。
