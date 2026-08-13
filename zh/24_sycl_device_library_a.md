# SYCL* 设备库

<!-- ==== PAGE 855 ==== -->

- `int isnormal(x)`
- `int isunordered(x, y)`
- `int signbit(x)`

另请参阅

- Miscellaneous Functions（杂项函数）
- SYCL* Device Library（SYCL* 设备库）

编译器在基本算术运算和简单数学函数之外，还提供了一个包含 Intel Math Functions (IMF) 的 SYCL* 设备库。

## 基本算术运算与简单数学函数

编译器支持以下基本算术运算和简单数学函数：

**abs**

说明：对于 int 类型，计算整数 x 的绝对值。在普通的 CPU 编程中，C 标准库提供了返回整数值绝对值的函数，这些函数声明在 `<stdlib.h>` 中。编译器在 SYCL 设备代码中支持这些函数。

调用接口：

```c
int abs(int x)
```

**labs**

说明：对于 long 类型，计算整数 x 的绝对值。在普通的 CPU 编程中，C 标准库提供了返回整数值绝对值的函数，这些函数声明在 `<stdlib.h>` 中。编译器在 SYCL 设备代码中支持这些函数。

调用接口：

```c
long labs(long x)
```

**llabs**

说明：对于 long long 类型，计算整数 x 的绝对值。在普通的 CPU 编程中，C 标准库提供了返回整数值绝对值的函数，这些函数声明在 `<stdlib.h>` 中。编译器在 SYCL 设备代码中支持这些函数。

调用接口：

```c
long long llabs(long long x)
```

**cpolar**

说明：返回一个大小为 rho、相位角为 theta 的 double 复数。在标准的 CPU 编程中，C99 标准库提供了一组支持复数运算的函数。您可以包含 `<complex.h>` 来使用它们。这些复数数学函数在 SYCL 设备代码中提供。

调用接口：

```c
double __complex__ __devicelib_cpolar(double rho, double theta)
```

**cpolarf**

说明：返回一个大小为 rho、相位角为 theta 的 float 复数。

<!-- ==== PAGE 856 ==== -->

调用接口：

```c
float __complex__ cpolarf(float rho, float theta)
```

**div**

说明：计算 int 类型分子 x 除以 int 类型分母 y 的商和余数。返回类型定义如下：

```c
struct div_t { int quot; int rem; };
```

调用接口：

```c
div_t div(int x, int y)
```

**ldiv**

说明：计算 long 类型分子 x 除以 long 类型分母 y 的商和余数。返回类型定义如下：

```c
struct ldiv_t { long quot; long rem; };
```

调用接口：

```c
ldiv_t ldiv(long x, long y)
```

**lldiv**

说明：计算 long long 类型分子 x 除以 long long 类型分母 y 的商和余数。返回类型定义如下：

```c
struct lldiv_t { long long quot; long long rem; };
```

调用接口：

```c
lldiv_t lldiv(long long x, long long y)
```

**__divdc3**

说明：返回 (a + ib) / (c + id) 的 double 复数商。在编译期间，编译器可能会在您的代码中插入对这两个函数的引用，链接器随后解析未定义的引用。

调用接口：

```c
double __complex__ __divdc3(double __a, double __b, double __c, double __d)
```

**__divsc3**

说明：返回 (a + ib) / (c + id) 的 float 复数商。在编译期间，编译器可能会在您的代码中插入对这两个函数的引用，链接器随后解析未定义的引用。

调用接口：

```c
float __complex__ __divsc3(float __a, float __b, float __c, float __d)
```

**__muldc3**

说明：返回 (a + ib) * (c + id) 的 double 复数乘积。

<!-- ==== PAGE 857 ==== -->

调用接口：

```c
double __complex__ __muldc3(double __a, double __b, double __c, double __d)
```

**__mulsc3**

说明：返回 (a + ib) * (c + id) 的 float 复数乘积。

调用接口：

```c
float __complex__ __mulsc3(float __a, float __b, float __c, float __d)
```

## 简单整数数学函数

**max**

说明：返回两个 int 参数中的最大值。

调用接口：

```c
int max(int x, int y)
```

**llmax**

说明：返回两个 long long 参数中的最大值。

调用接口：

```c
long long llmax(long long x, long long y)
```

**umax**

说明：返回两个 unsigned int 参数中的最大值。

调用接口：

```c
unsigned umax(unsigned x, unsigned y)
```

**ullmax**

说明：返回两个 unsigned long long 参数中的最大值。

调用接口：

```c
unsigned long long ullmax(unsigned long long x, unsigned long long y)
```

**min**

说明：返回两个 int 参数中的最小值。

调用接口：

```c
int min(int x, int x)
```

**llmin**

说明：返回两个 long long 参数中的最小值。

调用接口：

```c
long long llmin(long long x, long long y)
```

**umin**

说明：返回两个 unsigned int 参数中的最小值。

调用接口：

```c
unsigned umin(unsigned x, unsigned y)
```

<!-- ==== PAGE 858 ==== -->

**ullmin**

说明：返回两个 unsigned long long 参数中的最小值。

调用接口：

```c
unsigned long long ullmin(unsigned long long x, unsigned long long y)
```

## 基本整数算术运算

**brev**

说明：反转 32 位 unsigned int 值的位顺序。

调用接口：

```c
unsigned brev(unsigned x)
```

**brevll**

说明：反转 64 位 unsigned long long 值的位顺序。

调用接口：

```c
unsigned long long brevll(unsigned long long x)
```

**byte_perm**

说明：根据一个选择器值，从 2 个输入参数中选取字节，返回 32 位 unsigned int。过程如下：

