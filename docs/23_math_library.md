<!-- ==== PAGE 816 ==== -->

# Compiler Math Library（编译器数学库）

Intel® oneAPI DPC++/C++ 编译器包含一个数学软件库（mathematical software library），其中包含高度优化且非常精确的数学函数。这些函数常用于科学或图形应用程序，以及其他严重依赖浮点运算的程序。要包含对 C99 `_Complex` 数据类型的支持，请使用 [Q]std=c99 编译器选项。

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型（prototypes）。

注意：Intel 的 math.h 头文件与 GCC 数学库 libm 兼容，但它不会导致链接 GCC 数学库。源代码可以使用 gcc 或 icx 构建。数学库的头文件 mathimf.h 包含仅在数学库中才能找到的附加函数。源代码只能使用该编译器和库来构建。

数学库中的 long double 函数（例如 expl 或 logl）与 Microsoft 库在 ABI 上不兼容。Intel 编译器和库支持 80 位 long double 数据类型（请参阅 Qlong-double 选项的说明）。为了获得最大兼容性，请将 math.h 或 mathimf.h 头文件与数学库一起使用。

## Compiler Math Libraries for Linux（适用于 Linux 的编译器数学库）

应用程序所链接的数学库取决于所指定的编译或链接选项。

| 库 | 说明 |
| --- | --- |
| libimf.a | 默认静态数学库。 |
| libimf.so | 默认共享数学库。 |

注意：数学库包含针对各种 Intel 平台的性能优化实现。默认情况下，会在运行时为底层硬件选择最佳实现。多线程代码的库调度（dispatch）可能导致表面上的数据竞争（data race），某些软件分析工具可能会检测到这些竞争。但是，只要线程运行在具有相同 CPUID 的核心上，这些数据竞争就是无害的，无需担心。

## Compiler Math Libraries for Windows（适用于 Windows 的编译器数学库）

应用程序所链接的数学库取决于所指定的编译或链接选项。

| 库 | 选项 | 说明 |
| --- | --- | --- |
| libm.lib |  | 默认静态数学库。 |
| libmmt.lib | /MT | 多线程静态数学库。 |
| libmmd.lib | /MD | 动态链接数学库。 |
| libmmdd.lib | /MDd | 动态链接的调试数学库。 |
| libmmds.lib |  | 使用 /MD 选项编译的静态版本。 |

<!-- ==== PAGE 817 ==== -->

## oneAPI and OpenCL™ Considerations（oneAPI 与 OpenCL™ 注意事项）

目前，oneAPI 使用 OpenCL 规范来确定 OpenCL 数学函数的 ULP 精度。有关其精度和准确性的详细信息（包括单精度和双精度函数的表格），可在 Khronos OpenCL 规范的「以 ULP 表示相对误差」（Relative Error as ULPs）一节中找到。

数学函数在不同设备上具有不同的精度级别。OpenCL 规范对最大 ULP 误差设置了限制（在适用的情况下），但个别设备可能提供更精确的实现。如果 OpenCL 实现是针对 CPU 使用而优化的，则相同的代码在 GPU 设备上可能无法正常工作。

另请参阅

- 数学函数列表（Math Function List）
- Qlong-double 编译器选项
- MD 编译器选项
- MT 编译器选项
- std、Qstd 编译器选项

## Use the Compiler Math Library（使用编译器数学库）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

要使用编译器数学库，请在程序中包含头文件 mathimf.h。如果使用编译器进行链接，则默认使用数学库。

### Use Real Functions（使用实数函数）

以下示例向您展示如何使用数学库。编译此示例并运行程序后，程序应显示 x 的正弦值。

**Linux**

```c
// real_math.c
#include <stdio.h> 
#include <mathimf.h>
int main() {
 float fp32bits;
 double fp64bits;
 long double fp80bits;
 long double pi_by_four = 3.141592653589793238/4.0;
// pi/4 radians is about 45 degrees
 fp32bits = (float) pi_by_four; // float approximation to pi/4
 fp64bits = (double) pi_by_four; // double approximation to pi/4
 fp80bits = pi_by_four; // long double (extended) approximation to pi/4
// The sin(pi/4) is known to be 1/sqrt(2) or approximately .7071067 
 printf("When x = %8.8f, sinf(x) = %8.8f \n", fp32bits, sinf(fp32bits));
 printf("When x = %16.16f, sin(x) = %16.16f \n", fp64bits, sin(fp64bits));
 printf("When x = %20.20Lf, sinl(x) = %20.20Lf \n", fp80bits, sinl(fp80bits));
 return 0; 
}
```

在 Linux 平台上，使用以下命令编译示例代码：

```bash
icx real_math.c
```

<!-- ==== PAGE 818 ==== -->

**Windows**

```c
// real_math.c 
#include <stdio.h> 
#include <mathimf.h>
int main() {
  float fp32bits;
  double fp64bits;
// /Qlong-double compiler option required because, without it, 
// long double types are mapped to doubles. 
  long double fp80bits;
  long double pi_by_four = 3.141592653589793238/4.0;
// pi/4 radians is about 45 degrees
  fp32bits = (float) pi_by_four;
// float approximation to pi/4
  fp64bits = (double) pi_by_four; 
// double approximation to pi/4
  fp80bits = pi_by_four;
// long double (extended) approximation to pi/4 
// The sin(pi/4) is known to be 1/sqrt(2) or approximately .7071067
  printf("When x = %8.8f, sinf(x) = %8.8f \n",
  fp32bits, sinf(fp32bits));
  printf("When x = %16.16f, sin(x) = %16.16f \n", 
  fp64bits, sin(fp64bits));
  printf("When x = %20.20f, sinl(x) = %20.20f \n", 
  (double) fp80bits, (double) sinl(fp80bits));
// printf() does not support the printing of long doubles 
// on Microsoft Windows, so fp80bits is cast to double in this example. 
  return 0; 
}
```

由于 real_math.c 程序包含 long double 数据类型，请在命令行中使用 /Qlong-double 和 /Qpc80 编译器选项。

在 Windows 平台上，使用以下命令编译示例代码：

```bash
icx /Qlong-double /Qpc80 real_math.c 
```

### Use Complex Functions（使用复数函数）

编译此示例并运行程序后，您应得到以下结果：

```text
When z = 1.0000000 + 0.7853982 i, cexpf(z) = 1.9221154 + 1.9221156 i
When z = 1.000000000000 + 0.785398163397 i, cexp(z) = 1.922115514080 + 1.922115514080 i
```

**Linux 和 Windows**

```c
// complex_math.c
#include <stdio.h> 
#include <complex.h>

<!-- ==== PAGE 819 ==== -->

int main() {
  float _Complex c32in,c32out;
  double _Complex c64in,c64out;
  double pi_by_four= 3.141592653589793238/4.0;
  c64in = 1.0 + I * pi_by_four;
// Create the double precision complex number 1 + (pi/4)  i 
// where I is the imaginary unit.
  c32in = (float _Complex) c64in;
// Create the float complex value from the double complex value.
  c64out = cexp(c64in);
  c32out = cexpf(c32in);
// Call the complex exponential, 
// cexp(z) = cexp(x+iy) = e^ (x + i y) = e^x  (cos(y) + i sin(y))
 printf("When z = %7.7f + %7.7f i, cexpf(z) = %7.7f + %7.7f i \n"
 ,crealf(c32in),cimagf(c32in),crealf(c32out),cimagf(c32out));
 printf("When z = %12.12f + %12.12f i, cexp(z) = %12.12f + %12.12f i \n"
 ,creal(c64in),cimag(c64in),creal(c64out),cimagf(c64out));
  return 0; 
}
```

