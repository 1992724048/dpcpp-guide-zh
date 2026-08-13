<!-- ==== PAGE 586 ==== -->

宏（Macros）

```c
unsigned int __IML_hex_string_to_uint(const char * nptr,char ** endptr);
long long __IML_hex_string_to_int64(const char * nptr,char ** endptr);
unsigned long long __IML_hex_string_to_uint64(const char * nptr,char ** endptr);
```

**__IML_str_to_i、__IML_str_to_u、__IML_str_to_ll、__IML_str_to_ull**

说明：这些函数将 `nptr` 指向的前 n 个十进制数字（包括可选的 + 或 - 符号）转换为整数值。当 `endptr` 不是空指针时，它指向存储 `nptr` 末尾部分的对象。这些函数将任何前导空白视为无效。

调用接口：

```c
int __IML_str_to_i(const char * nptr, size_t n, char ** endptr);
unsigned int __IML_str_to_u(const char * nptr, size_t n, char ** endptr);
long long __IML_str_to_ll(const char * nptr, size_t n, char ** endptr);
unsigned long long __IML_str_to_ull(const char * nptr, size_t n, char ** endptr);
```

**__IML_oct_str_to_i、__IML_oct_str_to_u、__IML_oct_str_to_ll、__IML_oct_str_to_ull**

说明：这些函数将 `nptr` 指向的前 n 个八进制数字（包括可选的 + 或 - 符号）转换为整数值。当 `endptr` 不是空指针时，它指向存储 `nptr` 末尾部分的对象。这些函数将任何前导空白视为无效。

调用接口：

```c
int __IML_oct_str_to_i(const char * nptr,size_t n,char ** endptr);
unsigned int __IML_oct_str_to_u(const char * nptr,size_t n,char ** endptr);
long long __IML_oct_str_to_ll(const char * nptr,size_t n,char ** endptr);
unsigned long long __IML_oct_str_to_ull(const char * nptr,size_t n,char ** endptr);
```

**__IML_hex_str_to_i、__IML_hex_str_to_u、__IML_hex_str_to_ll、__IML_hex_str_to_ull**

说明：这些函数将 `nptr` 指向的前 n 个十六进制数字（包括可选的 + 或 - 符号）转换为整数值。当 `endptr` 不是空指针时，它指向存储 `nptr` 末尾部分的对象。这些函数将任何前导空白视为无效。

调用接口：

```c
int __IML_hex_str_to_i(const char * nptr,size_t n,char ** endptr);
unsigned int __IML_hex_str_to_u(const char * nptr,size_t n,char ** endptr);
long long __IML_hex_str_to_ll(const char * nptr,size_t n,char ** endptr);
unsigned long long __IML_hex_str_to_ull(const char * nptr,size_t n,char ** endptr);
```

# 宏（Macros）

Intel® oneAPI DPC++/C++ 编译器支持 ISO 标准预定义宏以及额外的预定义宏。

注意：不支持单个大写字母的宏。

<!-- ==== PAGE 587 ==== -->

## ISO 标准预定义宏

C 语言的 ISO/ANSI 标准要求符合标准的编译器提供某些预定义宏。

编译器包含标准要求之外的预定义宏。默认预定义宏在 Windows*、Linux* 操作系统之间有所不同。由于 -std 编译器选项，Linux 上也存在差异。

下表列出了 Intel® oneAPI DPC++/C++ 编译器依据该标准提供的宏：

| 宏 | 值 |
| --- | --- |
| `__DATE__` | 编译日期，为 `mm dd yyyy` 形式的 11 字符字符串字面量。如果日小于 10，则在日值前添加一个空格。 |
| `__FILE__` | 表示正在编译的文件名称的字符串字面量。 |
| `__LINE__` | 当前行号，为十进制常量。 |
| `__STDC_HOSTED__` | 仅当使用 `/Qstd=c99` 编译 C 翻译单元时才定义，值为 1。 |
| `__STDC_VERSION__` | 仅当使用 `/Qstd=c99` 编译 C 翻译单元时才定义，值为 199901L。 |
| `__TIME__` | 编译时间，为 `hh:mm:ss` 形式的字符串字面量。 |

另请参阅

- 附加预定义宏

## 附加预定义宏