```c
uint64_t y_x = ((uint64_t)y << 32) | x;
s0 = z & 0x7;
s1 = (z >> 4) & 0x7;
s2 = (z >> 8) & 0x7;
s3 = (z >> 12) & 0x7;
```

返回值 res 是一个 unsigned int。其位表示如下：

```c
res[bit_7...bit_0] = y_x[s0];
res[bit_15...bit_8] = y_x[s1];
res[bit_23...bit_16] = y_x[s2];
res[bit_31...bit_24] = y_x[s3];
```

调用接口：

```c
unsigned int byte_perm(unsigned int x, unsigned int y, unsigned int z)
```

**clz**

说明：返回 32 位整数中高位连续零位的个数。

调用接口：

```c
int clz(int x)
```

**clzll**

说明：返回 64 位整数中高位连续零位的个数。

<!-- ==== PAGE 859 ==== -->

调用接口：

```c
int clzll(long long x)
```

**ffs**

说明：返回 32 位整数中最低位置 1 的位的位置。

调用接口：

```c
int ffs(int x)
```

**ffsll**

说明：查找 64 位整数中最低位置 1 的位的位置。

调用接口：

```c
int ffsll(long long x)
```

**hadd**

说明：对于有符号整数，返回 (x + y) >> 1，避免中间和的溢出。

调用接口：

```c
int hadd(int x, int y)
```

**rhadd**

说明：对于有符号整数，返回 (x + y + 1) >> 1，避免中间和的溢出。

调用接口：

```c
int rhadd(int x, int y)
```

**uhadd**

说明：对于无符号整数，返回 (x + y) >> 1，避免中间和的溢出。

调用接口：

```c
unsigned int uhadd(unsigned int x, unsigned int y)
```

**urhadd**

说明：对于无符号整数，返回 (x + y + 1) >> 1，避免中间和的溢出。

调用接口：

```c
unsigned int urhadd(unsigned int x, unsigned int y)
```

**mul24**

说明：将两个 24 位整数值 x 和 y 相乘。x 和 y 是 32 位有符号整数，但只有低 24 位用于执行乘法，高 8 位被忽略。

调用接口：

```c
int mul24(int x, int y)
```

**umul24**

说明：将两个 24 位整数值 x 和 y 相乘。x 和 y 是 32 位无符号整数，但只有低 24 位用于执行乘法，高 8 位被忽略。

<!-- ==== PAGE 860 ==== -->

调用接口：

```c
unsigned int umul24(unsigned int x, unsigned int y)
```

**mul64hi**

说明：将两个 64 位有符号整数相乘得到 128 位乘积 x * y，返回该 128 位乘积的最高有效 64 位。

调用接口：

```c
long long mul64hi(long long x, long long y)
```

**umul64hi**

说明：将两个 64 位无符号整数相乘得到 128 位乘积 x * y，返回该 128 位乘积的最高有效 64 位。

调用接口：

```c
unsigned long long umul64hi(unsigned long long x, unsigned long long)
```

**mulhi**

说明：将两个 32 位有符号整数相乘得到 64 位乘积 x * y，返回该 128 位乘积的最高有效 32 位。

调用接口：

```c
int mulhi(int x, int y)
```

**umulhi**

说明：将两个 32 位无符号整数相乘得到 64 位乘积 x * y，返回该 128 位乘积的最高有效 32 位。

调用接口：

```c
unsigned int umulhi(unsigned int x, unsigned int y)
```

**popc**

说明：返回 32 位整数中置为 1 的位数。

调用接口：

```c
int popc(unsigned int x)
```

**popcll**

说明：返回 64 位整数中置为 1 的位数。

调用接口：

```c
int popcll(unsigned long long x)
```

**sad**

说明：返回 |x - y| + z。

调用接口：

```c
unsigned int sad(int x, int y, unsigned int z)
```

**usad**

说明：返回 |x - y| + z。

<!-- ==== PAGE 861 ==== -->

调用接口：

```c
unsigned int usad(unsigned int x, unsigned int y, unsigned int z)
```

## 带舍入模式的简单算术运算

**fAdds_rd**

说明：使用向下舍入（round-down）模式将两个单精度浮点值相加。

调用接口：

```c
float fAdds_rd(float x, float y)
```

**fAdds_rn**

说明：使用舍入到最接近偶数（round-to-nearest-even）模式将两个单精度浮点值相加。

调用接口：

```c
float fAdds_rn(float x, float y)
```

**fAdds_ru**

说明：使用向上舍入（round-up）模式将两个单精度浮点值相加。

调用接口：

```c
float fAdds_ru(float x, float y)
```

**fAdds_rz**

说明：使用向零舍入（round-towards-zero）模式将两个单精度浮点值相加。

调用接口：

```c
float fAdds_rz(float x, float y)
```

**fsub_rd**

说明：使用向下舍入模式将两个单精度浮点值相减。

调用接口：

```c
float fsub_rd(float x, float y)
```

**fsub_rn**

说明：使用舍入到最接近偶数模式将两个单精度浮点值相减。

调用接口：

```c
float fsub_rn(float x, float y)
```

**fsub_ru**

说明：使用向上舍入模式将两个单精度浮点值相减。

调用接口：

```c
float fsub_ru(float x, float y)
```

**fsub_rz**

说明：使用向零舍入模式将两个单精度浮点值相减。

<!-- ==== PAGE 862 ==== -->

调用接口：

```c
float fsub_rz(float x, float y)
```

**fdiv_rd**

说明：使用向下舍入模式将两个单精度浮点值相除。

调用接口：

```c
float fdiv_rd(float x, float y)
```

**fdiv_rn**

说明：使用舍入到最接近偶数模式将两个单精度浮点值相除。

调用接口：

```c
float fdiv_rn(float x, float y)
```

**fdiv_ru**

说明：使用向上舍入模式将两个单精度浮点值相除。