由于此示例程序包含 `_Complex` 数据类型，请在命令行中包含 [Q]std=c99 编译器选项。例如：

**Linux**

```bash
icx -std=c99 complex_math.c
```

**Windows**

```bash
icx /Qstd=c99 complex_math.c
```

注意：`_Complex` 数据类型在 C 程序中受支持，但在 C++ 程序中不受支持。

### Exception Conditions（异常条件）

如果您使用可能产生未定义结果的参数调用数学函数，则会向系统变量 errno 分配一个错误编号。数学函数错误通常是域错误（domain error）或范围错误（range error）。

**域错误（Domain errors）**：由超出函数定义域的参数引起。例如，acos 仅对 -1 到 +1（含）之间的参数有定义。尝试计算 acos(-2) 或 acos(3) 会导致域错误，此时返回值为 QNaN。

**范围错误（Range errors）**：当数学上有效的参数导致函数值超出浮点数据类型可表示值的范围时发生。尝试计算 exp(1000) 会导致范围错误，此时返回值为 INF。

发生域错误或范围错误时，会为 errno 分配以下值：

- 域错误（EDOM）：errno = 33
- 范围错误（ERANGE）：errno = 34

<!-- ==== PAGE 820 ==== -->

以下示例演示如何读取 EDOM 和 ERANGE 错误的 errno 值。

```c
// errno.c
#include <errno.h> 
#include <mathimf.h> 
#include <stdio.h> 
int main(void) { 
  double neg_one=-1.0;
  double zero=0.0; 
// The natural log of a negative number is considered a domain error - EDOM
  printf("log(%e) = %e and errno(EDOM) = %d \n",neg_one,log(neg_one),errno); 
// The natural log of zero is considered a range error - ERANGE
  printf("log(%e) = %e and errno(ERANGE) = %d \n",zero,log(zero),errno); 
}
```

-fmath-errno 选项（默认禁用）对于完整的 errno 支持是必需的。没有它，编译器可能会通过避免写入 errno 来优化代码。出于性能原因，除非应用程序明确需要，否则不建议使用此选项。-ffast-math 选项（默认禁用）会覆盖 -fmath-errno。

对于本节中的数学函数，在适用的情况下会列出相应的 errno 值。

### Other Considerations（其他注意事项）

某些数学函数会由编译器自动内联（inlined）。实际内联的函数可能有所不同，并且可能取决于所使用的任何向量化（vectorization）或特定于处理器的编译选项。您可以通过使用 -fno-builtin 选项（Linux）或 /Oi- 选项（Windows）编译程序来禁用所有函数的自动内联展开。

强烈建议在调用数学库超越函数（transcendental functions）并以默认优化级别或更高优化级别编译时，使用默认舍入模式（round-to-nearest-even，舍入到最近偶数）。这些函数的更快实现（在延迟和/或吞吐量方面）是在默认的舍入到最近偶数模式下验证的。使用其他舍入模式可能会使这些更快实现生成的结果精度降低，或设置意外的浮点状态标志。通过使用 -fp-model strict 选项（Linux）或 /fp: strict 选项（Windows）可以避免这种行为。此选项会警告编译器不要假定浮点环境的默认设置。

注意：64 位十进制超越函数依赖于二进制 double 扩展精度算术。要获得准确的结果，调用 64 位十进制超越函数的用户应用程序应确保 x87 单元以 80 位精度（64 位二进制有效数字）运行。在默认 x87 精度不是 80 位的环境中（例如 Windows），可以通过使用 /Qpc80 选项编译应用程序源文件将其设置为 80 位。

更改默认精度控制或舍入模式可能会影响某些数学函数返回的结果。

在运行 Windows 操作系统的 Intel® 64 架构中使用某些数据类型时，以下编译器选项很重要：

- /Qlong-double：在编译需要支持 long double 数据类型（80 位浮点）的程序时，使用此选项。没有此选项，编译将成功，但 long double 数据类型将映射为 double 数据类型。
- /Qstd=c99：在编译需要支持 `_Complex` 数据类型的程序时，使用此选项。

<!-- ==== PAGE 821 ==== -->

另请参阅

- fbuiltin、Oi 编译器选项
- fmath-errno 编译器选项
- fp-model、fp 编译器选项
- Qlong-double 编译器选项
- std、Qstd 编译器选项
- 性能调优（Tuning Performance）

## Math Function List（数学函数列表）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学函数按函数类型列在下方。

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

| 函数类型 | 名称 |
| --- | --- |
| 三角函数（Trigonometric Functions） | acos |
|  | acosd |
|  | acospi |
|  | asin |
|  | asind |
|  | asinpi |
|  | atan |
|  | atan2 |
|  | atan2pi |
|  | atand |
|  | atan2d |
|  | atand2 |
|  | atanpi |
|  | cos |
|  | cosd |
|  | cospi |
|  | cot |
|  | cotd |

<!-- ==== PAGE 822 ==== -->

| 函数类型 | 名称 |
| --- | --- |
|  | sin |
|  | sincos |
|  | sincosd |
|  | sind |
|  | sinpi |
|  | tan |
|  | tand |
|  | tanpi |
| 双曲函数（Hyperbolic Functions） | acosh |
|  | asinh |
|  | atanh |
|  | cosh |
|  | sinh |
|  | sinhcosh |
|  | tanh |
| 指数函数（Exponential Functions） | cbrt |
|  | exp |
|  | exp10 |
|  | exp2 |
|  | expm1 |
|  | frexp |
|  | hypot |
|  | invsqrt |
|  | ilogb |
|  | ldexp |
|  | log |
|  | log10 |
|  | log1p |
|  | log2 |
|  | logb |
|  | pow |

<!-- ==== PAGE 823 ==== -->

| 函数类型 | 名称 |
| --- | --- |
|  | pow2o3 |
|  | pow3o2 |
|  | powr |
|  | scalb |
|  | scalbln |
|  | scalbn |
|  | sqrt |
| 特殊函数（Special Functions） | annuity |
|  | cdfnorm |
|  | cdfnorminv |
|  | compound |
|  | erf |
|  | erfcx |
|  | erfc |
|  | erfcinv |
|  | erfinv |
|  | gamma |
|  | gamma_r |
|  | j0 |
|  | j1 |
|  | jn |
|  | lgamma |
|  | lgamma_r |
|  | tgamma |
|  | y0 |
|  | y1 |
|  | yn |
| 最近整数函数（Nearest Integer Functions） | ceil |
|  | floor |
|  | llrint |
|  | llround |

<!-- ==== PAGE 824 ==== -->

| 函数类型 | 名称 |
| --- | --- |
|  | lrint |
|  | lround |
|  | modf |
|  | nearbyint |
|  | rint |
|  | round |
|  | trunc |
| 余数函数（Remainder Functions） | fmod |
|  | remainder |
|  | remquo |
| 杂项函数（Miscellaneous Functions） | copysign |
|  | fabs |
|  | fdim |
|  | finite |
|  | fma |
|  | fmax |
|  | fmin |
|  | fpclassify |
|  | isfinite |
|  | isgreater |
|  | isgreaterequal |
|  | isinf |
|  | isless |
|  | islessequal |
|  | islessgreater |
|  | isnan |
|  | isnormal |
|  | isunordered |
|  | maxmag |
|  | minmag |
|  | nan |