编译器包含 ISO/ANSI 标准规定的预定义宏，并且还支持下表中列出的预定义宏。

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__AVX__` | Linux<br>Windows | **Linux：** 当指定 `-march=corei7-avx`、`-xAVX` 或更高的处理器定位选项时，定义为 1。<br>**Windows：** 当指定 `/QxAVX` 或更高的处理器定位选项时，定义为 1。 |
| `__AVX2__` | Linux<br>Windows | **Linux：** 当指定 `-march=core-avx2`、`-xCORE-AVX2` 或更高的处理器定位选项时，定义为 1。<br>**Windows：** 当指定 `/QxCORE-AVX2` 或更高的处理器定位选项时，定义为 1。 |

<!-- ==== PAGE 588 ==== -->

注意：指定上述任一选项时，这些选项也会定义宏 AVX。

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__AVX512BW__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）字节和字指令（BWI）的处理器，定义为 1。 |
| `__AVX512CD__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）冲突检测指令（CDI）的处理器，定义为 1。 |
| `__AVX512DQ__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）双字和四字指令（DQI）的处理器，定义为 1。 |
| `__AVX512ER__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）指数和倒数指令的处理器，定义为 1。 |
| `__AVX512F__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）基础指令的处理器，定义为 1。 |
| `__AVX512PF__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）预取指令（PFI）的处理器，定义为 1。 |
| `__AVX512VL__` | Linux<br>Windows | 对于支持 Intel® Advanced Vector Extensions 512（Intel® AVX-512）向量长度扩展（VLE）的处理器，定义为 1。 |
| `__BASE_FILE__` | Linux<br>Windows | 源文件的名称。 |
| `__COUNTER__` | Linux<br>Windows | 定义为 0。 |
| `__cplusplus` | Linux | 编译 C++ 时定义。其值取决于当前生效的 `-std=c++nn` 选项。默认值为 201703L。 |
| `__ELF__` | Linux | 编译开始时定义为 1。 |

<!-- ==== PAGE 589 ==== -->

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__EXCEPTIONS` | Linux | 启用 C++ 异常（C++ 的默认设置）时定义为 1。在 C 中或指定 `-fno-exceptions` 选项时未定义。 |
| `__gnu_linux__` | Linux | 编译开始时定义为 1。 |
| `__GNUC__` | Linux | 定义为 4。 |
| `__GNUC_MINOR__` | Linux | 定义为 2。 |
| `__GNUC_PATCHLEVEL__` | Linux | 定义为 1。 |
| `__GNUG__` | Linux | 编译 C++ 时定义为 4。 |
| `_INTEGRAL_MAX_BITS` | Windows | 定义为 64。 |
| `__INTEL_LLVM_COMPILER` | Linux<br>Windows | 编译器的版本，格式为 VVVVMMUU，其中 VVVV 为主发布版本号，MM 为次发布版本号，UU 为更新号。例如，2023.1 的基础版本表示为 20230100。此符号也能被 CMake 识别。<br>注意：要识别 Intel® oneAPI DPC++/C++ 编译器，必须同时检查 `__INTEL_LLVM_COMPILER` 和 `SYCL_LANGUAGE_VERSION` 是否存在，其中 `SYCL_LANGUAGE_VERSION` 是 SYCL 规范的一部分。 |
| `__INTEL_PREVIEW_BREAKING_CHANGES` | Linux<br>Windows | 允许用户告知编译器他们愿意放弃向后兼容性保证，并允许编译器启用将在下一个主版本中出现的新的向后不兼容变更。当指定编译器选项 `-fpreview-breaking-changes` 时自动设置。所指定的破坏性变更将成为下一个主编译器版本中的默认行为。因此，如果您愿意，该选项可以让您为该版本做好准备。 |

<!-- ==== PAGE 590 ==== -->

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__LIBSYCL_MAJOR_VERSION` | Linux<br>Windows | 设置为 SYCL 运行时库的主版本号。 |
| `__LIBSYCL_MINOR_VERSION` | Linux<br>Windows | 设置为 SYCL 运行时库的次版本号。 |
| `__LIBSYCL_PATCH_VERSION` | Linux<br>Windows | 设置为 SYCL 运行时库的补丁版本号。 |
| `__linux__`、`__linux`、`linux` | Linux | 编译开始时定义为 1。 |
| `__LONG_DOUBLE_SIZE__` | Linux<br>Windows | Linux：定义为 80。Windows：定义为 64。但是，如果指定了 `Qlong-double` 选项，则定义为 80。 |
| `__LONG_MAX__` | Linux<br>Windows | Linux：定义为 9223372036854775807L。Windows：定义为 2147483647L。 |
| `__LP64__` | Linux | 定义为 1。 |
| `_M_X64` | Windows | 定义为 100。 |
| `MKL_ILP64` | Linux<br>Windows | 当在命令行中指定 `-qmkl-ilp64` 或 `/Qmkl-ilp64` 时，或与 `-fsycl -qmkl` 一起使用时，定义为 1。 |
| `__MMX__` | Linux | 定义为 1。 |
| `_MSC_EXTENSIONS` | Windows | 当启用 Microsoft 扩展时定义。 |
| `_MSC_FULL_VER` | Windows | 正在使用的 Visual C++ 版本。 |
| `_MSC_VER` | Windows | 正在使用的 Visual C++ 版本。 |
| `_MT` | Windows | 当使用多线程动态链接库（DLL）时（即指定了 `/MD[d]` 或 `/MT[d]` 选项时），定义为 1。 |
| `__NO_MATH_INLINES` | Linux<br>Windows | 定义为 1。 |
| `_OPENMP` | Linux<br>Windows | 当您指定 `[q 或 Q]openmp` 选项时，默认值为 202011。 |
| `__OPTIMIZE__` | Linux | 使用优化时定义为 1。 |