调用接口：

```c
float fdiv_ru(float x, float y)
```

**fdiv_rz**

说明：使用向零舍入模式将两个单精度浮点值相除。

调用接口：

```c
float fdiv_rz(float x, float y)
```

**fmul_rd**

说明：使用向下舍入模式将两个单精度浮点值相乘。

调用接口：

```c
float fmul_rd(float x, float y)
```

**fmul_rn**

说明：使用舍入到最接近偶数模式将两个单精度浮点值相乘。

调用接口：

```c
float fmul_rn(float x, float y)
```

**fmul_ru**

说明：使用向上舍入模式将两个单精度浮点值相乘。

调用接口：

```c
float fmul_ru(float x, float y)
```

**fmul_rz**

说明：使用向零舍入模式将两个单精度浮点值相乘。

<!-- ==== PAGE 863 ==== -->

调用接口：

```c
float fmul_rz(float x, float y)
```

**fmaf_rd**

说明：使用向下舍入模式返回 x * y + z。

调用接口：

```c
float fmaf_rd(float x, float y, float z)
```

**fmaf_rn**

说明：使用舍入到最接近偶数模式返回 x * y + z。

调用接口：

```c
float fmaf_rn(float x, float y, float z)
```

**fmaf_ru**

说明：使用向上舍入模式返回 x * y + z。

调用接口：

```c
float fmaf_ru(float x, float y, float z)
```

**fmaf_rz**

说明：使用向零舍入模式返回 x * y + z。

调用接口：

```c
float fmaf_rz(float x, float y, float z)
```

**frcp_rd**

说明：使用向下舍入模式计算 x 的倒数。

调用接口：

```c
float frcp_rd(float x)
```

**frcp_rn**

说明：使用舍入到最接近偶数模式计算 x 的倒数。

调用接口：

```c
float frcp_rn(float x)
```

**frcp_ru**

说明：使用向上舍入模式计算 x 的倒数。

调用接口：

```c
float frcp_ru(float x)
```

**frcp_rz**

说明：使用向零舍入模式计算 x 的倒数。

<!-- ==== PAGE 864 ==== -->

调用接口：

```c
float frcp_rz(float x)
```

**fsqrt_rd**

说明：使用向下舍入模式计算 x 的平方根。

调用接口：

```c
float fsqrt_rd(float x)
```

**fsqrt_rn**

说明：使用舍入到最接近偶数模式计算 x 的平方根。

调用接口：

```c
float fsqrt_rn(float x)
```

**fsqrt_ru**

说明：使用向上舍入模式计算 x 的平方根。

调用接口：

```c
float fsqrt_ru(float x)
```

**fsqrt_rz**

说明：使用向零舍入模式计算 x 的平方根。

调用接口：

```c
float fsqrt_rz(float x)
```

**dAdds_rd**

说明：使用向下舍入模式将两个双精度浮点值相加。

调用接口：

```c
double dAdds_rd(double x, double y)
```

**dAdds_rn**

说明：使用舍入到最接近偶数模式将两个双精度浮点值相加。

调用接口：

```c
double dAdds_rn(double x, double y)
```

**dAdds_ru**

说明：使用向上舍入模式将两个双精度浮点值相加。

调用接口：

```c
double dAdds_ru(double x, double y)
```

**dAdds_rz**

说明：使用向零舍入模式将两个双精度浮点值相加。

<!-- ==== PAGE 865 ==== -->

调用接口：

```c
double dAdds_rz(double x, double y)
```

**dsub_rd**

说明：使用向下舍入模式将两个双精度浮点值相减。

调用接口：

```c
double dsub_rd(double x, double y)
```

**dsub_rn**

说明：使用舍入到最接近偶数模式将两个双精度浮点值相减。

调用接口：

```c
double dsub_rn(double x, double y)
```

**dsub_ru**

说明：使用向上舍入模式将两个双精度浮点值相减。

调用接口：

```c
double dsub_ru(double x, double y)
```

**dsub_rz**

说明：使用向零舍入模式将两个双精度浮点值相减。

调用接口：

```c
double dsub_rz(double x, double y)
```

**ddiv_rd**

说明：使用向下舍入模式将两个双精度浮点值相除。

调用接口：

```c
double ddiv_rd(double x, double y)
```

**ddiv_rn**

说明：使用舍入到最接近偶数模式将两个双精度浮点值相除。

调用接口：

```c
double ddiv_rn(double x, double y)
```

**ddiv_ru**

说明：使用向上舍入模式将两个双精度浮点值相除。

调用接口：

```c
double ddiv_ru(double x, double y)
```

**ddiv_rz**

说明：使用向零舍入模式将两个双精度浮点值相除。

<!-- ==== PAGE 866 ==== -->

调用接口：

```c
double ddiv_rz(double x, double y)
```

**dmul_rd**

说明：使用向下舍入模式将两个双精度浮点值相乘。

调用接口：

```c
double dmul_rd(double x, double y)
```

**dmul_rn**

说明：使用舍入到最接近偶数模式将两个双精度浮点值相乘。

调用接口：

```c
double dmul_rn(double x, double y)
```

**dmul_ru**

说明：使用向上舍入模式将两个双精度浮点值相乘。

调用接口：

```c
double dmul_ru(double x, double y)
```

**dmul_rz**

说明：使用向零舍入模式将两个双精度浮点值相乘。

调用接口：

```c
double dmul_rz(double x, double y)
```

**fma_rd**

说明：使用向下舍入模式返回 x * y + z。

调用接口：

```c
double fma_rd(double x, double y, double z)
```

**fma_rn**

说明：使用舍入到最接近偶数模式返回 x * y + z。

调用接口：

```c
double fma_rn(double x, double y, double z)
```

**fma_ru**