<!-- ==== PAGE 825 ==== -->

| 函数类型 | 名称 |
| --- | --- |
|  | nextafter |
|  | nexttoward |
|  | signbit |
|  | significand |
| 复数函数（Complex Functions） | cabs |
|  | cacos |
|  | cacosh |
|  | carg |
|  | casin |
|  | casinh |
|  | catan |
|  | catanh |
|  | ccos |
|  | cexp |
|  | cexp2 |
|  | cimag |
|  | cis |
|  | clog |
|  | clog10 |
|  | conj |
|  | ccosh |
|  | cpow |
|  | cproj |
|  | creal |
|  | csin |
|  | csinh |
|  | csqrt |
|  | ctan |
|  | ctanh |

## Trigonometric Functions（三角函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

<!-- ==== PAGE 826 ==== -->

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下三角函数：

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

### acos

说明：acos 函数返回 x 的反余弦主值，取值范围为 [0, pi] 弧度，其中 x 在区间 [-1,1] 内。

errno：EDOM，当 |x| > 1 时

调用接口：

```c
double acos(double x);
long double acosl(long double x);
float acosf(float x);
_Float16 acosf16(_Float16 x);
```

### acosd

说明：acosd 函数返回 x 的反余弦主值，取值范围为 [0,180] 度，其中 x 在区间 [-1,1] 内。

errno：EDOM，当 |x| > 1 时

调用接口：

```c
double acosd(double x);
long double acosdl(long double x);
float acosdf(float x);
_Float16 acosdf16(_Float16 x);
```

### acospi

说明：acospi 函数返回 x 的反余弦主值除以 pi，取值范围为 [0,1]，其中 x 在区间 [-1,1] 内。

errno：EDOM，当 |x| > 1 时

调用接口：

```c
double acospi(double x);
float acospif(float x);
_Float16 acospif16(_Float16 x);
```

### asin

说明：asin 函数返回 x 的反正弦主值，取值范围为 [-pi/2, +pi/2] 弧度，其中 x 在区间 [-1,1] 内。

errno：EDOM，当 |x| > 1 时

调用接口：

```c
double asin(double x);
long double asinl(long double x);
```

<!-- ==== PAGE 827 ==== -->

```c
float asinf(float x);
_Float16 asinf16(_Float16 x);
```

### asind

说明：asind 函数返回 x 的反正弦主值，取值范围为 [-90,90] 度，其中 x 在区间 [-1,1] 内。

errno：EDOM，当 |x| > 1 时

调用接口：

```c
double asind(double x);
long double asindl(long double x);
float asindf(float x);
_Float16 asindf16(_Float16 x);
```

### asinpi

说明：asinpi 函数返回 x 的反正弦主值除以 pi，取值范围为 [-1/2,1/2] 度，其中 x 在区间 [-1,1] 内。

errno：EDOM，当 |x| > 1 时（结果除以 pi）

调用接口：

```c
double asinpi(double x);
float asinpif(float x);
_Float16 asinpif16(_Float16 x);
```

### atan

说明：atan 函数返回 x 的反正切主值，取值范围为 [-pi/2, +pi/2] 弧度。

调用接口：

```c
double atan(double x);
long double atanl(long double x);
float atanf(float x);
_Float16 atanf16(_Float16 x);
```

### atan2

说明：atan2 函数返回 y/x 的反正切主值，取值范围为 [-pi, +pi] 弧度。

errno：EDOM，当 x = 0 且 y = 0 时

调用接口：

```c
double atan2(double y, double x);
long double atan2l(long double y, long double x);
float atan2f(float y, float x);
_Float16 atan2f16(_Float16 y, _Float16 x);
```

### atan2pi

说明：atan2pi 函数返回 y/x 的反正切主值除以 pi，取值范围为 [-1, +1]。

errno：EDOM，当 x = 0 且 y = 0 时

调用接口：

<!-- ==== PAGE 828 ==== -->

```c
double atan2pi(double y, double x);
float atan2pif(float y, float x);
_Float16 atan2pif16(_Float16 y, _Float16 x);
```

### atand

说明：atand 函数返回 x 的反正切主值，取值范围为 [-90,90] 度。

调用接口：

```c
double atand(double x);
long double atandl(long double x);
float atandf(float x);
_Float16 atandf16(_Float16 x);
```

### atan2d

说明：atan2d 函数返回 y/x 的反正切主值，取值范围为 [-180, +180] 度。

errno：EDOM，当 x = 0 且 y = 0 时

调用接口：

```c
double atan2d(double x, double y);
long double atan2dl(long double x, long double y);
float atan2df(float x, float y);
_Float16 atan2df16(_Float16 x, _Float16 y);
```

### atand2

说明：atand2 函数返回 y/x 的反正切主值，取值范围为 [-180, +180] 度。

errno：EDOM，当 x = 0 且 y = 0 时

调用接口：

```c
double atand2(double x, double y);
long double atand2l(long double x, long double y);
float atand2f(float x, float y);
_Float16 atand2f16(_Float16 x, _Float16 y);
```

### atanpi

说明：atanpi 函数返回 x 的反正切主值除以 pi，取值范围为 [-1/2, +1/2]。

调用接口：

```c
double atanpi(double x);
float atanpif(float x);
_Float16 atanpif16(_Float16 x);
```

### cos

说明：cos 函数返回以弧度度量的 x 的余弦值。

调用接口：

```c
double cos(double x);
long double cosl(long double x);
float cosf(float x);
```

<!-- ==== PAGE 829 ==== -->

```c
_Float16 float cosf16(_Float16 x);
```

### cosd

说明：cosd 函数返回以角度度量的 x 的余弦值。

调用接口：

```c
double cosd(double x);
long double cosdl(long double x);
float cosdf(float x);
_Float16 cosdf16(_Float16 x);
```

### cospi

说明：cospi 函数返回 x 乘以 pi 的余弦值，即 cos(x*pi)。

调用接口：

```c
double cospi(double x);
float cospif(float x);
_Float16 cospif16(_Float16);
```

### cot

说明：cot 函数返回以弧度度量的 x 的余切值。

errno：ERANGE，当 x = 0 时发生溢出情况

调用接口：

```c
double cot(double x);
long double cotl(long double x);
float cotf(float x);
_Float16 cotf16(_Float16 x);
```

### cotd

说明：cotd 函数返回以角度度量的 x 的余切值。

errno：ERANGE，当 x = 0 时发生溢出情况

调用接口：

```c
double cotd(double x);
long double cotdl(long double x);
float cotdf(float x);
_Float16 cotdf16(_Float16 x);
```

### sin

说明：sin 函数返回以弧度度量的 x 的正弦值。

调用接口：

```c
double sin(double x);
long double sinl(long double x);
float sinf(float x);
_Float16 sinf16(_Float16 x);
```

### sincos

说明：sincos 函数同时返回以弧度度量的 x 的正弦值和余弦值。

调用接口：

<!-- ==== PAGE 830 ==== -->

```c
void sincos(double x, double *sinval, double *cosval);
void sincosl(long double x, long double *sinval, long double *cosval);
void sincosf(float x, float *sinval, float *cosval);
void sincosf16(_Float16 x, _Float16 *sinval, _Float16 *cosval);
```

### sincosd

说明：sincosd 函数同时返回以角度度量的 x 的正弦值和余弦值。

调用接口：

```c
void sincosd(double x, double *sinval, double *cosval);
void sincosdl(long double x, long double *sinval, long double *cosval);
void sincosdf(float x, float *sinval, float *cosval);
void sincosdf16(_Float16 x, _Float16 *sinval, _Float16 *cosval);
```