<!-- ==== PAGE 591 ==== -->

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__OPTIMIZE__` | Windows | 如果指定或生效了 `-O0` 选项，则不定义。 |
| `__pentium4`、`__pentium4__` | Linux | 定义为 1。 |
| `__PIC__`、`__pic__` | Linux<br>Windows | Linux：当指定 `-fpic` 选项时定义为 1。Windows：定义为 2。 |
| `__PTRDIFF_TYPE__` | Linux<br>Windows | Linux：定义为 long int。Windows：定义为 long long int。 |
| `__REGISTER_PREFIX__` | Linux | 设置在汇编语言中应用于 CPU 寄存器名称的前缀。 |
| `RESTRICT_WRITE_ACCESS_TO_CONSTANT_PTR` | Linux<br>Windows | 由于实现限制，默认情况下不会诊断对从 constant_ptr 获取的原始指针进行写入的行为。您可以通过设置 `RESTRICT_WRITE_ACCESS_TO_CONSTANT_PTR` 宏来启用诊断，该宏允许 constant_ptr 使用常量指针（constant pointer）作为底层指针类型。启用该宏后，从 constant_ptr 到原始指针的转换返回常量指针，且前端（front end）会对写入 const 指针的行为进行诊断。此行为不符合 SYCL 规范，因为 constant_ptr 到底层指针类型的转换将返回不带任何附加限定符的指针。此宏默认禁用。 |
| `__SIZE_TYPE__` | Linux<br>Windows | Linux：定义为 unsigned long int。Windows：定义为 unsigned long long int。 |
| `__SSE__` | Linux<br>Windows | 对于支持 SSE 指令的处理器，定义为 1。 |
| `__SSE2__` | Linux<br>Windows | 对于支持 Intel® SSE2 指令的处理器，定义为 1。 |

<!-- ==== PAGE 592 ==== -->

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__SSE3__` | Linux<br>Windows | 对于支持 Intel® SSE3 指令的处理器，定义为 1。 |
| `__SSE4_1__` | Linux<br>Windows | 对于支持 Intel® SSE4 指令的处理器，定义为 1。 |
| `__SSE4_2__` | Linux<br>Windows | 对于支持 SSSE4 指令的处理器，定义为 1。 |
| `__SSSE3__` | Linux<br>Windows | 对于支持 SSSE3 指令的处理器，定义为 1。 |
| `__SYCL_COMPILER_VERSION` | Linux<br>Windows | SYCL 库的构建日期，格式为 YYYYMMDD。<br>注意：仅在源代码中包含 SYCL 库头文件之后才可用。 |
| `SYCL2020_CONFORMANT_APIS`（已弃用） | Linux<br>Windows | 启用对 SYCL 2020 规范的一致性支持。它的用处在于，当前某些实现可能被广泛使用但并不符合该规范。定义此宏时，它目前对 API 没有影响。 |
| `SYCL2020_DISABLE_DEPRECATION_WARNINGS` | Linux<br>Windows | 禁用由使用 SYCL 1.2.1 API（这些 API 在 SYCL 2020 中已弃用）而产生的警告。 |
| `SYCL_DISABLE_DEPRECATION_WARNINGS` | Linux<br>Windows | 禁用 SYCL 运行时头文件中的所有弃用警告，包括 SYCL 1.2.1 弃用警告。 |
| `SYCL_DISABLE_IMAGE_ASPECT_WARNING` | Linux<br>Windows | 禁用调用 `device::has(aspect::image)` 和 `platform::has(aspect::image)` 时发出的警告诊断信息。 |
| `SYCL_FALLBACK_ASSERT` | Linux<br>Windows | 定义为非零值时，即使在没有原生支持的设备上也会启用回退断言（fallback assert）功能。此过程会增加与提交调用 `assert()` 的内核（kernel）相关的开销。当此宏定义为 '0' 或未定义时，检测内核中断言失败的逻辑被禁用，因此断言失败不会导致打印消息，也不会导致程序中止。某些设备对断言具有原生支持。无论是否定义此宏，这些设备上始终启用检测断言失败的逻辑，因为该逻辑不会增加任何额外开销。您可以通过 `aspect::ext_oneapi_native_assert` 检查设备是否对 `assert()` 具有原生支持。此宏默认未定义。 |