说明：使用向上舍入模式返回 x * y + z。

调用接口：

```c
double fma_ru(double x, double y, double z)
```

**fma_rz**

说明：使用向零舍入模式返回 x * y + z。

<!-- ==== PAGE 867 ==== -->

调用接口：

```c
double fma_rz(double x, double y, double z)
```

**drcp_rd**

说明：使用向下舍入模式计算 x 的倒数。

调用接口：

```c
double drcp_rd(double x)
```

**drcp_rn**

说明：使用舍入到最接近偶数模式计算 x 的倒数。

调用接口：

```c
double drcp_rn(double x)
```

**drcp_ru**

说明：使用向上舍入模式计算 x 的倒数。

调用接口：

```c
double drcp_ru(double x)
```

**drcp_rz**

说明：使用向零舍入模式计算 x 的倒数。

调用接口：

```c
double drcp_rz(double x)
```

**dsqrt_rd**

说明：使用向下舍入模式计算 x 的平方根。

调用接口：

```c
double dsqrt_rd(double x)
```

**dsqrt_rn**

说明：使用舍入到最接近偶数模式计算 x 的平方根。

调用接口：

```c
double dsqrt_rn(double x)
```

**dsqrt_ru**

说明：使用向上舍入模式计算 x 的平方根。

调用接口：

```c
double dsqrt_ru(double x)
```

**dsqrt_rz**

说明：使用向零舍入模式计算 x 的平方根。

<!-- ==== PAGE 868 ==== -->

调用接口：

```c
double dsqrt_rz(double x)
```

## 浮点数类型转换函数

**double2float_rd**

说明：使用向下舍入模式将 double 转换为 float。

调用接口：

```c
float double2float_rd(double x)
```

**double2float_rn**

说明：使用舍入到最接近偶数模式将 double 转换为 float。

调用接口：

```c
float double2float_rn(double x)
```

**double2float_ru**

说明：使用向上舍入模式将 double 转换为 float。

调用接口：

```c
float double2float_ru(double x)
```

**double2float_rz**

说明：使用向零舍入模式将 double 转换为 float。

调用接口：

```c
float double2float_rz(double x)
```

**double2int_rd**

说明：使用向下舍入模式将 double 转换为有符号 int。

调用接口：

```c
int double2int_rd(double x)
```

**double2int_rn**

说明：使用舍入到最接近偶数模式将 double 转换为有符号 int。

调用接口：

```c
int double2int_rn(double x)
```

**double2int_ru**

说明：使用向上舍入模式将 double 转换为有符号 int。

调用接口：

```c
int double2int_ru(double x)
```

**double2int_rz**

说明：使用向零舍入模式将 double 转换为有符号 int。

<!-- ==== PAGE 869 ==== -->

调用接口：

```c
int double2int_rz(double x)
```

**double2ll_rd**

说明：使用向下舍入模式将 double 转换为 64 位有符号 int。

调用接口：

```c
long long double2ll_rd(double x)
```

**double2ll_rn**

说明：使用舍入到最接近偶数模式将 double 转换为 64 位有符号 int。

调用接口：

```c
long long double2ll_rn(double x)
```

**double2ll_ru**

说明：使用向上舍入模式将 double 转换为 64 位有符号 int。

调用接口：

```c
long long double2ll_ru(double x)
```

**double2ll_rz**

说明：使用向零舍入模式将 double 转换为 64 位有符号 int。

调用接口：

```c
long long double2ll_rz(double x)
```

**double2uint_rd**

说明：使用向下舍入模式将 double 转换为 unsigned int。

调用接口：

```c
unsigned int double2uint_rd(double x)
```

**double2uint_rn**

说明：使用舍入到最接近偶数模式将 double 转换为 unsigned int。

调用接口：

```c
unsigned int double2uint_rn(double x)
```

**double2uint_ru**

说明：使用向上舍入模式将 double 转换为 unsigned int。

调用接口：

```c
unsigned int double2uint_ru(double x)
```

**double2uint_rz**

说明：使用向零舍入模式将 double 转换为 unsigned int。

<!-- ==== PAGE 870 ==== -->

调用接口：

```c
unsigned int double2uint_rz(double x)
```

**double2ull_rd**

说明：使用向下舍入模式将 double 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long double2ull_rd(double x)
```

**double2ull_rn**

说明：使用舍入到最接近偶数模式将 double 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long double2ull_rn(double x)
```

**double2ull_ru**

说明：使用向上舍入模式将 double 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long double2ull_ru(double x)
```

**double2ull_rz**

说明：使用向零舍入模式将 double 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long double2ull_rz(double x)
```

**float2int_rd**

说明：使用向下舍入模式将 float 转换为有符号 int。

调用接口：

```c
int float2int_rd(float x)
```

**float2int_rn**

说明：使用舍入到最接近偶数模式将 float 转换为有符号 int。

调用接口：

```c
int float2int_rn(float x)
```

**float2int_ru**

说明：使用向上舍入模式将 float 转换为有符号 int。

调用接口：

```c
int float2int_ru(float x)
```

**float2int_rz**

说明：使用向零舍入模式将 float 转换为有符号 int。

<!-- ==== PAGE 871 ==== -->

调用接口：

```c
int float2int_rz(float x)
```

**float2ll_rd**

说明：使用向下舍入模式将 float 转换为有符号 64 位 int。

调用接口：

```c
long long float2ll_rd(float x)
```

**float2ll_rn**

说明：使用舍入到最接近偶数模式将 float 转换为有符号 64 位 int。

调用接口：

```c
long long float2ll_rn(float x)
```

**float2ll_ru**

说明：使用向上舍入模式将 float 转换为有符号 64 位 int。

调用接口：

```c
long long float2ll_ru(float x)
```

**float2ll_rz**