### sind

说明：sind 函数计算以角度度量的 x 的正弦值。

调用接口：

```c
double sind(double x);
long double sindl(long double x);
float sindf(float x);
_Float16 sindf16((_Float16 x);
```

### sinpi

说明：sinpi 函数返回 x 乘以 pi 的正弦值，即 sin(x*pi)。

调用接口：

```c
double sinpi(double x);
float sinpif(float x);
_Float16 sinpif16(_Float16 x);
```

### tan

说明：tan 函数返回以弧度度量的 x 的正切值。

调用接口：

```c
double tan(double x);
long double tanl(long double x);
float tanf(float x);
_Float16 tanf16(_Float16 x);
```

### tand

说明：tand 函数返回以角度度量的 x 的正切值。

errno：ERANGE，发生溢出情况时

调用接口：

```c
double tand(double x);
long double tandl(long double x);
float tandf(float x);
_Float16 tandf16(_Float16 x);
```

<!-- ==== PAGE 831 ==== -->

### tanpi

说明：tanpi 函数返回 x 乘以 pi 的正切值，即 tan(x*pi)。

调用接口：

```c
double tanpi(double x);
float tanpif(float x);
_Float16 tanpif16(_Float16 x);
```

## Hyperbolic Functions（双曲函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下双曲函数：

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

### acosh

说明：acosh 函数返回 x 的反双曲余弦值。

errno：EDOM，当 x < 1 时

调用接口：

```c
double acosh(double x);
long double acoshl(long double x);
float acoshf(float x);
_Float16 acoshf16(_Float16 x);
```

### asinh

说明：asinh 函数返回 x 的反双曲正弦值。

调用接口：

```c
double asinh(double x);
long double asinhl(long double x);
float asinhf(float x);
_Float16 asinhf16(_Float16 x);
```

### atanh

说明：atanh 函数返回 x 的反双曲正切值。

errno：

- EDOM，当 |x| > 1 时
- ERANGE，当 x = 1 时

调用接口：

```c
double atanh(double x);
long double atanhl(long double x);
float atanhf(float x);
```

<!-- ==== PAGE 832 ==== -->

```c
_Float16 atanhf16(_Float16 x);
```

### cosh

说明：cosh 函数返回 x 的双曲余弦值，即 (e^x + e^-x)/2。

errno：ERANGE，发生溢出情况时

调用接口：

```c
double cosh(double x);
long double coshl(long double x);
float coshf(float x);
_Float16 coshf16(_Float16 x);
```

### sinh

说明：sinh 函数返回 x 的双曲正弦值，即 (e^x - e^-x)/2。

errno：ERANGE，发生溢出情况时

调用接口：

```c
double sinh(double x);
long double sinhl(long double x);
float sinhf(float x);
_Float16 sinhf16(_Float16 x);
```

### sinhcosh

说明：sinhcosh 函数同时返回 x 的双曲正弦值和双曲余弦值。

errno：ERANGE，发生溢出情况时

调用接口：

```c
void sinhcosh(double x, double *sinval, double *cosval);
void sinhcoshl(long double x, long double *sinval, long double *cosval);
void sinhcoshf(float x, float *sinval, float *cosval);
void sinhcoshf16(_Float16 x, _Float16 *sinval, _Float16 *cosval);
```

### tanh

说明：tanh 函数返回 x 的双曲正切值，即 (e^x - e^-x) / (e^x + e^-x)。

调用接口：

```c
double tanh(double x);
long double tanhl(long double x);
float tanhf(float x);
_Float16 tanhf16(_Float16 x);
```

## Exponential Functions（指数函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下指数函数：

<!-- ==== PAGE 833 ==== -->

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

### cbrt

说明：cbrt 函数返回 x 的立方根。

调用接口：

```c
double cbrt(double x);
long double cbrtl(long double x);
float cbrtf(float x);
_Float16 cbrtf16(_Float16 x);
```

### exp

说明：exp 函数返回 e 的 x 次幂，即 e^x。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double exp(double x);
long double expl(long double x);
float expf(float x);
_Float16 expf16(_Float16 x);
```

### exp10

说明：exp10 函数返回 10 的 x 次幂，即 10^x。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double exp10(double x);
long double exp10l(long double x);
float exp10f(float x);
_Float16 exp10f16(_Float16 x);
```

### exp2

说明：exp2 函数返回 2 的 x 次幂，即 2^x。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double exp2(double x);
long double exp2l(long double x);
float exp2f(float x);
_Float16 exp2f16(_Float16 x);
```

### expm1

说明：expm1 函数返回 e 的 x 次幂减 1，即 e^x - 1。

errno：ERANGE，发生溢出情况时

调用接口：

<!-- ==== PAGE 834 ==== -->

```c
double expm1(double x);
long double expm1l(long double x);
float expm1f(float x);
_Float16 expm1f16(_Float16 x);
```

### frexp

说明：frexp 函数将浮点数 x 转换为 [1/2, 1) 区间内的有符号规格化分数乘以 2 的整数次幂。返回有符号规格化分数，整数指数存储在 exp 位置。

调用接口：

```c
double frexp(double x, int *exp);
long double frexpl(long double x, int *exp);
float frexpf(float x, int *exp);
_Float16 frexpf16(_Float16 x, int *exp);
```

### hypot

说明：hypot 函数返回 (x^2 + y^2) 的平方根。

errno：ERANGE，发生溢出情况时

调用接口：

```c
double hypot(double x, double y);
long double hypotl(long double x, long double y);
float hypotf(float x, float y);
_Float16 hypotf16(_Float16 x, _Float16 y);
```

### ilogb

说明：ilogb 函数返回 x 的以 2 为底的指数，结果为有符号 int 值。

errno：ERANGE，当 x = 0 时

调用接口：

```c
int ilogb(double x);
int ilogbl(long double x);
int ilogbf(float x);
int ilogbf16(_Float16 x);
```

### invsqrt

说明：invsqrt 函数返回平方根的倒数。

调用接口：

```c
double invsqrt(double x);
long double invsqrtl(long double x);
float invsqrtf(float x);
_Float16 invsqrtf16(_Float16 x);
```

### ldexp

说明：ldexp 函数返回 x*2^exp，其中 exp 是一个整数值。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double ldexp(double x, int exp);
```

<!-- ==== PAGE 835 ==== -->

```c
long double ldexpl(long double x, int exp);
float ldexpf(float x, int exp);
_Float16 ldexpf16(_Float16 x, int exp);
```

### log

说明：log 函数返回 x 的自然对数，即 ln(x)。

errno：EDOM，当 x < 0 时

errno：ERANGE，当 x = 0 时

调用接口：

```c
double log(double x);
long double logl(long double x);
float logf(float x);
_Float16 logf16(_Float16 x);
```

### log10

说明：log10 函数返回 x 的以 10 为底的对数，即 log10(x)。

errno：EDOM，当 x < 0 时

errno：ERANGE，当 x = 0 时

调用接口：

```c
double log10(double x);
long double log10l(long double x);
float log10f(float x);
_Float16 log10f16(_Float16 x);
```

### log1p

说明：log1p 函数返回 (x+1) 的自然对数，即 ln(x + 1)。

errno：EDOM，当 x < -1 时

errno：ERANGE，当 x = -1 时

调用接口：

```c
double log1p(double x);
long double log1pl(long double x);
float log1pf(float x);
_Float16 log1pf16(_Float16 x);
```