<!-- ==== PAGE 593 ==== -->

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `SYCL_LANGUAGE_VERSION` | Linux<br>Windows | 反映实现所支持的 SYCL 语言版本号和修订版的整数。启用对 SYCL 2020 规范的一致性支持。 |
| `SYCL_USE_NATIVE_FP_ATOMICS` | Linux<br>Windows | 使函数能够在目标设备上生成内建浮点原子操作。如果目标设备不支持浮点原子操作，则改用模拟原子操作。默认启用。 |
| `unix`、`__unix`、`__unix__` | Linux | 定义为 1。 |
| `__USER_LABEL_PREFIX__` | Linux | 在汇编语言中应用于用户标签的前缀。 |
| `__VERSION__` | Linux | 编译器版本字符串。 |
| `__WCHAR_T` | Linux | 定义为 1。 |
| `_WCHAR_T_DEFINED` | Windows | 当指定 `/Zc:wchar_t` 选项或头文件中定义了 wctype_t 时定义。 |
| `__WCHAR_TYPE__` | Linux<br>Windows | Linux：定义为 int。Windows：定义为 unsigned short int。 |
| `_WCTYPE_T_DEFINED` | Windows | 当头文件中定义了 wctype_t 时定义。 |
| `_WIN64` | Windows | 定义为 1。 |
| `__WINT_TYPE__` | Linux | Linux：定义为 unsigned int。 |

<!-- ==== PAGE 594 ==== -->

| 宏 | 操作系统支持 | 说明 |
| --- | --- | --- |
| `__WINT_TYPE__` | Windows | Windows：定义为 unsigned short int。 |
| `__x86_64`、`__x86_64__` | Linux | 定义为 1。 |

另请参阅

- `arch` 编译器选项
- `march` 编译器选项
- `m` 编译器选项
- `D` 编译器选项
- `U` 编译器选项
- `qopenmp, Qopenmp` 编译器选项
- `x, Qx` 编译器选项
- ISO 标准预定义宏

## 使用预定义宏指定 Intel® 编译器

本主题说明如何使用预定义宏来指定 Intel® 编译器或 Intel 编译器的版本。

### 用于指定编译器和版本的预定义宏

您可以使用以下预定义宏来调用特定的编译器或编译器的某个版本：

| 编译器 | 用于与其他编译器区分的预定义宏 | 备注 |
| --- | --- | --- |
| Intel® DPC++ Compiler | `SYCL_LANGUAGE_VERSION`<br>`__INTEL_LLVM_COMPILER`<br>`__VERSION` | `SYCL_LANGUAGE_VERSION` 在 SYCL 规范中定义，所有 SYCL 编译器都应定义它。`__INTEL_LLVM_COMPILER` 用于选择编译器。`__VERSION` 用于选择编译器版本。 |
| Intel® C++ Compiler | `__INTEL_LLVM_COMPILER`<br>`__VERSION` | `__INTEL_LLVM_COMPILER` 用于选择编译器。`__VERSION` 用于选择编译器版本。 |

### Intel® DPC++ 编译器的预定义宏

以下示例使用 `#if defined(SYCL_LANGUAGE_VERSION) && defined (__INTEL_LLVM_COMPILER)` 定义一个专用于 Intel® DPC++ 编译器的代码块：

```cpp
#if defined(SYCL_LANGUAGE_VERSION) && defined (__INTEL_LLVM_COMPILER)
   // code specific for Intel DPC++ Compiler below
   // ... ...
   // example only
   std::cout << "SYCL_LANGUAGE_VERSION: " << SYCL_LANGUAGE_VERSION << std::endl;
```