说明：使用向零舍入模式将 float 转换为有符号 64 位 int。

调用接口：

```c
long long float2ll_rz(float x)
```

**float2uint_rd**

说明：使用向下舍入模式将 float 转换为 unsigned int。

调用接口：

```c
unsigned int float2uint_rd(float x)
```

**float2uint_rn**

说明：使用舍入到最接近偶数模式将 float 转换为 unsigned int。

调用接口：

```c
unsigned int float2uint_rn(float x)
```

**float2uint_ru**

说明：使用向上舍入模式将 float 转换为 unsigned int。

调用接口：

```c
unsigned int float2uint_ru(float x)
```

**float2uint_rz**

说明：使用向零舍入模式将 float 转换为 unsigned int。

<!-- ==== PAGE 872 ==== -->

调用接口：

```c
unsigned int float2uint_rz(float x)
```

**float2ull_rd**

说明：使用向下舍入模式将 float 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long float2ull_rd(float x)
```

**float2ull_rn**

说明：使用舍入到最接近偶数模式将 float 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long float2ull_rn(float x)
```

**float2ull_ru**

说明：使用向上舍入模式将 float 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long float2ull_ru(float x)
```

**float2ull_rz**

说明：使用向零舍入模式将 float 转换为无符号 64 位 int。

调用接口：

```c
unsigned long long float2ull_rz(float x)
```

**int2double_rn**

说明：使用舍入到最接近偶数模式将有符号 int 转换为 double。

调用接口：

```c
double int2double_rn(int x)
```

**int2float_rd**

说明：使用向下舍入模式将有符号 int 转换为 float。

调用接口：

```c
float int2float_rd(int x)
```

**int2float_rn**

说明：使用舍入到最接近偶数模式将有符号 int 转换为 float。

调用接口：

```c
float int2float_rn(int x)
```

**int2float_ru**

说明：使用向上舍入模式将有符号 int 转换为 float。

<!-- ==== PAGE 873 ==== -->

调用接口：

```c
float int2float_ru(int x)
```

**int2float_rz**

说明：使用向零舍入模式将有符号 int 转换为 float。

调用接口：

```c
float int2float_rz(int x)
```

**ll2double_rd**

说明：使用向下舍入模式将有符号 64 位 int 转换为 double。

调用接口：

```c
double ll2double_rd(long long x)
```

**ll2double_rn**

说明：使用舍入到最接近偶数模式将有符号 64 位 int 转换为 double。

调用接口：

```c
double ll2double_rn(long long x)
```

**ll2double_ru**

说明：使用向上舍入模式将有符号 64 位 int 转换为 double。

调用接口：

```c
double ll2double_ru(long long x)
```

**ll2double_rz**

说明：使用向零舍入模式将有符号 64 位 int 转换为 double。

调用接口：

```c
double ll2double_rz(long long x)
```

**ll2float_rd**

说明：使用向下舍入模式将有符号 64 位 int 转换为 float。

调用接口：

```c
float ll2float_rd(long long x)
```

**ll2float_rn**

说明：使用舍入到最接近偶数模式将有符号 64 位 int 转换为 float。

调用接口：

```c
float ll2float_rn(long long x)
```

**ll2float_ru**

说明：使用向上舍入模式将有符号 64 位 int 转换为 float。

<!-- ==== PAGE 874 ==== -->

调用接口：

```c
float ll2float_ru(long long x)
```

**ll2float_rz**

说明：使用向零舍入模式将有符号 64 位 int 转换为 float。

调用接口：

```c
float ll2float_rz(long long x)
```

**uint2double_rn**

说明：使用舍入到最接近偶数模式将 unsigned int 转换为 double。

调用接口：

```c
double uint2double_rn(unsigned int x)
```

**uint2float_rd**

说明：使用向下舍入模式将 unsigned int 转换为 float。

调用接口：

```c
float uint2float_rd(unsigned int x)
```

**uint2float_rn**

说明：使用舍入到最接近偶数模式将 unsigned int 转换为 float。

调用接口：

```c
float uint2float_rn(unsigned int x)
```

**uint2float_ru**

说明：使用向上舍入模式将 unsigned int 转换为 float。

调用接口：

```c
float uint2float_ru(unsigned int x)
```

**uint2float_rz**

说明：使用向零舍入模式将 unsigned int 转换为 float。

调用接口：

```c
float uint2float_rz(unsigned int x)
```

**ull2float_rd**

说明：使用向下舍入模式将无符号 64 位 int 转换为 float。

调用接口：

```c
float ull2float_rd(unsigned long long x)
```

**ull2float_rn**

说明：使用舍入到最接近偶数模式将无符号 64 位 int 转换为 float。

<!-- ==== PAGE 875 ==== -->

调用接口：

```c
float ull2float_rn(unsigned long long x)
```

**ull2float_ru**

说明：使用向上舍入模式将无符号 64 位 int 转换为 float。

调用接口：

```c
float ull2float_ru(unsigned long long x)
```

**ull2float_rz**

说明：使用向零舍入模式将无符号 64 位 int 转换为 float。

调用接口：

```c
float ull2float_rz(unsigned long long x)
```

**ull2double_rd**

说明：使用向下舍入模式将无符号 64 位 int 转换为 double。

调用接口：

```c
double ull2double_rd(unsigned long long x)
```

**ull2double_rn**

说明：使用舍入到最接近偶数模式将无符号 64 位 int 转换为 double。

调用接口：

```c
double ull2double_rn(unsigned long long x)
```

**ull2double_ru**

说明：使用向上舍入模式将无符号 64 位 int 转换为 double。

调用接口：

```c
double ull2double_ru(unsigned long long x)
```

**ull2double_rz**

说明：使用向零舍入模式将无符号 64 位 int 转换为 double。

调用接口：

```c
double ull2double_rz(unsigned long long x)
```

**double2hiint**

说明：将 double 值的高 32 位解释为有符号 int。

调用接口：

```c
int double2hiint(double x)
```

**double2loint**

说明：将 double 值的低 32 位解释为有符号 int。

<!-- ==== PAGE 876 ==== -->

调用接口：

```c
int double2loint(double x)
```

**double_as_longlong**

说明：将 double 值的位解释为有符号 64 位 int。

调用接口：

```c
long long double_as_longlong(double x)
```

**float_as_int**

说明：将 float 值的位解释为有符号 int。

调用接口：

```c
int float_as_int(float x)
```

**float_as_uint**

说明：将 float 值的位解释为 unsigned int。

调用接口：

```c
unsigned int float_as_uint(float x)
```

**hiloint2double**

说明：将高、低 32 位整数值解释为 double。

调用接口：

```c
double hiloint2double(int hi, int log)
```

**int_as_float**

说明：将 int 的 32 位解释为 float。

调用接口：

```c
float int_as_float(int x)
```

**longlong_as_double**

说明：将有符号 64 位 int 的 64 位解释为 double 值。

调用接口：

```c
double longlong_as_double(long long x)
```

**uint_as_float**

说明：将 unsigned int 的 32 位解释为 float 值。

调用接口：

```c
float uint_as_float(unsigned int x)
```

## 半精度类型转换函数

**double2half**

说明：使用舍入到最接近偶数模式将 double 值转换为半精度。

<!-- ==== PAGE 877 ==== -->

调用接口：

```c
sycl::half double2half(double x)
```

**float2half_rd**

说明：使用向下舍入模式将 float 值转换为半精度。

调用接口：

```c
sycl::half float2half_rd(float x)
```

**float2half_rn**

说明：使用舍入到最接近偶数模式将 float 值转换为半精度。

调用接口：

```c
sycl::half float2half_rn(float x)
```

**float2half_ru**

说明：使用向上舍入模式将 float 值转换为半精度。

调用接口：

```c
sycl::half float2half_ru(float x)
```

**float2half_rz**

说明：使用向零舍入模式将 float 值转换为半精度。

调用接口：

```c
sycl::half float2half_rz(float x)
```

**half2float**

说明：将半精度转换为 float。

调用接口：

```c
float a half2float(sycl::half x)
```

**half2int_rd**

说明：使用向下舍入模式将半精度转换为有符号 int。

调用接口：

```c
int a half2int_rd(sycl::half x)
```

**half2int_rn**

说明：使用舍入到最接近偶数模式将半精度转换为有符号 int。

调用接口：

```c
int a half2int_rn(sycl::half x)
```

**half2int_ru**

说明：使用向上舍入模式将半精度转换为有符号 int。

<!-- ==== PAGE 878 ==== -->

调用接口：

```c
int a half2int_ru(sycl::half x)
```

**half2int_rz**

说明：使用向零舍入模式将半精度转换为有符号 int。

调用接口：

```c
int a half2int_rz(sycl::half x)
```

**half2ll_rd**

说明：使用向下舍入模式将半精度转换为有符号 64 位 int。

调用接口：

```c
long long a half2ll_rd(sycl::half x)
```

**half2ll_rn**

说明：使用舍入到最接近偶数模式将半精度转换为有符号 64 位 int。

调用接口：

```c
long long a half2ll_rn(sycl::half x)
```

**half2ll_ru**

说明：使用向上舍入模式将半精度转换为有符号 64 位 int。

调用接口：

```c
long long a half2ll_ru(sycl::half x))
```

**half2ll_rz**

说明：使用向零舍入模式将半精度转换为有符号 64 位 int。

调用接口：

```c
long long a half2ll_rz(sycl::half x)
```

**half2short_rd**

说明：使用向下舍入模式将半精度转换为有符号 short 整数。

调用接口：

```c
short a half2short_rd(sycl::half x)
```

**half2short_rn**

说明：使用舍入到最接近偶数模式将半精度转换为有符号 short 整数。

调用接口：

```c
short a half2short_rn(sycl::half x)
```

**half2short_ru**

说明：使用向上舍入模式将半精度转换为有符号 short 整数。

<!-- ==== PAGE 879 ==== -->

调用接口：

```c
short a half2short_ru(sycl::half x)
```

**half2short_rz**

说明：使用向零舍入模式将半精度转换为有符号 short 整数。

调用接口：

```c
short a half2short_rz(sycl::half x)
```

**half2uint_rd**

说明：使用向下舍入模式将半精度转换为 unsigned int。

调用接口：

```c
unsigned int a half2uint_rd(sycl::half x)
```

**half2uint_rn**

说明：使用舍入到最接近偶数模式将半精度转换为 unsigned int。

调用接口：

```c
unsigned int a half2uint_rn(sycl::half x)
```

**half2uint_ru**

说明：使用向上舍入模式将半精度转换为 unsigned int。

调用接口：

```c
unsigned int a half2uint_ru(sycl::half x)
```

**half2uint_rz**

说明：使用向零舍入模式将半精度转换为 unsigned int。

调用接口：

```c
unsigned int a half2uint_rz(sycl::half x)
```

**half2ull_rd**

说明：使用向下舍入模式将半精度转换为无符号 64 位 int。

调用接口：

```c
unsigned long long a half2ull_rd(sycl::half x)
```

**half2ull_rn**

说明：使用舍入到最接近偶数模式将半精度转换为无符号 64 位 int。

调用接口：

```c
unsigned long long a half2ull_rn(sycl::half x)
```

**half2ull_ru**

说明：使用向上舍入模式将半精度转换为无符号 64 位 int。

<!-- ==== PAGE 880 ==== -->

调用接口：

```c
unsigned long long a half2ull_ru(sycl::half x)
```

**half2ull_rz**

说明：使用向零舍入模式将半精度转换为无符号 64 位 int。

调用接口：

```c
unsigned long long a half2ull_rz(sycl::half x)
```

**half2ushort_rd**

说明：使用向下舍入模式将半精度转换为无符号 short 整数。

调用接口：

```c
unsigned short a half2ushort_rd(sycl::half x)
```

**half2ushort_rn**

说明：使用舍入到最接近偶数模式将半精度转换为无符号 short 整数。

调用接口：

```c
unsigned short a half2ushort_rn(sycl::half x)
```

**half2ushort_ru**

说明：使用向上舍入模式将半精度转换为无符号 short 整数。

调用接口：

```c
unsigned short a half2ushort_ru(sycl::half x)
```

**half2ushort_rz**

说明：使用向零舍入模式将半精度转换为无符号 short 整数。

调用接口：

```c
unsigned short a half2ushort_rz(sycl::half x)
```

**int2half_rd**

说明：使用向下舍入模式将有符号 int 转换为半精度。

调用接口：

```c
sycl::half int2half_rd(int x)
```

**int2half_rn**

说明：使用舍入到最接近偶数模式将有符号 int 转换为半精度。

调用接口：

```c
sycl::half int2half_rn(int x)
```

**int2half_ru**

说明：使用向上舍入模式将有符号 int 转换为半精度。

<!-- ==== PAGE 881 ==== -->

调用接口：

```c
sycl::half int2half_ru(int x)
```

**int2half_rz**

说明：使用向零舍入模式将有符号 int 转换为半精度。

调用接口：

```c
sycl::half int2half_rz(int x)
```

**ll2half_rd**

说明：使用向下舍入模式将有符号 64 位 int 转换为半精度。

调用接口：

```c
sycl::half ll2half_rd(long long x)
```

**ll2half_rn**

说明：使用舍入到最接近偶数模式将有符号 64 位 int 转换为半精度。

调用接口：

```c
sycl::half ll2half_rn(long long x)
```

**ll2half_ru**

说明：使用向上舍入模式将有符号 64 位 int 转换为半精度。

调用接口：

```c
sycl::half ll2half_ru(long long x)
```

**ll2half_rz**

说明：使用向零舍入模式将有符号 64 位 int 转换为半精度。

调用接口：

```c
sycl::half ll2half_rz(long long x)
```

**short2half_rd**

说明：使用向下舍入模式将 short 整数转换为半精度。

调用接口：

```c
sycl::half short2half_rd(short x)
```

**short2half_rn**

说明：使用舍入到最接近偶数模式将 short 整数转换为半精度。

调用接口：

```c
sycl::half short2half_rn(short x)
```

**short2half_ru**

说明：使用向上舍入模式将 short 整数转换为半精度。

<!-- ==== PAGE 882 ==== -->

调用接口：

```c
sycl::half short2half_ru(short x)
```

**short2half_rz**

说明：使用向零舍入模式将 short 整数转换为半精度。

调用接口：

```c
sycl::half short2half_rz(short x)
```

**uint2half_rd**

说明：使用向下舍入模式将 unsigned int 转换为半精度。

调用接口：

```c
sycl::half uint2half_rd(unsigned int x)
```

**uint2half_rn**

说明：使用舍入到最接近偶数模式将 unsigned int 转换为半精度。

调用接口：

```c
sycl::half uint2half_rn(unsigned int x)
```

**uint2half_ru**

说明：使用向上舍入模式将 unsigned int 转换为半精度。

调用接口：

```c
sycl::half uint2half_ru(unsigned int x)
```

**uint2half_rz**

说明：使用向零舍入模式将 unsigned int 转换为半精度。

调用接口：

```c
sycl::half uint2half_rz(unsigned int x)
```

**ull2half_rd**

说明：使用向下舍入模式将无符号 64 位整数转换为半精度。

调用接口：

```c
sycl::half ull2half_rd(unsigned long long x)
```

**ull2half_rn**

说明：使用舍入到最接近偶数模式将无符号 64 位整数转换为半精度。

调用接口：

```c
sycl::half ull2half_rn(unsigned long long x)
```

**ull2half_ru**

说明：使用向上舍入模式将无符号 64 位整数转换为半精度。

<!-- ==== PAGE 883 ==== -->

调用接口：

```c
sycl::half ull2half_ru(unsigned long long x)
```

**ull2half_rz**

说明：使用向零舍入模式将无符号 64 位整数转换为半精度。

调用接口：

```c
sycl::half ull2half_rz(unsigned long long x)
```

**ushort2half_rd**

说明：使用向下舍入模式将 unsigned short 转换为半精度。

调用接口：

```c
sycl::half ushort2half_rd(unsigned short)
```

**ushort2half_rn**

说明：使用舍入到最接近偶数模式将 unsigned short 转换为半精度。

调用接口：

```c
sycl::half ushort2half_rn(unsigned short)
```

**ushort2half_ru**

说明：使用向上舍入模式将 unsigned short 转换为半精度。

调用接口：

```c
sycl::half ushort2half_ru(unsigned short)
```

**ushort2half_rz**

说明：使用向零舍入模式将 unsigned short 转换为半精度。

调用接口：

```c
sycl::half ushort2half_rz(unsigned short)
```

## bfloat16 类型转换函数

**bfloat162float**

说明：将 bfloat16 值转换为 float。

调用接口：

```c
float bfloat162float(sycl::ext::oneapi::bfloat16)
```

**bfloat162int_rd**

说明：使用向下舍入模式将 bfloat16 值转换为有符号 int。

调用接口：

```c
int bfloat162int_rd(sycl::ext::oneapi::bfloat16)
```

**bfloat162int_rn**

说明：使用舍入到最接近偶数模式将 bfloat16 值转换为有符号 int。

<!-- ==== PAGE 884 ==== -->

调用接口：

```c
int bfloat162int_rn(sycl::ext::oneapi::bfloat16)
```

**bfloat162int_ru**

说明：使用向上舍入模式将 bfloat16 值转换为有符号 int。

调用接口：

```c
int bfloat162int_ru(sycl::ext::oneapi::bfloat16)
```

**bfloat162int_rz**

说明：使用向零舍入模式将 bfloat16 值转换为有符号 int。

调用接口：

```c
int bfloat162int_rz(sycl::ext::oneapi::bfloat16)
```

**bfloat162ll_rd**

说明：使用向下舍入模式将 bfloat16 值转换为有符号 64 位 int。

调用接口：

```c
long long bfloat162ll_rd(sycl::ext::oneapi::bfloat16)
```

**bfloat162ll_rn**

说明：使用舍入到最接近偶数模式将 bfloat16 值转换为有符号 64 位 int。

调用接口：

```c
long long bfloat162ll_rn(sycl::ext::oneapi::bfloat16)
```

**bfloat162ll_ru**

说明：使用向上舍入模式将 bfloat16 值转换为有符号 64 位 int。

调用接口：

```c
long long bfloat162ll_ru(sycl::ext::oneapi::bfloat16)
```

**bfloat162ll_rz**

说明：使用向零舍入模式将 bfloat16 值转换为有符号 64 位 int。

调用接口：

```c
long long bfloat162ll_rz(sycl::ext::oneapi::bfloat16)
```

**bfloat162short_rd**

说明：使用向下舍入模式将 bfloat16 值转换为有符号 short int。

调用接口：

```c
short bfloat162short_rd(sycl::ext::oneapi::bfloat16)
```

**bfloat162short_rn**

说明：使用舍入到最接近偶数模式将 bfloat16 值转换为有符号 short int。

<!-- ==== PAGE 885 ==== -->

调用接口：

```c
short bfloat162short_rn(sycl::ext::oneapi::bfloat16)
```

**bfloat162short_ru**

说明：使用向上舍入模式将 bfloat16 值转换为有符号 short int。

调用接口：

```c
short bfloat162short_ru(sycl::ext::oneapi::bfloat16)
```

**bfloat162short_rz**

说明：使用向零舍入模式将 bfloat16 值转换为有符号 short int。

调用接口：

```c
short bfloat162short_rz(sycl::ext::oneapi::bfloat16)
```

**bfloat162uint_rd**

说明：使用向下舍入模式将 bfloat16 值转换为 unsigned int。

调用接口：

```c
unsigned int bfloat162uint_rd(sycl::ext::oneapi::bfloat16)
```

**bfloat162uint_rn**

说明：使用舍入到最接近偶数模式将 bfloat16 值转换为 unsigned int。

调用接口：

```c
unsigned int bfloat162uint_rn(sycl::ext::oneapi::bfloat16)
```

**bfloat162uint_ru**

说明：使用向上舍入模式将 bfloat16 值转换为 unsigned int。

调用接口：

```c
unsigned int bfloat162uint_ru(sycl::ext::oneapi::bfloat16)
```

**bfloat162uint_rz**

说明：使用向零舍入模式将 bfloat16 值转换为 unsigned int。

调用接口：

```c
unsigned int bfloat162uint_rz(sycl::ext::oneapi::bfloat16)
```

**bfloat162ull_rd**

说明：使用向下舍入模式将 bfloat16 值转换为无符号 64 位 int。

调用接口：

```c
unsigned long long bfloat162ull_rd(sycl::ext::oneapi::bfloat16)
```

**bfloat162ull_rn**

说明：使用舍入到最接近偶数模式将 bfloat16 值转换为无符号 64 位 int。

<!-- ==== PAGE 886 ==== -->

调用接口：

```c
unsigned long long bfloat162ull_rn(sycl::ext::oneapi::bfloat16)
```

**bfloat162ull_ru**

说明：使用向上舍入模式将 bfloat16 值转换为无符号 64 位 int。

调用接口：

```c
unsigned long long bfloat162ull_ru(sycl::ext::oneapi::bfloat16)
```

**bfloat162ull_rz**

说明：使用向零舍入模式将 bfloat16 值转换为无符号 64 位 int。

调用接口：

```c
unsigned long long bfloat162ull_rz(sycl::ext::oneapi::bfloat16)
```

**bfloat162ushort_rd**

说明：使用向下舍入模式将 bfloat16 值转换为无符号 short int。

调用接口：

```c
unsigned short bfloat162ushort_rd(sycl::ext::oneapi::bfloat16)
```

**bfloat162ushort_rn**

说明：使用舍入到最接近偶数模式将 bfloat16 值转换为无符号 short int。

调用接口：

```c
unsigned short bfloat162ushort_rn(sycl::ext::oneapi::bfloat16)
```

**bfloat162ushort_ru**

说明：使用向上舍入模式将 bfloat16 值转换为无符号 short int。

调用接口：

```c
unsigned short bfloat162ushort_ru(sycl::ext::oneapi::bfloat16)
```

**bfloat162ushort_rz**

说明：使用向零舍入模式将 bfloat16 值转换为无符号 short int。

调用接口：

```c
unsigned short bfloat162ushort_rz(sycl::ext::oneapi::bfloat16)
```

**double2bfloat16**

说明：使用舍入到最接近偶数模式将 double 值转换为 bfloat16。

调用接口：

```c
sycl::ext::oneapi::bfloat16 double2bfloat16(double x)
```

**float2bfloat16**

说明：使用舍入到最接近偶数模式将 float 值转换为 bfloat16。