### log2

说明：log2 函数返回 x 的以 2 为底的对数，即 log2(x)。

errno：EDOM，当 x < 0 时

errno：ERANGE，当 x = 0 时

调用接口：

```c
double log2(double x);
long double log2l(long double x);
float log2f(float x);
_Float16 log2f16(_Float16 x);
```

### logb

说明：logb 函数返回 x 的有符号指数。

<!-- ==== PAGE 836 ==== -->

errno：EDOM，当 x = 0 时

调用接口：

```c
double logb(double x);
long double logbl(long double x);
float logbf(float x);
_Float16 logbf16(_Float16 x);
```

### pow

说明：pow 函数返回 x 的 y 次幂，即 x^y。

errno：EDOM，当 x = 0 且 y < 0 时

errno：EDOM，当 x < 0 且 y 不是整数时

errno：ERANGE，发生溢出和下溢情况时

调用接口：

```c
double pow(double x, double y);
long double powl(double x, double y);
float powf(float x, float y);
_Float16 powf16(_Float16 x, _Float16 y);
```

### pow2o3

说明：pow2o3 函数返回 x 的平方的立方根，即 cbrt(x^2)。

调用接口：

```c
double pow2o3(double x);
float pow2o3f(float x);
_Float16 pow2o3f16(_Float16 x);
```

### pow3o2

说明：pow3o2 函数返回 x 的立方的平方根，即 sqrt(x^3)。

errno：EDOM，当 x < 0 时

errno：ERANGE，发生溢出和下溢情况时

调用接口：

```c
double pow3o2(double x);
float pow3o2f(float x);
_Float16 pow3o2f16(_Float16 x);
```

### powr

说明：powr 函数返回 x 的 y 次幂，即 x^y，其中 x ≥ 0。

errno：EDOM，当 x < 0 时

errno：ERANGE，发生溢出和下溢情况时

调用接口：

```c
double powr(double x, double y);
float powrf(float x, float y);
_Float16 powrf16(_Float16 x, _Float16 y);
```

### scalb

说明：scalb 函数返回 x*2^y，其中 y 是一个浮点值。

errno：ERANGE，发生下溢和溢出情况时

<!-- ==== PAGE 837 ==== -->

调用接口：

```c
double scalb(double x, double y);
long double scalbl(long double x, long double y);
float scalbf(float x, float y);
_Float16 scalbf16(_Float16 x, _Float16 y);
```

### scalbn

说明：scalbn 函数返回 x*2^n，其中 n 是一个整数值。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double scalbn(double x, int n);
long double scalbnl (long double x, int n);
float scalbnf(float x, int n);
_Float16 scalbnf16(_Float16 x, int n);
```

### scalbln

说明：scalbln 函数返回 x*2^n，其中 n 是一个长整数值。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double scalbln(double x, long int n);
long double scalblnl (long double x, long int n);
float scalblnf(float x, long int n);
_Float16 scalblnf16(_Float16 x, long int n);
```

### sqrt

说明：sqrt 函数返回正确舍入的平方根。

errno：EDOM，当 x < 0 时

调用接口：

```c
double sqrt(double x);
long double sqrtl(long double x);
float sqrtf(float x);
_Float16 sqrtf16(_Float16 x);
```

## Special Functions（特殊函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下特殊函数：

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

<!-- ==== PAGE 838 ==== -->

### annuity

