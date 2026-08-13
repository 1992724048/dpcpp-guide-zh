<!-- ==== PAGE 316 ==== -->
### fstack-security-check

默认

`-fno-stack-security-check`

编译器不检测缓冲区溢出（buffer overruns）。

说明

此选项决定编译器是否生成代码来检测某些覆盖返回地址的缓冲区溢出。这是一种常用于利用未强制执行缓冲区大小限制的代码的攻击技术。

此选项始终使用 Intel 实现。

有关此功能的 gcc 兼容版本，请参阅选项 `fstack-protector`。

注意：
此选项仅适用于主机编译。启用卸载（offload）时，它不影响设备特定的编译。

IDE 等效选项

无

替代选项

- Linux: 无
- Windows: `/GS`

另请参阅

- `fstack-protector` 编译器选项
- `GS` 编译器选项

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