说明：annuity 函数计算年金的现值因子，(1 - (1+x)^(-y)) / x，其中 x 是利率，y 是周期数。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double annuity(double x, double y);
long double annuityl(long double x, long double y);
float annuityf(float x, float y);
_Float16 annuityf16(_Float16 x, _Float16 y);
```

### cdfnorm

说明：cdfnorm 函数返回累积正态分布函数值。

调用接口：

```c
double cdfnorm(double x);
float cdfnormf(float x);
_Float16 cdfnormf16 (_Float16 x);
```

### cdfnorminv

说明：cdfnorminv 函数返回逆累积正态分布函数值。

errno：

- EDOM，当 x 为有限或无限且 (x > 1) || (x < 0) 时
- ERANGE，当 x = 0 或 x = 1 时

调用接口：

```c
double cdfnorminv(double x);
float cdfnorminvf (float x);
_Float16 cdfnorminvf16 (_Float16 x);
```

### compound

说明：compound 函数计算复利因子，(1+x)^y，其中 x 是利率，y 是周期数。

errno：ERANGE，发生下溢和溢出情况时

调用接口：

```c
double compound(double x, double y);
long double compoundl(long double x, long double y);
float compoundf(float x, float y);
_Float16 compoundf16(_Float16 x, _Float16 y);
```

### erf

说明：erf 函数返回误差函数值。

调用接口：

```c
double erf(double x);
long double erfl(long double x);
float erff(float x);
_Float16 erff16(_Float16 x);
```

<!-- ==== PAGE 839 ==== -->

### erfc

说明：erfc 函数返回互补误差函数值。

errno：ERANGE，发生下溢情况时

调用接口：

```c
double erfc(double x);
long double erfcl(long double x);
float erfcf(float x);
_Float16 erfcf16(_Float16 x);
```

### erfcx

说明：erfcx 函数返回缩放互补误差函数值。

errno：ERANGE，发生溢出情况时

调用接口：

```c
double erfcx(double x);
float erfcxf(float x);
```

### erfcinv

说明：erfcinv 函数返回 x 的逆互补误差函数值。

errno：EDOM，当 x 为有限或无限且 (x > 2) || (x < 0) 时

调用接口：

```c
double erfcinv(double x);
float erfcinvf(float x);
_Float16 erfcinvf16(_Float16 x);
```

### erfinv

说明：erfinv 函数返回 x 的逆误差函数值。

errno：EDOM，当 x 为有限或无限且 |x| > 1 时

调用接口：

```c
double erfinv(double x);
long double erfinvl(long double x);
float erfinvf(float x);
_Float16 erfinvf16(_Float16 x);
```

### gamma

说明：gamma 函数返回 gamma 绝对值的对数值。

errno：ERANGE，当 x 为负整数时发生溢出情况。

调用接口：

```c
double gamma(double x);
long double gammal(long double x);
float gammaf(float x);
_Float16 gammaf16(_Float16 x);
```

### gamma_r

说明：gamma_r 函数返回 gamma 绝对值的对数值。gamma 函数的符号在整数 signgam 中返回。

<!-- ==== PAGE 840 ==== -->

调用接口：

```c
double gamma_r(double x, int *signgam);
long double gammal_r(long double x, int *signgam);
float gammaf_r(float x, int *signgam);
_Float16 gammaf16_r(_Float16 x, int *signgam);
```

### j0

说明：计算 x 的 0 阶贝塞尔函数（第一类）。

调用接口：

```c
double j0(double x);
long double j0l(long double x);
float j0f(float x);
_Float16 j0f16(_Float16 x);
```

### j1

说明：计算 x 的 1 阶贝塞尔函数（第一类）。

调用接口：

```c
double j1(double x);
long double j1l(long double x);
float j1f(float x);
_Float16 j1f16(_Float16 x);
```

### jn

说明：计算 x 的 n 阶贝塞尔函数（第一类）。

调用接口：

```c
double jn(int n, double x);
long double jnl(int n, long double x);
float jnf(int n, float x);
_Float16 jnf16(int n, _Float16 x);
```

### lgamma

说明：lgamma 函数返回 gamma 绝对值的对数值。

errno：ERANGE，当发生溢出情况、x=0 或 x 为负整数时。

调用接口：

```c
double lgamma(double x);
long double lgammal(long double x);
float lgammaf(float x);
_Float16 lgammaf16(_Float16 x);
```

### lgamma_r

说明：lgamma_r 函数返回 gamma 绝对值的对数值。gamma 函数的符号在整数 signgam 中返回。

errno：ERANGE，当发生溢出情况、x=0 或 x 为负整数时。

调用接口：

```c
double lgamma_r(double x, int *signgam);
long double lgammal_r(long double x, int *signgam);
```

<!-- ==== PAGE 841 ==== -->

```c
float lgammaf_r(float x, int *signgam);
_Float16 lgammaf16_r(_Float16 x, int *signgam);
```

### tgamma

说明：tgamma 函数计算 x 的伽马函数值。

errno：

- EDOM，当 x=0 或 x 为负整数时。
- ERANGE，发生溢出情况时。

调用接口：

```c
double tgamma(double x);
long double tgammal(long double x);
float tgammaf(float x);
_Float16 tgammaf16(_Float16 x);
```

### y0

说明：计算 x 的 0 阶贝塞尔函数（第二类）。

errno：EDOM，当 x <= 0 时

调用接口：

```c
double y0(double x);
long double y0l(long double x);
float y0f(float x);
_Float16 y0f16(_Float16 x);
```

### y1

说明：计算 x 的 1 阶贝塞尔函数（第二类）。

errno：EDOM，当 x <= 0 时

调用接口：

```c
double y1(double x);
long double y1l(long double x);
float y1f(float x);
_Float16 y1f16(_Float16 x);
```

### yn

说明：计算 x 的 n 阶贝塞尔函数（第二类）。

errno：EDOM，当 x <= 0 时

调用接口：

```c
double yn(int n, double x);
long double ynl(int n, long double x);
float ynf(int n, float x);
_Float16 ynf16(int n, _Float16 x);
```

## Nearest Integer Functions（最近整数函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

<!-- ==== PAGE 842 ==== -->

数学库支持以下最近整数函数：

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

### ceil

说明：ceil 函数返回不小于 x 的最小整数值，以浮点数形式表示。

调用接口：

```c
double ceil(double x);
long double ceill(long double x);
float ceilf(float x);
_Float16 ceilf16(_Float16 x);
```

### floor

说明：floor 函数返回不大于 x 的最大整数值，以浮点数形式表示。

调用接口：

```c
double floor(double x);
long double floorl(long double x);
float floorf(float x);
_Float16 floorf16(_Float16 x);
```

### llrint

说明：llrint 函数返回舍入后的整数值（根据当前舍入方向），以 long long int 形式表示。

errno：ERANGE，当值过大时

调用接口：

```c
long long int llrint(double x);
long long int llrintl(long double x);
long long int llrintf(float x);
long long int llrintf16(_Float16 x);
```

### llround

说明：llround 函数返回舍入后的整数值，以 long long int 形式表示。

errno：ERANGE，当值过大时

调用接口：

```c
long long int llround(double x);
long long int llroundl(long double x);
long long int llroundf(float x);
long long int llroundf16(_Float16 x);
```

<!-- ==== PAGE 843 ==== -->

### lrint

说明：lrint 函数返回舍入后的整数值（根据当前舍入方向），以 long int 形式表示。

errno：ERANGE，当值过大时

调用接口：

```c
long int lrint(double x);
long int lrintl(long double x);
long int lrintf(float x);
long int lrintf16(_Float16 x);
```

### lround

说明：lround 函数返回舍入后的整数值，以 long int 形式表示。中间值（halfway cases）远离零舍入。

errno：ERANGE，当值过大时

调用接口：

```c
long int lround(double x);
long int lroundl(long double x);
long int lroundf(float x);
long int lroundf16(_Float16 x);
```

### modf

说明：modf 函数返回 x 的有符号小数部分的值，并将整数部分作为浮点数存储在 *iptr 中。

调用接口：

```c
double modf(double x, double *iptr);
long double modfl(long double x, long double *iptr);
float modff(float x, float *iptr);
_Float16 modff16(_Float16 x, _Float16 *iptr);
```

### nearbyint

说明：nearbyint 函数返回舍入后的整数值，以浮点数形式表示，使用当前舍入方向。

调用接口：

```c
double nearbyint(double x);
long double nearbyintl(long double x);
float nearbyintf(float x);
_Float16 nearbyintf16(_Float16 x);
```

### rint

说明：rint 函数返回舍入后的整数值，以浮点数形式表示，使用当前舍入方向。

调用接口：

```c
double rint(double x);
long double rintl(long double x);
float rintf(float x);
_Float16 rintf16(_Float16 x);
```

<!-- ==== PAGE 844 ==== -->

### round

说明：round 函数返回最近的整数值，以浮点数形式表示。中间值远离零舍入。

调用接口：

```c
double round(double x);
long double roundl(long double x);
float roundf(float x);
_Float16 roundf16(_Float16 x);
```

### trunc

说明：trunc 函数返回截断后的整数值，以浮点数形式表示。

调用接口：

```c
double trunc(double x);
long double truncl(long double x);
float truncf(float x);
_Float16 truncf16(_Float16 x);
```

## Remainder Functions（余数函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下余数函数：

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

### fmod

说明：fmod 函数返回 x - n*y 的值，其中 n 为整数，使得当 y 非零时，结果与 x 同号且幅值小于 y 的幅值。

errno：EDOM，当 y = 0 时

调用接口：

```c
double fmod(double x, double y);
long double fmodl(long double x, long double y);
float fmodf(float x, float y);
_Float16 fmodf16(_Float16 x, _Float16 y);
```

### remainder

说明：remainder 函数按照 IEEE 标准的要求返回 x REM y 的值。

errno：EDOM，当 y = 0 时

调用接口：

```c
double remainder(double x, double y);
long double remainderl(long double x, long double y);
float remainderf(float x, float y);
```

<!-- ==== PAGE 845 ==== -->

```c
_Float16 remainderf16(_Float16 x, _Float16 y);
```

### remquo

说明：remquo 函数返回 x REM y 的值。在 quo 指向的对象中，该函数存储一个值，其符号与 x/y 的符号相同，其幅值与 x/y 的整数商模 2^n 同余。N 是一个由实现定义的整数。对于所有系统，N 都等于 31。

errno：EDOM，当 y = 0 时

调用接口：

```c
double remquo(double x, double y, int *quo);
long double remquol(long double x, long double y, int *quo);
float remquof(float x, float y, int *quo);
_Float16 remquof16(_Float16 x, _Float16 y, int *quo);
```

## Miscellaneous Functions（杂项函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下杂项函数：

注意：FP16 数学函数有以下要求：

- Intel® oneAPI DPC++/C++ 编译器版本 2021.4 或更高。
- 下一代 Intel® Xeon® 可扩展处理器，代号 Sapphire Rapids。

### copysign

说明：copysign 函数返回幅值为 x、符号为 y 的值。

调用接口：

```c
double copysign(double x, double y);
long double copysignl(long double x, long double y);
float copysignf(float x, float y);
_Float16 copysignf16(_Float16 x, _Float16 y);
```

### fabs

说明：fabs 函数返回 x 的绝对值。

调用接口：

```c
double fabs(double x);
long double fabsl(long double x);
float fabsf(float x);
_Float16 fabsf16(_Float16 x);
```

### fdim

说明：fdim 函数返回正差值，x-y（当 x > y 时）或 +0（当 x <= y 时）。

errno：ERANGE，发生溢出情况时

<!-- ==== PAGE 846 ==== -->

调用接口：

```c
double fdim(double x, double y);
long double fdiml(long double x, long double y);
float fdimf(float x, float y);
_Float16 fdimf16(_Float16 x, _Float16 y);
```

### finite

说明：如果 x 不是 NaN 或正负无穷大，finite 函数返回 1。否则返回 0。

调用接口：

```c
int finite(double x);
int finitel(long double x);
int finitef(float x);
int finitef16(_Float16 x);
```

### fma

说明：fma 函数返回 (x*y)+z。

调用接口：

```c
double fma(double x, double y, double z);
long double fmal(long double x, long double y, long double z);
float fmaf(float x, float y, float z);
_Float16 fmaf16(_Float16 x, _Float16 y, _Float16 z);
```

### fmax

说明：fmax 函数返回其参数中的最大数值。

调用接口：

```c
double fmax(double x, double y);
long double fmaxl(long double x, long double y);
float fmaxf(float x, float y);
_Float16 fmaxf16(_Float16 x, _Float16 y);
```

### fmin

说明：fmin 函数返回其参数中的最小数值。

调用接口：

```c
double fmin(double x, double y);
long double fminl(long double x, long double y);
float fminf(float x, float y);
_Float16 fminf16(_Float16 x, _Float16 y);
```

### fpclassify

说明：fpclassify 函数返回与其参数值相对应的数字分类宏的值。可能的值有：

- 0（NaN）
- 1（无穷大）
- 2（零）
- 3（次正规数，Subnormal）
- 4（有限数）

调用接口：

<!-- ==== PAGE 847 ==== -->

```c
int fpclassify(double x);
int fpclassifyl(long double x);
int fpclassifyf(float x);
int fpclassifyf16(_Float16 x);
```

### isfinite

说明：如果 x 不是 NaN 或正负无穷大，isfinite 函数返回 1。否则返回 0。

调用接口：

```c
int isfinite(double x);
int isfinitel(long double x);
int isfinitef(float x);
int isfinitef16(_Float16 x);
```

### isgreater

说明：如果 x 大于 y，isgreater 函数返回 1。此函数不会引发无效浮点异常（invalid floating-point exception）。

调用接口：

```c
int isgreater(double x, double y);
int isgreaterl(long double x, long double y);
int isgreaterf(float x, float y);
int isgreaterf16(_Float16 x, _Float16 y);
```

### isgreaterequal

说明：如果 x 大于或等于 y，isgreaterequal 函数返回 1。此函数不会引发无效浮点异常。

调用接口：

```c
int isgreaterequal(double x, double y);
int isgreaterequall(long double x, long double y);
int isgreaterequalf(float x, float y);
int isgreaterequalf16(_Float16 x, _Float16 y);
```

### isinf

说明：当且仅当其参数为无穷大值时，isinf 函数返回非零值。

调用接口：

```c
int isinf(double x);
int isinfl(long double x);
int isinff(float x);
int isinff16(_Float16 x);
```

### isless

说明：如果 x 小于 y，isless 函数返回 1。此函数不会引发无效浮点异常。

调用接口：

```c
int isless(double x, double y);
int islessl(long double x, long double y);
int islessf(float x, float y);
int islessf16(_Float16 x, _Float16 y);
```

<!-- ==== PAGE 848 ==== -->

### islessequal

说明：如果 x 小于或等于 y，islessequal 函数返回 1。此函数不会引发无效浮点异常。

调用接口：

```c
int islessequal(double x, double y);
int islessequall(long double x, long double y);
int islessequalf(float x, float y);
int islessequalf16(_Float16 x, _Float16 y);
```

### islessgreater

说明：如果 x 小于或大于 y，islessgreater 函数返回 1。此函数不会引发无效浮点异常。

调用接口：

```c
int islessgreater(double x, double y);
int islessgreaterl(long double x, long double y);
int islessgreaterf(float x, float y);
int islessgreaterf16(_Float16 x, _Float16 y);
```

### isnan

说明：当且仅当 x 具有 NaN 值时，isnan 函数返回非零值。

调用接口：

```c
int isnan(double x);
int isnanl(long double x);
int isnanf(float x);
int isnanf16(_Float16 x);
```

### isnormal

说明：当且仅当 x 是正规数（normal）时，isnormal 函数返回非零值。

调用接口：

```c
int isnormal(double x);
int isnormall(long double x);
int isnormalf(float x);
int isnormalf16(_Float16 x);
```

### isunordered

说明：如果 x 或 y 是 NaN，isunordered 函数返回 1。此函数不会引发无效浮点异常。

调用接口：

```c
int isunordered(double x, double y);
int isunorderedl(long double x, long double y);
int isunorderedf(float x, float y);
int isunorderedf16(_Float16 x, _Float16 y);
```

### maxmag

说明：maxmag 函数返回其两个参数 x 和 y 中幅值较大的值。如果 |x| > |y|，则返回 x；如果 |y| > |x|，则返回 y；否则其行为类似于 fmax(x,y)。

调用接口：

<!-- ==== PAGE 849 ==== -->

```c
double maxmag(double x, double y);
float maxmagf(float x, float y);
_Float16 maxmagf16(_Float16 x, _Float16 y);
```

### minmag

说明：minmag 函数返回其两个参数 x 和 y 中幅值较小的值。如果 |x| < |y|，则返回 x；如果 |y| < |x|，则返回 y；否则其行为类似于 fmin(x,y)。

调用接口：

```c
double minmag(double x, double y);
float minmagf(float x, float y);
_Float16 maxmagf16(_Float16 x, _Float16 y);
```

### nan

说明：nan 函数返回一个安静 NaN（quiet NaN），其内容通过 tagp 指示。

调用接口：

```c
double nan(const char *tagp);
long double nanl(const char *tagp);
float nanf(const char *tagp);
_Float16 nanf16(const char *tagp);
```

### nextafter

说明：nextafter 函数返回指定格式中 x 之后沿 y 方向的下一可表示值。

errno：ERANGE，发生溢出和下溢情况时

调用接口：

```c
double nextafter(double x, double y);
long double nextafterl(long double x, long double y);
float nextafterf(float x, float y);
_Float16 nextafterf16(_Float16 x, _Float16 y);
```

### nexttoward

说明：nexttoward 函数返回指定格式中 x 之后沿 y 方向的下一可表示值。如果 x 等于 y，则该函数返回转换为函数类型的 y。在 Windows 操作系统上，请使用 Qlong-double 选项以获得准确结果。

errno：ERANGE，发生溢出和下溢情况时

调用接口：

```c
double nexttoward(double x, long double y);
long double nexttowardl(long double x, long double y);
float nexttowardf(float x, long double y);
_Float16 nexttowardf16(_Float16 x, long double y);
```

### signbit

说明：当且仅当 x 的符号为负时，signbit 函数返回非零值。

调用接口：

```c
int signbit(double x);
int signbitl(long double x);
```

<!-- ==== PAGE 850 ==== -->

```c
int signbitf(float x);
```

### significand

说明：significand 函数返回 x 的有效数字（significand），取值范围为 [1,2)。当 x 等于零、NaN 或正负无穷大时，返回原始的 x。

调用接口：

```c
double significand(double x);
long double significandl(long double x);
float significandf(float x);
_Float16 significandf16(_Float16 x);
```

## Complex Functions（复数函数）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库支持以下复数函数：

### cabs

说明：cabs 函数返回 z 的复数绝对值（模）。

调用接口：

```c
double cabs(double _Complex z);
long double cabsl(long double _Complex z);
float cabsf(float _Complex z);
```

### cacos

说明：cacos 函数返回 z 的复数反余弦值。

调用接口：

```c
double _Complex cacos(double _Complex z);
long double _Complex cacosl(long double _Complex z);
float _Complex cacosf(float _Complex z);
```

### cacosh

说明：cacosh 函数返回 z 的复数反双曲余弦值。

调用接口：

```c
double _Complex cacosh(double _Complex z);
long double _Complex cacoshl(long double _Complex z);
float _Complex cacoshf(float _Complex z);
```

### carg

说明：carg 函数返回辐角值，取值范围为 [-pi, +pi]。

调用接口：

```c
double carg(double _Complex z);
long double cargl(long double _Complex z);
float cargf(float _Complex z);
```

<!-- ==== PAGE 851 ==== -->

### casin

说明：casin 函数返回 z 的复数反正弦值。

调用接口：

```c
double _Complex casin(double _Complex z);
long double _Complex casinl(long double _Complex z);
float _Complex casinf(float _Complex z);
```

### casinh

说明：casinh 函数返回 z 的复数反双曲正弦值。

调用接口：

```c
double _Complex casinh(double _Complex z);
long double _Complex casinhl(long double _Complex z);
float _Complex casinhf(float _Complex z);
```

### catan

说明：catan 函数返回 z 的复数反正切值。

调用接口：

```c
double _Complex catan(double _Complex z);
long double _Complex catanl(long double _Complex z);
float _Complex catanf(float _Complex z);
```

### catanh

说明：catanh 函数返回 z 的复数反双曲正切值。

调用接口：

```c
double _Complex catanh(double _Complex z);
long double _Complex catanhl(long double _Complex z);
float _Complex catanhf(float _Complex z);
```

### ccos

说明：ccos 函数返回 z 的复数余弦值。

调用接口：

```c
double _Complex ccos(double _Complex z);
long double _Complex ccosl(long double _Complex z);
float _Complex ccosf(float _Complex z);
```

### ccosh

说明：ccosh 函数返回 z 的复数双曲余弦值。

调用接口：

```c
double _Complex ccosh(double _Complex z);
long double _Complex ccoshl(long double _Complex z);
float _Complex ccoshf(float _Complex z);
```

### cexp

说明：cexp 函数返回 e^z（e 的 z 次幂）。

调用接口：

```c
double _Complex cexp(double _Complex z);
```

<!-- ==== PAGE 852 ==== -->

```c
long double _Complex cexpl(long double _Complex z);
float _Complex cexpf(float _Complex z);
```

### cexp2

说明：cexp 函数返回 2^z（2 的 z 次幂）。

调用接口：

```c
double _Complex cexp2(double _Complex z);
long double _Complex cexp2l(long double _Complex z);
float _Complex cexp2f(float _Complex z);
```

### cexp10

说明：cexp10 函数返回 10^z（10 的 z 次幂）。

调用接口：

```c
double _Complex cexp10(double _Complex z);
long double _Complex cexp10l(long double _Complex z);
float _Complex cexp10f(float _Complex z);
```

### cimag

说明：cimag 函数返回 z 的虚部值。

调用接口：

```c
double cimag(double _Complex z);
long double cimagl(long double _Complex z);
float cimagf(float _Complex z);
```

### cis

说明：cis 函数返回以弧度度量的 z 的余弦和正弦（以复数形式表示）。

调用接口：

```c
double _Complex cis(double x);
long double _Complex cisl(long double z);
float _Complex cisf(float z);
```

### cisd

说明：cisd 函数返回以角度度量的 z 的余弦和正弦（以复数形式表示）。

调用接口：

```c
double _Complex cisd(double x);
long double _Complex cisdl(long double z);
float _Complex cisdf(float z);
```

### clog

说明：clog 函数返回 z 的复数自然对数。

调用接口：

```c
double _Complex clog(double _Complex z);
long double _Complex clogl(long double _Complex z);
float _Complex clogf(float _Complex z);
```

<!-- ==== PAGE 853 ==== -->

### clog2

说明：clog2 函数返回 z 的以 2 为底的复数对数。

调用接口：

```c
double _Complex clog2(double _Complex z);
long double _Complex clog2l(long double _Complex z);
float _Complex clog2f(float _Complex z);
```

### clog10

说明：clog10 函数返回 z 的以 10 为底的复数对数。

调用接口：

```c
double _Complex clog10(double _Complex z);
long double _Complex clog10l(long double _Complex z);
float _Complex clog10f(float _Complex z);
```

### conj

说明：conj 函数通过反转 z 的虚部的符号返回 z 的复共轭。

调用接口：

```c
double _Complex conj(double _Complex z);
long double _Complex conjl(long double _Complex z);
float _Complex conjf(float _Complex z);
```

### cpow

说明：cpow 函数返回复数幂函数 x^y。

调用接口：

```c
double _Complex cpow(double _Complex x, double _Complex y);
long double _Complex cpowl(long double _Complex x, long double _Complex y);
float _Complex cpowf(float _Complex x, float _Complex y);
```

### cproj

说明：cproj 函数返回 z 在黎曼球面（Riemann sphere）上的投影。

调用接口：

```c
double _Complex cproj(double _Complex z);
long double _Complex cprojl(long double _Complex z);
float _Complex cprojf(float _Complex z);
```

### creal

说明：creal 函数返回 z 的实部。

调用接口：

```c
double creal(double _Complex z);
long double creall(long double _Complex z);
float crealf(float _Complex z);
```

### csin

说明：csin 函数返回 z 的复数正弦值。

调用接口：

<!-- ==== PAGE 854 ==== -->

```c
double _Complex csin(double _Complex z);
long double _Complex csinl(long double _Complex z);
float _Complex csinf(float _Complex z);
```

### csinh

说明：csinh 函数返回 z 的复数双曲正弦值。

调用接口：

```c
double _Complex csinh(double _Complex z);
long double _Complex csinhl(long double _Complex z);
float _Complex csinhf(float _Complex z);
```

### csqrt

说明：csqrt 函数返回 z 的复数平方根。

调用接口：

```c
double _Complex csqrt(double _Complex z);
long double _Complex csqrtl(long double _Complex z);
float _Complex csqrtf(float _Complex z);
```

### ctan

说明：ctan 函数返回 z 的复数正切值。

调用接口：

```c
double _Complex ctan(double _Complex z);
long double _Complex ctanl(long double _Complex z);
float _Complex ctanf(float _Complex z);
```

### ctanh

说明：ctanh 函数返回 z 的复数双曲正切值。

调用接口：

```c
double _Complex ctanh(double _Complex z);
long double _Complex ctanhl(long double _Complex z);
float _Complex ctanhf(float _Complex z);
```

## C99 Macros（C99 宏）

Intel® oneAPI DPC++/C++ 编译器数学库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

mathimf.h 头文件包含 Intel® oneAPI DPC++/C++ 编译器数学库函数的原型。

数学库和 mathimf.h 头文件支持以下 C99 宏：

- `int fpclassify(x)`
- `int isfinite(x)`
- `int isgreater(x, y)`
- `int isgreaterequal(x, y)`
- `int isinf(x)`
- `int isless(x, y)`
- `int islessequal(x, y)`
- `int islessgreater(x, y)`
- `int isnan(x)`
