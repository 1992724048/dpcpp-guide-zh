<!-- ==== PAGE 855 ==== -->


SYCL* 设备库（SYCL* Device Library）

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
<!-- ==== PAGE 887 ==== -->

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 float2bfloat16(float x)
```

#### float2bfloat16_rd

说明：使用向下舍入模式将 float 值转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 float2bfloat16_rd(float x)
```

#### float2bfloat16_rn

说明：使用舍入到最接近偶数模式将 float 值转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 float2bfloat16_rn(float x)
```

#### float2bfloat16_ru

说明：使用向上舍入模式将 float 值转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 float2bfloat16_ru(float x)
```

#### float2bfloat16_rz

说明：使用向零舍入模式将 float 值转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 float2bfloat16_rz(float x)
```

#### int2bfloat16_rd

说明：使用向下舍入模式将有符号整数（signed int）转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 int2bfloat16_rd(int x)
```

#### int2bfloat16_rn

说明：使用舍入到最接近偶数模式将有符号整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 int2bfloat16_rn(int x)
```

#### int2bfloat16_ru

说明：使用向上舍入模式将有符号整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 int2bfloat16_ru(int x)
```

#### int2bfloat16_rz

说明：使用向零舍入模式将有符号整数转换为 bfloat16。

<!-- ==== PAGE 888 ==== -->

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 int2bfloat16_rz(int x)
```

#### ll2bfloat16_rd

说明：使用向下舍入模式将有符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ll2bfloat16_rd(long long x)
```

#### ll2bfloat16_rn

说明：使用舍入到最接近偶数模式将有符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ll2bfloat16_rn(long long x)
```

#### ll2bfloat16_ru

说明：使用向上舍入模式将有符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ll2bfloat16_ru(long long x)
```

#### ll2bfloat16_rz

说明：使用向零舍入模式将有符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ll2bfloat16_rz(long long x)
```

#### short2bfloat16_rd

说明：使用向下舍入模式将有符号短整型（signed short int）转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 short2bfloat16_rd(short x)
```

#### short2bfloat16_rn

说明：使用舍入到最接近偶数模式将有符号短整型转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 short2bfloat16_rn(short x)
```

#### short2bfloat16_ru

说明：使用向上舍入模式将有符号短整型转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 short2bfloat16_ru(short x)
```

#### short2bfloat16_rz

说明：使用向零舍入模式将有符号短整型转换为 bfloat16。

<!-- ==== PAGE 889 ==== -->

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 short2bfloat16_rz(short x)
```

#### uint2bfloat16_rd

说明：使用向下舍入模式将无符号整数（unsigned int）转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 uint2bfloat16_rd(unsigned int x)
```

#### uint2bfloat16_rn

说明：使用舍入到最接近偶数模式将无符号整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 uint2bfloat16_rn(unsigned int x)
```

#### uint2bfloat16_ru

说明：使用向上舍入模式将无符号整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 uint2bfloat16_ru(unsigned int x)
```

#### uint2bfloat16_rz

说明：使用向零舍入模式将无符号整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 uint2bfloat16_rz(unsigned int x)
```

#### ull2bfloat16_rd

说明：使用向下舍入模式将无符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ull2bfloat16_rd(unsigned long long x)
```

#### ull2bfloat16_rn

说明：使用舍入到最接近偶数模式将无符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ull2bfloat16_rn(unsigned long long x)
```

#### ull2bfloat16_ru

说明：使用向上舍入模式将无符号 64 位整数转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ull2bfloat16_ru(unsigned long long x)
```

#### ull2bfloat16_rz

说明：使用向零舍入模式将无符号 64 位整数转换为 bfloat16。

<!-- ==== PAGE 890 ==== -->

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ull2bfloat16_rz(unsigned long long x)
```

#### ushort2bfloat16_rd

说明：使用向下舍入模式将无符号短整型转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ushort2bfloat16_rd(unsigned short x)
```

#### ushort2bfloat16_rn

说明：使用舍入到最接近偶数模式将无符号短整型转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ushort2bfloat16_rn(unsigned short x)
```

#### ushort2bfloat16_ru

说明：使用向上舍入模式将无符号短整型转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ushort2bfloat16_ru(unsigned short x)
```

#### ushort2bfloat16_rz

说明：使用向零舍入模式将无符号短整型转换为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ushort2bfloat16_rz(unsigned short x)
```

#### bfloat16_as_ushort

说明：将 bfloat16 值的 16 位解释为无符号短整型。

调用接口：

```cpp
unsigned short bfloat16_as_ushort(sycl::ext::oneapi::bfloat16 x)
```

#### bfloat16_as_short

说明：将 bfloat16 值的 16 位解释为有符号短整型。

调用接口：

```cpp
short bfloat16_as_short(sycl::ext::oneapi::bfloat16 x)
```

#### short_as_bfloat16

说明：将 short 值的 16 位解释为 bfloat16。

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 short_as_bfloat16(short x)
```

#### ushort_as_bfloat16

说明：将无符号 short 值的 16 位解释为 bfloat16。

<!-- ==== PAGE 891 ==== -->

调用接口：

```cpp
sycl::ext::oneapi::bfloat16 ushort_as_bfloat16(unsigned short x)
```

## Simple Half-Precision Arithmetic Math Functions（简单半精度算术数学函数）

#### hadd

说明：半精度值加法。

调用接口：

```cpp
sycl::half hadd(sycl::half x, sycl::half y)
```

#### hadd_sat

说明：半精度值加法，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half hadd_sat(sycl::half x, sycl::half y)
```

#### hfma

说明：对半精度执行融合乘加（fused multiply-add）运算。

调用接口：

```cpp
sycl::half hfma(sycl::half x, sycl::half y, sycl::half z)
```

#### hfma_sat

说明：对半精度执行融合乘加运算，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half hfma_sat(sycl::half x, sycl::half y, sycl::half z)
```

#### hfma_relu

说明：对半精度执行融合乘加运算；负结果被钳制（clamp）为 0。

调用接口：

```cpp
sycl::half hfma_relu(sycl::half x, sycl::half y, sycl::half z)
```

#### hmul

说明：半精度值乘法。

调用接口：

```cpp
sycl::half hmul(sycl::half x, sycl::half y)
```

#### hmul_sat

说明：半精度值乘法，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half hmul_sat(sycl::half x, sycl::half y)
```

#### hdiv

说明：半精度值除法。

<!-- ==== PAGE 892 ==== -->

调用接口：

```cpp
sycl::half hdiv(sycl::half x, sycl::half y)
```

#### hsub

说明：半精度值减法。

调用接口：

```cpp
sycl::half hsub(sycl::half x, sycl::half y)
```

#### hsub_sat

说明：半精度值减法，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half hsub_sat(sycl::half x, sycl::half y)
```

#### hneg

说明：对输入的半精度值取负并返回结果。

调用接口：

```cpp
sycl::half hneg(sycl::half x)
```

#### hadd2

说明：对 sycl::half2 执行逐元素（element-wise）半精度加法。

调用接口：

```cpp
sycl::half2 hadd2(sycl::half2 x, sycl::half2 y)
```

#### hadd2_sat

说明：对 sycl::half2 执行逐元素半精度加法，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half2 hadd2_sat(sycl::half2 x, sycl::half2 y)
```

#### hfma2

说明：对 sycl::half2 执行逐元素融合乘加运算。

调用接口：

```cpp
sycl::half2 hfma2(sycl::half2 x, sycl::half2 y, sycl::half2 z)
```

#### hfma2_sat

说明：对 sycl::half2 执行逐元素融合乘加运算，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half2 hfma2_sat(sycl::half2 x, sycl::half2 y, sycl::half2 z)
```

#### hfma2_relu

说明：对 sycl::half2 执行逐元素融合乘加运算，负结果被钳制为 0。

<!-- ==== PAGE 893 ==== -->

调用接口：

```cpp
sycl::half2 hfma2_relu(sycl::half2 x, sycl::half2 y, sycl::half2 z)
```

#### hmul2

说明：对 sycl::half2 执行逐元素半精度乘法。

调用接口：

```cpp
sycl::half2 hmul2(sycl::half2 x, sycl::half2 y)
```

#### hmul2_sat

说明：对 sycl::half2 执行逐元素半精度乘法，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half2 hmul2_sat(sycl::half2 x, sycl::half2 y)
```

#### h2div

说明：对 sycl::half2 执行逐元素半精度除法。

调用接口：

```cpp
sycl::half2 h2div(sycl::half2 x, sycl::half2 y)
```

#### hneg2

说明：对 sycl::half2 输入的每个元素取负并返回结果。

调用接口：

```cpp
sycl::half2 hneg2(sycl::half2 x)
```

#### hsub2

说明：对 sycl::half2 执行逐元素半精度减法。

调用接口：

```cpp
sycl::half2 hsub2(sycl::half2 x, sycl::half2 y)
```

#### hsub2_sat

说明：对 sycl::half2 执行逐元素半精度减法，饱和到 [0.0, 1.0]。

调用接口：

```cpp
sycl::half2 hsub2_sat(sycl::half2 x, sycl::half2 y)
```

#### hcmadd

说明：对于 sycl::half2，输入 x、y、z 各自包含两个半精度元素 x0、x1、y0、y1、z0 和 z1。示例：

```cpp
sycl::half c0 = x0 * y0 - x1 * y1 + z0;
sycl::half c1 = x0 * y1 + x1 * y0 + z1;
return sycl::half2{c0, c1};
```

<!-- ==== PAGE 894 ==== -->

调用接口：

```cpp
sycl::half2 hcmadd(sycl::half2 x, sycl::half2 y, sycl::half2 z)
```

## Half-Precision Comparison Functions（半精度比较函数）

#### hisnan

说明：如果输入的半精度值为 NAN，返回 true。

调用接口：

```cpp
bool hisnan(sycl::half x)
```

#### heq

说明：如果两个输入的半精度值相等，返回 true。

调用接口：

```cpp
bool heq(sycl::half x, sycl::half y)
```

#### hequ

说明：如果两个输入的半精度值相等，返回 true。如果输入包含 NAN，最终结果为 true。

调用接口：

```cpp
bool hequ(sycl::half x, sycl::half y)
```

#### hge

说明：对于两个半精度输入 x、y，如果 x >= y，返回 true。

调用接口：

```cpp
bool hge(sycl::half x, sycl::half y)
```

#### hgeu

说明：对于两个半精度输入 x、y，如果 x >= y，返回 true。如果输入包含 NAN，最终结果为 true。

调用接口：

```cpp
bool hgeu(sycl::half x, sycl::half y)
```

#### hgt

说明：对于两个半精度输入 x、y，如果 x > y，返回 true。

调用接口：

```cpp
bool hgt(sycl::half x, sycl::half y)
```

#### hgtu

说明：对于两个半精度输入 x、y，如果 x > y，返回 true。如果输入包含 NAN，最终结果为 true。

调用接口：

```cpp
bool hgtu(sycl::half x, sycl::half y)
```

<!-- ==== PAGE 895 ==== -->

#### hle

说明：对于两个半精度输入 x、y，如果 x <= y，返回 true。

调用接口：

```cpp
bool hle(sycl::half x, sycl::half y)
```

#### hleu

说明：对于两个半精度输入 x、y，如果 x <= y，返回 true。如果输入包含 NAN，最终结果为 true。

调用接口：

```cpp
bool hleu(sycl::half x, sycl::half y)
```

#### hlt

说明：对于两个半精度输入 x、y，如果 x < y，返回 true。

调用接口：

```cpp
bool hlt(sycl::half x, sycl::half y)
```

#### hltu

说明：对于两个半精度输入 x、y，如果 x < y，返回 true。如果输入包含 NAN，最终结果为 true。

调用接口：

```cpp
bool hltu(sycl::half x, sycl::half y)
```

#### hne

说明：如果两个输入的半精度值不相等，返回 true。

调用接口：

```cpp
bool hne(sycl::half x, sycl::half y)
```

#### hneu

说明：如果两个输入的半精度值不相等，返回 true。如果输入包含 NAN，最终结果为 true。

调用接口：

```cpp
bool hneu(sycl::half x, sycl::half y)
```

#### hbeq2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 == y0);
bool b1 = (x1 == y1);
```

仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbeq2(sycl::half2 x, sycl::half2 y)
```

<!-- ==== PAGE 896 ==== -->

#### hbequ2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 == y0);
bool b1 = (x1 == y1);
```

如果 x0 或 y0 任一为 NAN，则 b0 为 true；如果 y0 或 y1 任一为 NAN，则 b1 为 true。仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbequ2(sycl::half2 x, sycl::half2 y)
```

#### hbge2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 >= y0);
bool b1 = (x1 >= y1);
```

仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbge2(sycl::half2 x, sycl::half2 y)
```

#### hbgeu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 >= y0);
bool b1 = (x1 >= y1);
```

如果 x0 或 y0 任一为 NAN，则 b0 为 true；如果 y0 或 y1 任一为 NAN，则 b1 为 true。仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbgeu2(sycl::half2 x, sycl::half2 y)
```

#### hbgt2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 > y0);
bool b1 = (x1 > y1);
```

仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbgt2(sycl::half2 x, sycl::half2 y)
```

#### hbgtu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 > y0);
bool b1 = (x1 > y1);
```

如果 x0 或 y0 任一为 NAN，则 b0 为 true；如果 y0 或 y1 任一为 NAN，则 b1 为 true。仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbgtu2(sycl::half2 x, sycl::half2 y)
```

<!-- ==== PAGE 897 ==== -->

#### hble2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 <= y0);
bool b1 = (x1 <= y1);
```

仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hble2(sycl::half2 x, sycl::half2 y)
```

#### hbleu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 <= y0);
bool b1 = (x1 <= y1);
```

如果 x0 或 y0 任一为 NAN，则 b0 为 true；如果 y0 或 y1 任一为 NAN，则 b1 为 true。仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbleu2(sycl::half2 x, sycl::half2 y)
```

#### hblt2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 < y0);
bool b1 = (x1 < y1);
```

仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hblt2(sycl::half2 x, sycl::half2 y)
```

#### hbltu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 < y0);
bool b1 = (x1 < y1);
```

如果 x0 或 y0 任一为 NAN，则 b0 为 true；如果 y0 或 y1 任一为 NAN，则 b1 为 true。仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbltu2(sycl::half2 x, sycl::half2 y)
```

#### hbne2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 != y0);
bool b1 = (x1 != y1);
```

仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbne2(sycl::half2 x, sycl::half2 y)
```

<!-- ==== PAGE 898 ==== -->

#### hbneu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
bool b0 = (x0 != y0);
bool b1 = (x1 != y1);
```

如果 x0 或 y0 任一为 NAN，则 b0 为 true；如果 y0 或 y1 任一为 NAN，则 b1 为 true。仅当 b0 和 b1 都为 true 时返回 true。

调用接口：

```cpp
bool hbneu2(sycl::half2 x, sycl::half2 y)
```

#### heq2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 == y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 == y1) ? 1.0 : 0.0;
```

返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 heq2(sycl::half2 x, sycl::half2 y)
```

#### hequ2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 == y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 == y1) ? 1.0 : 0.0;
```

如果 x0 或 y0 任一为 NAN，则 b0 为 1.0；如果 y0 或 y1 任一为 NAN，则 b1 为 1.0。返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hequ2(sycl::half2 x, sycl::half2 y)
```

#### hge2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 >= y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 >= y1) ? 1.0 : 0.0;
```

返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hge2(sycl::half2 x, sycl::half2 y)
```

#### hgeu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 >= y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 >= y1) ? 1.0 : 0.0;
```

如果 x0 或 y0 任一为 NAN，则 b0 为 1.0；如果 y0 或 y1 任一为 NAN，则 b1 为 1.0。返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hgeu2(sycl::half2 x, sycl::half2 y)
```

<!-- ==== PAGE 899 ==== -->

#### hgt2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 > y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 > y1) ? 1.0 : 0.0;
```

返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hgt2(sycl::half2 x, sycl::half2 y)
```

#### hgtu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 > y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 > y1) ? 1.0 : 0.0;
```

如果 x0 或 y0 任一为 NAN，则 b0 为 1.0；如果 y0 或 y1 任一为 NAN，则 b1 为 1.0。返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hgtu2(sycl::half2 x, sycl::half2 y)
```

#### hle2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 <= y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 <= y1) ? 1.0 : 0.0;
```

返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hle2(sycl::half2 x, sycl::half2 y)
```

#### hleu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 <= y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 <= y1) ? 1.0 : 0.0;
```

如果 x0 或 y0 任一为 NAN，则 b0 为 1.0；如果 y0 或 y1 任一为 NAN，则 b1 为 1.0。返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hleu2(sycl::half2 x, sycl::half2 y)
```

#### hlt2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 < y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 < y1) ? 1.0 : 0.0;
```

返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hlt2(sycl::half2 x, sycl::half2 y)
```

<!-- ==== PAGE 900 ==== -->

#### hltu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 < y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 < y1) ? 1.0 : 0.0;
```

如果 x0 或 y0 任一为 NAN，则 b0 为 1.0；如果 y0 或 y1 任一为 NAN，则 b1 为 1.0。返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hltu2(sycl::half2 x, sycl::half2 y)
```

#### hne2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 != y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 != y1) ? 1.0 : 0.0;
```

返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hne2(sycl::half2 x, sycl::half2 y)
```

#### hneu2

说明：对于 sycl::half2 输入 x、y，各自包含两个半精度元素：x0、x1 和 y0、y1。

```cpp
sycl::half b0 = (x0 != y0) ? 1.0 : 0.0;
sycl::half b1 = (x1 != y1) ? 1.0 : 0.0;
```

如果 x0 或 y0 任一为 NAN，则 b0 为 1.0；如果 y0 或 y1 任一为 NAN，则 b1 为 1.0。返回 sycl::half2{b0, b1}。

调用接口：

```cpp
sycl::half2 hneu2(sycl::half2 x, sycl::half2 y)
```

## IMF Transcendental Math Functions（IMF 超越数学函数）

Intel 数学函数（Intel Math Functions，IMF）设备库是一组标准数学函数，用于在 SYCL 设备（GPU、CPU 和加速器）上执行。大多数 IMF 函数在计算输出和 IEEE754 特殊值处理方面符合 ISO C99、SYCL、OpenCL™ 和 IEEE754 标准。

函数接口可通过以下头文件获得：

```cpp
#include <sycl/ext/intel/math.hpp>
```

### Accuracy（精度）

所有 IMF 设备库函数提供以下精度级别：

- 默认（default）：默认精度，满足 OpenCL/SYCL/CUDA 要求中的最优者。
- ha：高精度（High accuracy，ULP 不大于 1.0）。
- la：低精度（Low accuracy，ULP 不大于 4.0）。
- ep：增强性能（Enhanced performance，其中约一半的尾数位（mantissa bits）是正确的）。

所有函数均提供默认精度实现。部分函数还包含额外的 ha、la 和 ep 精度变体，以便在特定使用场景中平衡精度与性能。

<!-- ==== PAGE 901 ==== -->

扩展精度版本可通过嵌套命名空间 ha、la 和 ep 获得。例如：

```cpp
float sycl::ext::intel::math::acos ( float x );     // default accuracy
float sycl::ext::intel::math::ha::acos ( float x ); // ha (High Accuracy)
float sycl::ext::intel::math::la::acos ( float x ); // la (Low Accuracy)
float sycl::ext::intel::math::ep::acos ( float x ); // ep (Enhanced Performance)
```

下表显示了数学函数的精度。精度以 ULP（units-in-the-last-place，末位单位）为单位，在常用且函数特定的工作区间上对均匀分布的随机输入值进行测量，并附加以下内容：

- 具有随机尾数和所有可能的指数（exponent）字段的值。
- 边界情况（次正规数（sub-normal）、最大正规数等）。
- IEEE754 特殊数（零、Inf(A)、NaN 等）。

| 函数 | fp64 (double)：默认 | fp64：ha | fp64：la | fp64：ep | fp32 (float)：默认 | fp32：ha | fp32：la | fp32：ep | fp16 (sylc::half)：默认 | fp16：ha | fp16：la | fp16：ep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| acos | 0.79 | 0.79 | 2.27 | 4.0E+07 | 3.0 | 0.78 | 3.0 | 525.0 | — | — | — | — |
| asin | 0.72 | 0.72 | 2.61 | 4.1E+07 | 3.73 | 0.69 | 3.73 | 535.0 | — | — | — | — |
| atan | 0.65 | 0.65 | 2.14 | 2.2E+07 | 0.87 | 0.87 | 3.05 | 2.2E+03 | — | — | — | — |
| atan2 | 0.76 | 0.76 | 2.31 | 2.2E+07 | 2.65 | 0.87 | 2.65 | 436 | — | — | — | — |
| acosh | 1.37 | 0.89 | 1.37 | 1.39 | 0.86 | 1.39 | 1.6E+03 | — | — | — | — | — |
| asinh | 1.6 | 0.62 | 1.6 | 1.58 | 0.68 | 1.58 | 1.6E+03 | — | — | — | — | — |
| atanh | 2.12 | 0.65 | 2.12 | 1.85 | 0.56 | 1.85 | 1.5E+03 | — | — | — | — | — |
| ceil | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| cbrt | 0.73 | 0.79 | — | — | — | — | — | — | — | — | — | — |
| copysign | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| cdfnorm*** | 1.0 | 1.12 | — | — | — | — | — | — | — | — | — | — |
| cdfnorminv*** | 2.0 | 3.46 | — | — | — | — | — | — | — | — | — | — |
| cos | 0.85 | 0.85 | 3.23 | 6.1E+07 | 1.79 | 0.64 | 1.79 | 2.5E+03 | 1.43 | — | — | — |
| cosh | 0.75 | 0.75 | 1.42 | 1.99 | 0.56 | 1.99 | 380.0 | — | — | — | — | — |
| cospi | 1.0 | 1.78 | — | — | — | — | — | — | — | — | — | — |
| erf | 0.82 | 0.82 | 2.07 | 7.03 | 0.90 | 0.90 | 2.16 | 6.33 | — | — | — | — |
| erfc | 2.92 | 0.75 | 2.92 | 2.72 | 0.76 | 2.72 | — | — | — | — | — | — |
| erfcinv | 1.0 | 3.15 | — | — | — | — | — | — | — | — | — | — |
| erfcx | 2.0 | 2.34 | — | — | — | — | — | — | — | — | — | — |
| erfinv | 1.41 | 1.0 | — | — | — | — | — | — | — | — | — | — |

<!-- ==== PAGE 902 ==== -->

| 函数 | fp64 (double)：默认 | fp64：ha | fp64：la | fp64：ep | fp32 (float)：默认 | fp32：ha | fp32：la | fp32：ep | fp16 (sylc::half)：默认 | fp16：ha | fp16：la | fp16：ep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp10 | 1.0 | 0.51 | 1.00 | 2.8E+07 | 0.93 | 0.93 | — | — | — | — | — | — |
| exp2 | 0.71 | 0.71 | 1.07 | 6.0E+04 | 0.68 | 0.68 | 1.66 | — | — | — | — | — |
| exp | 0.92 | 0.92 | 1.25 | 1.7E+07 | 0.82 | 0.82 | 1.61 | 0.83 | 1.61 | — | — | — |
| expm1 | 0.75 | 0.75 | 1.76 | 1.1E+07 | 0.74 | 0.74 | 1.69 | 328.0 | — | — | — | — |
| fdim | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| floor | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| fmod | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| frexp | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| hypot | 1.12 | 0.85 | 1.12 | 0.96 | 0.5 | 0.96 | — | — | — | — | — | — |
| cyl_bessel_i0 | 1.36 | 5.21 | — | — | — | — | — | — | — | — | — | — |
| cyl_bessel_i1 | 2.77 | 5.69 | — | — | — | — | — | — | — | — | — | — |
| j0 | 3.81 | 2.78 | — | — | — | — | — | — | — | — | — | — |
| j1 | 3.01 | 2.38 | — | — | — | — | — | — | — | — | — | — |
| jn | 2.7E+03 | 8.0E+01 | — | — | — | — | — | — | — | — | — | — |
| lgamma | 3.52 | 2.99 | — | — | — | — | — | — | — | — | — | — |
| ilogb | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| isfinite | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| isinf | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| isnan | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| ldexp | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| llrint | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| llround | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| log | 0.5 | 0.5 | 1.35 | 4.0E+07 | 0.94 | 0.94 | 1.14 | 1.5E+03 | 0.59 | — | — | — |
| log10 | 0.5 | 0.5 | 1.9 | 1.58 | 0.72 | 1.58 | 989.0 | 0.58 | — | — | — | — |
| log1p | 0.77 | 0.77 | 1.6 | 0.55 | 0.55 | 1.73 | 1.6E+03 | — | — | — | — | — |
| log2 | 0.5 | 0.5 | 1.58 | 0.71 | 0.71 | 1.93 | 889.0 | 0.6 | — | — | — | — |
| logb | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| lrint | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| lround | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| modf | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |

<!-- ==== PAGE 903 ==== -->

| 函数 | fp64 (double)：默认 | fp64：ha | fp64：la | fp64：ep | fp32 (float)：默认 | fp32：ha | fp32：la | fp32：ep | fp16 (sylc::half)：默认 | fp16：ha | fp16：la | fp16：ep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nan | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| nearbyint | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| nextafter | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| norm | 1.31 | 1.46 | — | — | — | — | — | — | — | — | — | — |
| norm3d | 0.5 | 1.04 | — | — | — | — | — | — | — | — | — | — |
| norm4d | 0.5 | 1.09 | — | — | — | — | — | — | — | — | — | — |
| pow | 0.98 | 0.85 | 0.98 | 1.05 | 0.78 | 1.05 | 1.8E+03 | — | — | — | — | — |
| powi | 1.48 | 18.4 | — | — | — | — | — | — | — | — | — | — |
| rcbrt | 0.53 | 0.85 | — | — | — | — | — | — | — | — | — | — |
| remainder | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| remquo | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| rhypot | 0.75 | 1.36 | — | — | — | — | — | — | — | — | — | — |
| rint | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| rnorm | 2.2 | 1.66 | — | — | — | — | — | — | — | — | — | — |
| rnorm3d | 0.74 | 1.24 | — | — | — | — | — | — | — | — | — | — |
| rnorm4d | 0.75 | 1.26 | — | — | — | — | — | — | — | — | — | — |
| round | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| saturate | 0.0 | — | — | — | — | — | — | — | — | — | — | — |
| scalbn | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| signbit | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| sin | 0.85 | 0.85 | 3.15 | 6.1E+07 | 1.96 | 0.65 | 1.96 | 2.5E+03 | 1.88 | — | — | — |
| sincos | 1.49 | 0.85 | 1.49 | 2.8E+07 | 2.38 | 0.86 | 2.38 | — | — | — | — | — |
| sincospi | 2.0 | 1.78 | — | — | — | — | — | — | — | — | — | — |
| sinh | 1.74 | 0.79 | 1.74 | 1.34 | 0.68 | 1.34 | 1.1E+03 | — | — | — | — | — |
| sinpi | 1.0 | 1.78 | — | — | — | — | — | — | — | — | — | — |
| tan | 0.52 | 0.52 | 3.01 | 5.2E+07 | 3.88 | 0.76 | 3.88 | — | — | — | — | — |

<!-- ==== PAGE 904 ==== -->

| 函数 | fp64 (double)：默认 | fp64：ha | fp64：la | fp64：ep | fp32 (float)：默认 | fp32：ha | fp32：la | fp32：ep | fp16 (sylc::half)：默认 | fp16：ha | fp16：la | fp16：ep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tanh | 0.65 | 0.65 | 2.11 | 0.57 | 0.57 | 1.36 | 1.5E+03 | — | — | — | — | — |
| tgamma | 9.06 | 3.01 | — | — | — | — | — | — | — | — | — | — |
| trunc | 0.0 | 0.0 | — | — | — | — | — | — | — | — | — | — |
| y0 | 5.47 | 3.2 | — | — | — | — | — | — | — | — | — | — |
| y1 | 3.64 | 4.86 | — | — | — | — | — | — | — | — | — | — |
| yn | 2.0E+03 | 145.0 | — | — | — | — | — | — | — | — | — | — |

注意：

- 内联函数 inv、sqrt 和 rsqrt 的精度由 OpenCL™/SYCL 标准定义，并可能受 -f[no-]fast-math 编译器开关影响。
- 所获得的 ULP 范围是通过对大量数据点进行随机采样得到的。对于特定的参数值，实际 ULP 值可能更高。
- cdfnorm 和 cdfnorminv 具有 CUDA 专用别名 normcdf 和 normcdfinv，它们映射到相同的计算内核。

另请参阅

- IMF Math Function List
- IMF Device Library Usage Example

### IMF Device Library Usage Example（IMF 设备库使用示例）

Intel 数学函数（IMF）设备库幂函数调用示例：

```cpp
#include <sycl/ext/intel/math.hpp>
...
sycl::queue{}.submit([&](sycl::handler& h) {
    sycl::accessor out{a, h};
    h.parallel_for(r, [=](sycl::item<1> idx) {
      out[idx] = sycl::ext::intel::math::pow(x, y);
    });
  });
```

pow.cpp 示例提示您输入两个数，然后使用 SYCL 并行计算执行幂计算。

pow.cpp 示例：

```cpp
/* file: pow.cpp */
/*******************************************************************************
 * Copyright 2024 Intel Corporation.
 *
 * This software and the related documents are Intel copyrighted  materials, and
 * your use of  them is  governed by the  express license  under which  they
 *were provided to you (License).  Unless the License provides otherwise, you
 *may not use, modify, copy, publish, distribute,  disclose or transmit this
 *software or the related documents without Intel's prior written permission.
 *
 * This software and the related documents  are provided as  is,  with no
 *express or implied  warranties,  other  than those  that are  expressly stated
 *in the License.
 *******************************************************************************/
<!-- ==== PAGE 905 ==== -->

#include <iostream>
#include <sycl/ext/intel/math.hpp>
#include <sycl/sycl.hpp>
/**
 * Number of inputs
 */
constexpr int num = 1;
/**
 * @brief Entry point of the program.
 *
 * This function calculates the power of two numbers using the SYCL framework.
 * It prompts user to enter two numbers, and then performs the power calculation
 * using SYCL parallel computing. The calculated results are printed to the console.
 * The expected result is also printed for comparison.
 *
 * @return 0 indicating successful execution of the program.
 */
int main() {
  float x, y;
  auto r = sycl::range{num};
  sycl::buffer<float> a{r};
  std::cout << "Enter x and y: ";
  std::cin >> x >> y;
  sycl::queue{}.submit([&](sycl::handler& h) {
    sycl::accessor out{a, h};
    h.parallel_for(r, [=](sycl::item<1> idx) {
      out[idx] = sycl::ext::intel::math::pow(x, y);
    });
  });
  sycl::host_accessor result{a};
  for (int i = 0; i < num; ++i) {
    std::cout << "Computed pow(" << x << ", " << y << ") = " << result[i]
              << "\n";
  }
  std::cout << "Expected pow(" << x << ", " << y << ") = " << std::pow(x, y)
            << "\n";
  return 0;
}
```

<!-- ==== PAGE 906 ==== -->

计算结果显示在您的控制台中。预期参考结果也会一并打印以便比较。使用 makefile，在已配置 SYCL 编译器的环境中编译并运行该简单测试：

```
make exe
make run
make clean
```

makefile 示例：

```makefile
# file: makefile
# ==============================================================================
# Copyright  (C) 2024 Intel Corporation.
#
# The information and source code contained herein is the exclusive property
# of Intel Corporation and may not be disclosed, examined, or
# reproduced in whole or in part without explicit written authorization from
# the Company.
# ==============================================================================
default: all
exe:     pow.exe
all:     run
SHELL := /bin/bash
    
pow.exe: pow.cpp
    icx -fsycl ./pow.cpp -o ./pow.exe
run: pow.exe
    ./pow.exe
clean:
    @rm -f ./pow.exe
```

### IMF Device Library Function List（IMF 设备库函数列表）

IMF 设备库函数按函数类型列出如下。

| 函数类型 | 名称 |
| --- | --- |
| 三角函数（Trigonometric Functions） | acos、asin、atan、atan2、cos、cospi、sin、sincos、sincospi、sinpi、tan |
| 双曲函数（Hyperbolic Functions） | acosh、asinh、atanh、cosh、sinh、tanh |

<!-- ==== PAGE 907 ==== -->

| 函数类型 | 名称 |
| --- | --- |
| 指数函数（Exponential Functions） | exp、exp10、exp2、expm1 |
| 对数函数（Logarithmic Functions） | ilogb、log、log10、log1p、log2、logb |
| 幂函数（Power Functions） | cbrt、hypot、inv、norm、norm3d、norm4d、pow、powi、rcbrt、rhypot、rnorm、rnorm3d、rnorm4d、rsqrt、sqrt |
| 特殊函数（Special Functions） | cdfnorm、cdfnorminv、cyl_bessel_i0、cyl_bessel_i1、erf、erfc、erfcinv、erfcx、erfinv、j0、j1、jn、lgamma、tgamma、y0、y1、yn |
| 舍入函数（Rounding Functions） | ceil、floor、llrint、llround、lrint、lround、nearbyint |

<!-- ==== PAGE 908 ==== -->

| 函数类型 | 名称 |
| --- | --- |
| （续）舍入函数 | rint、round、trunc |
| 杂项函数（Miscellaneous Functions） | copysign、fdim、fmod、frexp、isfinite、isinf、isnan、ldexp、modf、nan、nextafter、remainder、remquo、saturate、scalbn、signbit |

## IMF Device Library Trigonometric Functions（IMF 设备库三角函数）

IMF 设备库支持以下三角函数和反三角函数：

#### acos

说明：acos(x) 函数返回 x 的反余弦（inverse cosine）主值，范围在 [0, π] 弧度内，x 位于区间 [-1, 1] 内。

特殊值：

| 参数 x | 结果 acos(x) |
| --- | --- |
| -1 | +π |
| +/-0 | +π/2 |
| +1 | +0 |
| \|x\| > 1 | QNAN |
| +/-∞ | QNAN |

常用恒等式：

- acos(x) = asin( sqrt(1 - x^2) )，0 <= x <= 1
- acos(x) = atan( sqrt(1 - x^2) / x )

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::acos ( float x );
double      sycl::ext::intel::math::acos ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::acos ( float x );
double      sycl::ext::intel::math::ha::acos ( double x );
```

<!-- ==== PAGE 909 ==== -->

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::acos ( float x );
double      sycl::ext::intel::math::la::acos ( double x );
```

- 增强性能（EP）：

```cpp
float       sycl::ext::intel::math::ep::acos ( float x );
double      sycl::ext::intel::math::ep::acos ( double x );
```

#### asin

说明：asin(x) 函数返回 x 的反正弦（inverse sine）主值，范围在 [-π/2, +π/2] 弧度内，x 位于区间 [-1, 1] 内。

特殊值：

| 参数 x | 结果 asin(x) |
| --- | --- |
| -1 | -π/2 |
| +/-0 | +/-0 |
| +1 | +π/2 |
| \|x\| > 1 | QNAN |
| +/-∞ | QNAN |

常用恒等式：

- asin(x) = 0.5 · acos( 1 - 2·x^2 )，0 <= x <= 1
- asin(x) = atan( x / sqrt(1 - x^2) )

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::asin ( float x );
double      sycl::ext::intel::math::asin ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::asin ( float x );
double      sycl::ext::intel::math::ha::asin ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::asin ( float x );
double      sycl::ext::intel::math::la::asin ( double x );
```

- 增强性能（EP）：

```cpp
float       sycl::ext::intel::math::ep::asin ( float x );
double      sycl::ext::intel::math::ep::asin ( double x );
```

#### atan

说明：atan(x) 返回 x 的反正切（inverse tangent）主值，范围在 [-π/2, +π/2] 弧度内。

特殊值：

| 参数 x | 结果 atan(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-∞ | +/-π/2 |

<!-- ==== PAGE 910 ==== -->

常用恒等式：

- atan(x) = asin( x / sqrt(1 + x^2) )
- atan(x) = acos(sqrt (1 / (1 + x^2))) ，x >= 0

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::atan ( float x );
double      sycl::ext::intel::math::atan ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::atan ( float x );
double      sycl::ext::intel::math::ha::atan ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::atan ( float x );
double      sycl::ext::intel::math::la::atan ( double x );
```

- 增强性能（EP）：

```cpp
float       sycl::ext::intel::math::ep::atan ( float x );
double      sycl::ext::intel::math::ep::atan ( double x );
```

#### atan2

说明：atan2(y, x) 返回 y/x 的反正切主值，范围在 [-π, +π] 弧度内。

特殊值：

| 参数 y | 参数 x | 结果 atan2(y,x) |
| --- | --- | --- |
| -∞ | -∞ | -3*π/2 |
| -∞ | x < +0 | -π/2 |
| -∞ | -0 | -π/2 |
| -∞ | +0 | -π/2 |
| -∞ | x > +0 | -π/2 |
| -∞ | +∞ | -π/4 |
| y < +0 | -∞ | -π |
| y < +0 | -0 | -π/2 |
| y < +0 | +0 | -π/2 |
| y < +0 | +∞ | -0 |
| -0 | -∞ | -π |
| -0 | x < +0 | -π |
| -0 | -0 | -π |
| -0 | +0 | -0 |
| -0 | x > +0 | -0 |
| -0 | +∞ | -0 |
| +0 | -∞ | +π |
| +0 | x < +0 | +π |
| +0 | -0 | +π |
| +0 | +0 | +0 |
| +0 | x > +0 | +0 |
| +0 | +∞ | +0 |
| y > +0 | -∞ | +π |

<!-- ==== PAGE 911 ==== -->

| 参数 y | 参数 x | 结果 atan2(y,x) |
| --- | --- | --- |
| y > +0 | -0 | +π/2 |
| y > +0 | +0 | +π/2 |
| y > +0 | +∞ | +0 |
| +∞ | -∞ | +3*π/4 |
| +∞ | x < +0 | +π/2 |
| +∞ | -0 | +π/2 |
| +∞ | +0 | +π/2 |
| +∞ | x > +0 | +π/2 |
| +∞ | +∞ | +π/4 |
| any y | S/QNAN | QNAN |
| S/QNAN | any x | QNAN |

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::atan2 ( float y, float x );
double      sycl::ext::intel::math::atan2 ( double y, double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::atan2 ( float y, float x );
double      sycl::ext::intel::math::ha::atan2 ( double y, double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::ep::atan2 ( float y, float x );
double      sycl::ext::intel::math::ep::atan2 ( double y, double x );
```

- 增强性能（EP）：

```cpp
float       sycl::ext::intel::math::ep::atan2 ( float y, float x );
double      sycl::ext::intel::math::ep::atan2 ( double y, double x );
```

#### cos

说明：cos(x) 函数返回 x 的余弦值，x 以弧度为单位。

特殊值：

| 参数 x | 结果 cos(x) |
| --- | --- |
| +/-0 | +1 |
| +/-∞ | QNAN |

调用接口：

- 默认精度：

```cpp
sycl::half  sycl::ext::intel::math::cos ( sycl::half x );
float       sycl::ext::intel::math::cos ( float x );
double      sycl::ext::intel::math::cos ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::cos ( float x );
double      sycl::ext::intel::math::ha::cos ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::cos ( float x );
double      sycl::ext::intel::math::la::cos ( double x );
```

<!-- ==== PAGE 912 ==== -->

- 增强性能（EP）：

```cpp
float       sycl::ext::intel::math::ep::cos ( float x );
double      sycl::ext::intel::math::ep::cos ( double x );
```

#### cospi

说明：cospi(x) 函数返回 x 乘以 π 的余弦值：cos(x·π)。

特殊值：

| 参数 x | 结果 cospi(x) |
| --- | --- |
| +/-0 | +1 |
| n + 0.5 | +0 |
| +/-∞ | QNAN |

注意：n 为任意整数，且 n + 0.5 可表示。

常用恒等式：

- cospi(x) = cos(x·PI)

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::cospi ( float x );
double      sycl::ext::intel::math::cospi ( double x );
```

#### sin

说明：sin(x) 函数返回 x 的正弦值，x 以弧度为单位。

特殊值：

| 参数 x | 结果 sin(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-∞ | QNAN |

调用接口：

- 默认精度：

```cpp
sycl::half  sycl::ext::intel::math::sin ( sycl::half x );
float       sycl::ext::intel::math::sin ( float x );
double      sycl::ext::intel::math::sin ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::sin ( float x );
double      sycl::ext::intel::math::ha::sin ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::sin ( float x );
double      sycl::ext::intel::math::la::sin ( double x );
```

- 增强性能（EP）：

```cpp
float       sycl::ext::intel::math::ep::sin ( float x );
double      sycl::ext::intel::math::ep::sin ( double x );
```

<!-- ==== PAGE 913 ==== -->

#### sincos

说明：sincos(x, &s, &c) 函数返回 x 的正弦和余弦值，x 以弧度为单位：s=sin(x)，c=cos(x)。

特殊值：

| 参数 x | 结果 s=sin(x) | 结果 c=cos(x) |
| --- | --- | --- |
| +/-0 | +/-0 | +1 |
| +/-∞ | QNAN | QNAN |

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::sincos ( float x, float* s, float* c );
double      sycl::ext::intel::math::sincos ( double x, double* s, double* c );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::sincos ( float x );
double      sycl::ext::intel::math::ha::sincos ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::sincos ( float x );
double      sycl::ext::intel::math::la::sincos ( double x );
```

- 增强性能（EP）：

```cpp
double      sycl::ext::intel::math::ep::sincos ( double x );
```

#### sincospi

说明：sincospi(x, &s, &c) 函数返回 x 乘以 π 的正弦和余弦值：s=sin(x·π)，c=cos(x·π)。

特殊值：

| 参数 x | 结果 s=sinpi(x) | 结果 c=cospi(x) |
| --- | --- | --- |
| +/-0 | +/-0 | +1 |
| +/-n（n 为任意整数） | +/-0 | cospi(x) |
| n + 0.5（n 为任意整数，且 n + 0.5 可表示） | sinpi(x) | +0 |
| +/-∞ | QNAN | QNAN |

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::sincospi ( float x, float* s, float* c );
double      sycl::ext::intel::math::sincospi ( double x, double* s, double* c );
```

#### sinpi

说明：sinpi(x) 函数返回 x 乘以 π 的正弦值：sin(x·π)。

特殊值：

| 参数 x | 结果 sinpi(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-n* | +/-0 |
| +/-∞ | QNAN |

<!-- ==== PAGE 914 ==== -->

常用恒等式：

- sinpi(x) = sin(x·PI)

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::sinpi ( float x );
double      sycl::ext::intel::math::sinpi ( double x );
```

#### tan

说明：tan(x) 函数返回 x 的正切值，x 以弧度为单位。

特殊值：

| 参数 x | 结果 tan(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-∞ | QNAN |

常用恒等式：

- tan(x) = sin(x) / cos(x)

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::tan ( float x );
double      sycl::ext::intel::math::tan ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::tan ( float x );
double      sycl::ext::intel::math::ha::tan ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::tan ( float x );
double      sycl::ext::intel::math::la::tan ( double x );
```

- 增强性能（EP）：

```cpp
double      sycl::ext::intel::math::ep::tan ( double x );
```

## IMF Device Library Hyperbolic Functions（IMF 设备库双曲函数）

IMF 设备库支持以下双曲函数和反双曲函数：

#### acosh

说明：acosh(x) 函数返回 x 的反双曲余弦（inverse hyperbolic cosine）。

特殊值：

| 参数 x | 结果 acosh(x) |
| --- | --- |
| +1 | +0 |
| x < +1 | QNAN |
| -∞ | QNAN |
| +∞ | +∞ |

常用恒等式：

- acosh(x) = log( x + sqrt(x^2 - 1) )

调用接口：

<!-- ==== PAGE 915 ==== -->

- 默认精度：

```cpp
float       sycl::ext::intel::math::acosh ( float x );
double      sycl::ext::intel::math::acosh ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::acosh ( float x );
double      sycl::ext::intel::math::ha::acosh ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::acosh ( float x );
double      sycl::ext::intel::math::la::acosh ( double x );
```

- 增强性能：

```cpp
float       sycl::ext::intel::math::ep::acosh ( float x );
```

#### asinh

说明：asinh(x) 函数返回 x 的反双曲正弦（inverse hyperbolic sine）。

特殊值：

| 参数 x | 结果 asinh(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-∞ | +/-∞ |

常用恒等式：

- asinh(x) = log( x + sqrt(x^2 + 1) )

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::asinh ( float x );
double      sycl::ext::intel::math::asinh ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::asinh ( float x );
double      sycl::ext::intel::math::ha::asinh ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::asinh ( float x );
double      sycl::ext::intel::math::la::asinh ( double x );
```

- 增强性能：

```cpp
float       sycl::ext::intel::math::ep::asinh ( float x );
```

#### atanh

说明：atanh(x) 函数返回 x 的反双曲正切（inverse hyperbolic tangent）。

特殊值：

| 参数 x | 结果 atanh(x) |
| --- | --- |
| +/-1 | +/-∞ |
| \|x\| > 1 | QNAN |
| +/-∞ | QNAN |

常用恒等式：

- atanh(x) = 0.5 · log( (1 + x)/(1 - x) )

调用接口：

<!-- ==== PAGE 916 ==== -->

- 默认精度：

```cpp
float       sycl::ext::intel::math::atanh ( float x );
double      sycl::ext::intel::math::atanh ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::atanh ( float x );
double      sycl::ext::intel::math::ha::atanh ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::atanh ( float x );
double      sycl::ext::intel::math::la::atanh ( double x );
```

- 增强性能：

```cpp
float       sycl::ext::intel::math::ep::atanh ( float x );
```

#### cosh

说明：cosh(x) 函数返回 x 的双曲余弦（hyperbolic cosine）。

特殊值：

| 参数 x | 结果 cosh(x) |
| --- | --- |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| x < -OVFL | +∞ |
| +/-∞ | +∞ |

注意：OVFL 是溢出阈值，OVFL = log(MAX)+log(2)，其中 MAX 是给定精度下的最大浮点正规数。

常用恒等式：

- cosh(x) = ( exp(x) + exp(-x) ) / 2

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::cosh ( float x );
double      sycl::ext::intel::math::cosh ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::cosh ( float x );
double      sycl::ext::intel::math::ha::cosh ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::cosh ( float x );
double      sycl::ext::intel::math::la::cosh ( double x );
```

- 增强性能：

```cpp
float       sycl::ext::intel::math::ep::cosh ( float x );
```

#### sinh

说明：sinh(x) 函数返回 x 的双曲正弦（hyperbolic sine）。

特殊值：

| 参数 x | 结果 sinh(x) |
| --- | --- |
| +/-0 | +/-0 |

<!-- ==== PAGE 917 ==== -->

| 参数 x | 结果 sinh(x) |
| --- | --- |
| x > +OVFL | +∞ |
| x < -OVFL | -∞ |
| +/-∞ | +/-∞ |

注意：OVFL 是溢出阈值，OVFL = log(MAX)+log(2)，其中 MAX 是给定精度下的最大浮点正规数。

常用恒等式：

- sinh(x) = ( exp(x) - exp(-x) ) / 2

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::sinh ( float x );
double      sycl::ext::intel::math::sinh ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::sinh ( float x );
double      sycl::ext::intel::math::ha::sinh ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::sinh ( float x );
double      sycl::ext::intel::math::la::sinh ( double x );
```

- 增强性能：

```cpp
float       sycl::ext::intel::math::ep::sinh ( float x );
```

#### tanh

说明：tanh(x) 函数返回 x 的双曲正切（hyperbolic tangent）。

特殊值：

| 参数 x | 结果 tanh(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-∞ | +/-1 |

常用恒等式：

- tanh(x) = ( exp(x) - exp(-x) ) / ( exp(x) + exp(-x) )

调用接口：

- 默认精度：

```cpp
float       sycl::ext::intel::math::tanh ( float x );
double      sycl::ext::intel::math::tanh ( double x );
```

- 高精度（HA）：

```cpp
float       sycl::ext::intel::math::ha::tanh ( float x );
double      sycl::ext::intel::math::ha::tanh ( double x );
```

- 低精度（LA）：

```cpp
float       sycl::ext::intel::math::la::tanh ( float x );
double      sycl::ext::intel::math::la::tanh ( double x );
```

- 增强性能：

```cpp
float       sycl::ext::intel::math::ep::tanh ( float x );
```
<!-- ==== PAGE 918 ==== -->


## IMF 设备库指数函数

IMF 设备库支持以下指数函数：

**exp**

说明：exp(x) 函数返回以 e（欧拉数，约等于 2.7182818）为底、x 为指数的幂：e^x。

特殊值：

| 参数 x | 结果 exp(x) |
| --- | --- |
| -∞ | +0 |
| x < -OVFL | +0 |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为溢出/下溢阈值。OVFL = log(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

exp(x) = 2 · tanh( x/2 )/(1 - tanh( x/2 )) + 1

exp(x) = cosh(x) + sinh(x)

exp(x) = exp2( log2(e)·x )>

exp(x) = exp10( log10(e)·x )>

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::exp ( sycl::half x );
float       sycl::ext::intel::math::exp ( float x );
double      sycl::ext::intel::math::exp ( double x );
```
- **高精度（HA）：**
```c
sycl::half  sycl::ext::intel::math::ha::exp ( sycl::half x );
float       sycl::ext::intel::math::ha::exp ( float x );
double      sycl::ext::intel::math::ha::exp ( double x );
```
- **低精度（LA）：**
```c
sycl::half  sycl::ext::intel::math::la::exp ( sycl::half x );
double      sycl::ext::intel::math::la::exp ( double x );
```
- **增强性能：**
```c
sycl::half  sycl::ext::intel::math::ep::exp ( sycl::half x );
double      sycl::ext::intel::math::ep::exp ( double x );
```

**exp10**

说明：exp10(x) 函数返回以 10 为底、x 为指数的幂：10^x。

特殊值：

| 参数 x | 结果 exp10(x) |
| --- | --- |
| -∞ | +0 |
| x < -OVFL | +0 |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

<!-- ==== PAGE 919 ==== -->


注意：OVFL 为溢出/下溢阈值。OVFL = log10(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

exp10(x) = exp( log(10)·x )

exp10(x) = exp2( log2(10)·x )

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::exp10 ( float x );
double      sycl::ext::intel::math::exp10 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::exp10 ( float x );
double      sycl::ext::intel::math::ha::exp10 ( double x );
```
- **低精度（LA）：**
```c
double      sycl::ext::intel::math::la::exp10 ( double x );
```
- **增强性能：**
```c
double      sycl::ext::intel::math::ep::exp10 ( double x );
```

**exp2**

说明：exp2(x) 函数返回以 2 为底、x 为指数的幂：2^x。

特殊值：

| 参数 x | 结果 exp2(x) |
| --- | --- |
| -∞ | +0 |
| x < -OVFL | +0 |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为溢出/下溢阈值。OVFL = log2(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

exp2(x) = exp( log(2)·x )

exp2(x) = exp10( log10(2)·x )

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::exp2 ( sycl::half x );
float       sycl::ext::intel::math::exp2 ( float x );
double      sycl::ext::intel::math::exp2 ( double x );
```

<!-- ==== PAGE 920 ==== -->


- **高精度（HA）：**

```c
float       sycl::ext::intel::math::ha::exp2 ( float x );
double      sycl::ext::intel::math::ha::exp2 ( double x );
```
- **低精度（LA）：**
```c
double      sycl::ext::intel::math::la::exp2 ( double x );
```
- **增强性能：**
```c
double      sycl::ext::intel::math::ep::exp2 ( double x );
```

**expm1**

说明：expm1(x) 函数返回以 e（欧拉数，约等于 2.7182818）为底、x 为指数再减 1 的幂：e^x-1。

expm1(x) 的值在小 x 情况下比 exp(x)-1.0 更精确，并且不会产生下溢。该函数在金融计算中特别有用，例如小额日利率场景，其中 (1+x)^n-1 可通过 expm1( n·log1p(x) ) 计算。

特殊值：

| 参数 x | 结果 expm1(x) |
| --- | --- |
| -∞ | -1 |
| +/-0 | +0 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为上溢阈值。OVFL = log(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

expm1(x) = exp(x) - 1

expm1(x) = 2 · tanh( x/2 )/(1 - tanh( x/2 ))

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::expm1 ( float x );
double      sycl::ext::intel::math::expm1 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::expm1 ( float x );
double      sycl::ext::intel::math::ha::expm1 ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::expm1 ( float x );
double      sycl::ext::intel::math::la::expm1 ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::expm1 ( float x );
double      sycl::ext::intel::math::ep::expm1 ( double x );
```

## IMF 设备库对数函数

IMF 设备库支持以下对数函数：

<!-- ==== PAGE 921 ==== -->


**ilogb**

说明：ilogb(x) 函数以有符号整数值的形式返回 x 的以 2 为底的无偏指数。

特殊值：

| 参数 x | 结果 ilogb(x) |
| --- | --- |
| +/-0 | INT_MIN |
| +/-∞ | INT_MAX |
| S/QNAN | INT_MIN |

注意：INT_MIN 和 INT_MAX 分别为有符号整数的最小值和最大值。

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::ilogb ( float x );
int       sycl::ext::intel::math::ilogb ( double x );
```

**log**

说明：log(x) 函数返回 x 的自然对数。

特殊值：

| 参数 x | 结果 log(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +∞ |

有用的恒等式：

log(x) = log2(x) / log2(e)

log(x) = log10(x) / log10(e)

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::log ( sycl::half x );
float       sycl::ext::intel::math::log ( float x );
double      sycl::ext::intel::math::log ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log ( float x );
double      sycl::ext::intel::math::ha::log ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log ( float x );
double      sycl::ext::intel::math::la::log ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log ( float x );
double      sycl::ext::intel::math::ep::log ( double x );
```

**log10**

说明：log10(x) 函数返回 x 的以 10 为底的对数。

<!-- ==== PAGE 922 ==== -->


特殊值：

| 参数 x | 结果 log10(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +∞ |

有用的恒等式：

log10(x) = log2(x) / log2(10)

log10(x) = log(x) / log(10)

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::log10 ( sycl::half x );
float       sycl::ext::intel::math::log10 ( float x );
double      sycl::ext::intel::math::log10 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log10 ( float x );
double      sycl::ext::intel::math::ha::log10 ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log10 ( float x );
double      sycl::ext::intel::math::la::log10 ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log10 ( float x );
```

**log1p**

说明：log1p(x) 函数返回 x+1 的自然对数：log(x + 1)。

如果 x 接近零，当 (x + 1) 的结果在目标浮点精度下可能被舍入为 1 时，该函数比表达式 log(x + 1) 更精确。log1p(x) 函数在金融计算中特别有用，例如小额日利率场景，其中 (1+x)^n-1 可通过 expm1( n·log1p(x) ) 计算。

特殊值：

| 参数 x | 结果 log1p(x) |
| --- | --- |
| -∞ | QNAN |
| x < -1 | QNAN |
| -1 | -∞ |
| +/-0 | +/-0 |
| +∞ | +∞ |

有用的恒等式：

log1p(x) = log(x+1)，但 |x| 接近零时除外

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::log1p ( float x );
double      sycl::ext::intel::math::log1p ( double x );
```

<!-- ==== PAGE 923 ==== -->


- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log1p ( float x );
double      sycl::ext::intel::math::ha::log1p ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log1p ( float x );
double      sycl::ext::intel::math::la::log1p ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log1p ( float x );
```

**log2**

说明：log2(x) 函数返回 x 的以 2 为底的对数。

特殊值：

| 参数 x | 结果 log2(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +∞ |

有用的恒等式：

log2(x) = log10(x) / log10(2)

log2(x) = log(x) / log(2)

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::log2 ( sycl::half x );
float       sycl::ext::intel::math::log2 ( float x );
double      sycl::ext::intel::math::log2 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log2 ( float x );
double      sycl::ext::intel::math::ha::log2 ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log2 ( float x );
double      sycl::ext::intel::math::la::log2 ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log2 ( float x );
```

**logb**

说明：logb(x) 函数以浮点值的形式返回 x 的无偏、与基数无关的有符号指数。

特殊值：

| 参数 x | 结果 logb(x) |
| --- | --- |
| -∞ | +∞ |
| +/-0 | -∞ |
| +∞ | +∞ |

<!-- ==== PAGE 924 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::logb ( float x );
double      sycl::ext::intel::math::logb ( double x );
```

## IMF 设备库幂函数

IMF 设备库支持以下幂函数和逆幂函数：

**cbrt**

说明：cbrt(x) 内联函数返回 x 的立方根：x^(1/3)。

该函数不等价于 pow(x, 1.0/3.0)，因为有理数 1/3 不等于浮点数 1.0/3.0。cbrt(x) 通常比 pow(x, 1.0/3.0) 给出的结果更精确。

特殊值：

| 参数 x | 结果 cbrt(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| +/-0 | +/-0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cbrt ( float x );
double      sycl::ext::intel::math::cbrt ( double x );
```

**hypot**

说明：hypot(y, x) 返回两个元素平方和的平方根：sqrt( x^2 + y^2 )。

该函数计算两条边长度分别为 x 和 y 的直角三角形斜边的长度，且不会产生不当的溢出或下溢。

特殊值：

| 参数 x | 参数 y | 结果 hypot(x,y) |
| --- | --- | --- |
| +/-0 | +/-0 | +0 |
| +/-∞ | 任意 y | +∞ |
| 任意 x | +/-∞ | +∞ |

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::hypot ( float x, float y );
double      sycl::ext::intel::math::hypot ( double x, double y );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::hypot ( float x, float y );
double      sycl::ext::intel::math::ha::hypot ( double x, double y );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::hypot ( float x, float y );
double      sycl::ext::intel::math::la::hypot ( double x, double y );
```

**inv**

说明：inv(x) 内联函数返回 x 的倒数：1/x。

<!-- ==== PAGE 925 ==== -->


特殊值：

| 参数 x | 结果 inv(x) |
| --- | --- |
| +/-0 | +/-∞ |
| +/-∞ | +/-0 |

注意：内联函数 inv 的特殊值处理规则可能受 -f[no-]fast-math 编译器开关的影响。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::inv ( float x );
double      sycl::ext::intel::math::inv ( double x );
```

**norm**

说明：norm(dim, x) 函数返回任意数量坐标平方和的平方根：sqrt( x[0]^2 + x[1]^2 + ... + x[dim-1]^2 )。

该函数计算 dim 维向量的长度，其维度作为参数传入，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x[i] | 结果 norm(dim, x) |
| --- | --- |
| +/-∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::norm ( int dim, float* x );
double      sycl::ext::intel::math::norm ( int dim, double* x );
```

**norm3d**

说明：norm3d(x, y, z) 函数返回三个坐标平方和的平方根：sqrt( x^2 + y^2 + z^2 )。

该函数计算 3 维向量的长度，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x,y,z | 结果 norm3d(x,y,z) |
| --- | --- |
| +/-∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::norm3d ( float x, float y, float z );
double      sycl::ext::intel::math::norm3d ( double x, double y, double z );
```

**norm4d**

说明：norm4d(w, x, y, z) 函数返回四个坐标平方和的平方根：sqrt( x^2 + x^2 + y^2 + z^2 )。

该函数计算 4 维向量的长度，且不会产生不当的溢出或下溢。

<!-- ==== PAGE 926 ==== -->


特殊值：

| 任意 w,x,y,z | 结果 norm4d(w,x,y,z) |
| --- | --- |
| +/-∞ | +∞ |

| +/-∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::norm4d ( float w, float x, float y, float z );
double      sycl::ext::intel::math::norm4d ( double w, double x, double y, double z );
```

**pow**

说明：pow(x, y) 返回 x 的 y 次幂：x^y。

特殊值：

| 参数 x | 参数 y | 结果 pow(x,y) |
| --- | --- | --- |
| -∞ | +∞ | +∞ |
| -∞ | -∞ | +0 |
| -∞ | 负奇数 | -0 |
| -∞ | 负偶数 | +0 |
| -∞ | 负非整数 | +0 |
| -∞ | 正奇数 | -∞ |
| -∞ | 正偶数 | +∞ |
| -∞ | 正非整数 | +∞ |
| -∞ | +/-0 | +1 |
| -1 | +/-∞ | +1 |
| x < +0 | 非整数 | QNAN |
| -0 | 负非整数 | +∞ |
| +/-0 | 负奇数 | +/-∞ |
| +/-0 | 负偶数 | +∞ |
| +/-0 | 正偶数 | +0 |
| +/-0 | 正非整数 | +0 |
| +/-0 | +∞ | +0 |
| +/-0 | 正奇数 | +/-0 |
| +/-0 | -∞ | +∞ |
| +/-0 | -0 | +1 |
| +/-0 | +0 | +1 |
| \|x\| < 1 | -∞ | +∞ |
| \|x\| < 1 | +∞ | +0 |
| +1 | 任意 y | +1 |
| +1 | +/-0 | +1 |
| +1 | +/-∞ | +1 |
| +1 | S/QNAN | +1 |
| \|x\| > 1 | -∞ | +0 |
| \|x\| > 1 | +∞ | +∞ |
| +∞ | +/-0 | +1 |
| +∞ | y < +0 | +0 |
| +∞ | y > +0 | +∞ |
| +∞ | -∞ | +0 |
| +∞ | +∞ | +∞ |

<!-- ==== PAGE 927 ==== -->


有用的恒等式：

pow(x, y) = exp( y·log(x) )，该式在低精度下使用，且特殊值处理可能不完全合规。

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::pow ( float x, float y );
double      sycl::ext::intel::math::pow ( double x, double y );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::pow ( float x, float y );
double      sycl::ext::intel::math::ha::pow ( double x, double y );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::pow ( float x, float y );
double      sycl::ext::intel::math::la::pow ( double x, double y );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::pow ( float x, float y );
```

**powi**

说明：powi(y, n) 返回 x 的 n 次整数幂：x^n。

特殊值：

| 参数 x | 参数 n | 结果 powi(x,n) |
| --- | --- | --- |
| -∞ | 负奇数 | -0 |
| -∞ | 负偶数 | +0 |
| -∞ | 正奇数 | -∞ |
| -∞ | 正偶数 | +∞ |
| -∞ | 0 | +1 |
| +/-0 | 负奇数 | +/-∞ |
| +/-0 | 负偶数 | +∞ |
| +/-0 | 正偶数 | +0 |
| +/-0 | 正奇数 | +/-0 |
| +/-0 | 0 | +1 |
| +1 | 任意 n | +1 |
| +1 | 0 | +1 |
| +∞ | 0 | +1 |
| +∞ | n < 0 | +0 |
| +∞ | n > 0 | +∞ |
| 任意 x | 0 | +1 |
| S/QNAN | 0 | +1 |

<!-- ==== PAGE 928 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::powi ( float x, int n );
double      sycl::ext::intel::math::powi ( double x, int n );
```

**rcbrt**

说明：rcbrt(x) 内联函数返回 x 的立方根倒数：x^(-1/3)。

该函数不等价于 pow(x, -1.0/3.0)，因为有理数 -1/3 不等于浮点数 -1.0/3.0。rcbrt(x) 通常比 pow(x, -1.0/3.0) 给出的结果更精确。

特殊值：

| 参数 x | 结果 rcbrt(x) |
| --- | --- |
| +/-0 | +/-∞ |
| +/-∞ | +/-0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rcbrt ( float x );
double      sycl::ext::intel::math::rcbrt ( double x );
```

**rhypot**

说明：rhypot(y, x) 返回两个元素平方和之和的平方根倒数：1 / sqrt( x^2 + y^2 )。

该函数计算两条边长度分别为 x 和 y 的直角三角形斜边长度的倒数，即 1.0 除以斜边长度，且不会产生不当的溢出或下溢。

特殊值：

| 参数 x | 参数 y | 结果 rhypot(x,y) |
| --- | --- | --- |
| +/-0 | +/-0 | +∞ |
| +/-∞ | 任意 y | +0 |
| 任意 x | +/-∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rhypot ( float x, float y );
double      sycl::ext::intel::math::rhypot ( double x, double y );
```

**rnorm**

说明：rnorm(dim, x) 函数返回任意数量坐标平方和之和的平方根倒数：1 / sqrt( x[0]^2 + x[1]^2 + ... + x[dim-1]^2 )。

该函数计算 dim 维向量长度的倒数，其维度作为参数传入，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x[i] | 结果 rnorm(dim, x) |
| --- | --- |
| +/-∞ | +0 |

<!-- ==== PAGE 929 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rnorm ( int dim, float* x );
double      sycl::ext::intel::math::rnorm ( int dim, double* x );
```

**rnorm3d**

说明：rnorm3d(x, y, z) 函数返回三个坐标平方和之和的平方根倒数：1 / sqrt( x^2 + y^2 + z^2 )。

该函数计算 3 维向量长度的倒数，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x,y,z | 结果 rnorm3d(x,y,z) |
| --- | --- |
| +/-∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rnorm3d ( float x, float y, float z );
double      sycl::ext::intel::math::rnorm3d ( double x, double y, double z );
```

**rnorm4d**

说明：rnorm4d(w, x, y, z) 函数返回四个坐标平方和之和的平方根倒数：1 / sqrt( w^2 + x^2 + y^2 + z^2 )。

该函数计算 4 维向量长度的倒数，且不会产生不当的溢出或下溢。

特殊值：

| 任意 w,x,y,z | 结果 rnorm4d(w,x,y,z) |
| --- | --- |
| +/-∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rnorm4d ( float w, float x, float y, float z );
double      sycl::ext::intel::math::rnorm4d ( double w, double x, double y, double z );
```

**rsqrt**

说明：rsqrt(x) 内联函数返回 x 的平方根倒数：x^(-1/2)。

特殊值：

| 参数 x | 结果 rsqrt(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | +/-∞ |
| +∞ | +0 |

注意：内联函数 rsqrt 的特殊值处理规则可能受 -f[no-]fast-math 编译器开关的影响。

<!-- ==== PAGE 930 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rsqrt ( float x );
double      sycl::ext::intel::math::rsqrt ( double x );
```

**sqrt**

说明：sqrt(x) 内联函数返回 x 的平方根：x^(1/2)。

特殊值：

| 参数 x | 结果 sqrt(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | +/-0 |
| +∞ | +∞ |

注意：内联函数 sqrt 的特殊值处理规则可能受 -f[no-]fast-math 编译器开关的影响。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::sqrt ( float x );
double      sycl::ext::intel::math::sqrt ( double x );
```

## IMF 设备库特殊函数

IMF 设备库支持以下特殊函数及其反函数：

**cdfnorm**

说明：cdfnorm(x) 函数返回 x 的累积正态分布函数值。

该函数在计算金融的蒙特卡洛应用中非常有用。

特殊值：

| 参数 x | 结果 cdfnorm(x) |
| --- | --- |
| -∞ | +0 |
| x < UDFL | +0 |
| +∞ | +1 |

注意：UDFL 为下溢阈值。UDFL 在 float 精度下约为 -14.2，在 double 精度下约为 -38.5。

有用的恒等式：

cdfnorm(x) = 1/2 · ( 1 + erf( x/sqrt(2) ) )

cdfnorm(x) = 1 - 1/2 · erfc( x/sqrt(2) )

<!-- ==== PAGE 931 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cdfnorm ( float x );
double      sycl::ext::intel::math::cdfnorm ( double x );
// 同一函数对应的 CUDA 专用命名
float       sycl::ext::intel::math::cdfnorm ( float x );
double      sycl::ext::intel::math::cdfnorm ( double x );
```

**cdfnorminv**

说明：cdfnorminv(x) 函数返回 x 的逆累积正态分布函数值。

该函数在计算金融的蒙特卡洛应用中非常有用。

特殊值：

| 参数 x | 结果 cdfnorminv(x) |
| --- | --- |
| -∞ | QNAN |
| x < -0 | QNAN |
| +/-0 | -∞ |
| +0.5 | +0 |
| +1 | +∞ |
| x > +1 | QNAN |
| +∞ | QNAN |

有用的恒等式：

cdfnorminv(x) = sqrt(2) · erfinv( 2·x - 1 )

cdfnorminv(x) = sqrt(2) · erfcinv( 2 - 2·x )

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cdfnorminv ( float x );
double      sycl::ext::intel::math::cdfnorminv ( double x );
// 同一函数对应的 CUDA 专用命名
float       sycl::ext::intel::math::normcdfinv ( float x );
double      sycl::ext::intel::math::normcdfinv ( double x );
```

**cyl_bessel_i0**

说明：cyl_bessel_i0(x) 函数针对输入参数 x 返回 0 阶常规修正圆柱贝塞尔函数值。

特殊值：

| 参数 x | 结果 cyl_bessel_i0(x) |
| --- | --- |
| -∞ | +∞ |
| +/-0 | +1 |
| +∞ | +∞ |

<!-- ==== PAGE 932 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cyl_bessel_i0 ( float x );
double      sycl::ext::intel::math::cyl_bessel_i0 ( double x );
```

**cyl_bessel_i1**

说明：cyl_bessel_i1(x) 函数针对输入参数 x 返回 1 阶常规修正圆柱贝塞尔函数值。

特殊值：

| 参数 x | 结果 cyl_bessel_i1(x) |
| --- | --- |
| -∞ | -∞ |
| +/-0 | +/-0 |
| +∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cyl_bessel_i1 ( float x );
double      sycl::ext::intel::math::cyl_bessel_i1 ( double x );
```

**erf**

说明：erf(x) 函数返回 x 的误差函数值。

特殊值：

| 参数 x | 结果 erf(x) |
| --- | --- |
| -∞ | -1 |
| +∞ | +1 |

有用的恒等式：

erf(x) = 1 - erfc(x)

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::erf ( float x );
double      sycl::ext::intel::math::erf ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::erf ( float x );
double      sycl::ext::intel::math::ha::erf ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::erf ( float x );
double      sycl::ext::intel::math::la::erf ( double x );
```

<!-- ==== PAGE 933 ==== -->


- **增强性能：**
```c
float       sycl::ext::intel::math::ep::erf ( float x );
double      sycl::ext::intel::math::ep::erf ( double x );
```

**erfc**

说明：erfc(x) 函数返回 x 的余误差函数值：1 - erf(x)。

当 erf(x) 接近 1 时，该函数可用于获得更高的精度。

特殊值：

| 参数 x | 结果 erfc(x) |
| --- | --- |
| -∞ | +2 |
| x > UDFL | +0 |
| +∞ | +0 |

注意：UDFL 为下溢阈值。UDFL 在 float 精度下约为 9.2，在 double 精度下约为 26.6。

有用的恒等式：

erfc(x) = 1 - erf(x)

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::erfc ( float x );
double      sycl::ext::intel::math::erfc ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::erfc ( float x );
double      sycl::ext::intel::math::ha::erfc ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::erfc ( float x );
double      sycl::ext::intel::math::la::erfc ( double x );
```

**erfcinv**

说明：erfcinv(x) 函数返回 x 的逆余误差函数值：erfinv(1-x)。

逆余误差函数与正态累积分布密切相关，因此在计算金融的蒙特卡洛应用中非常有用。当 x 接近 1 时，可使用 erfcinv(x) 函数替代包含 erfinv(1-x) 的表达式以获得更高的精度。

特殊值：

| 参数 x | 结果 erfcinv(x) |
| --- | --- |
| -∞ | QNAN |
| x < -0 | QNAN |
| +/-0 | +∞ |
| +1 | +0 |
| +2 | -∞ |

<!-- ==== PAGE 934 ==== -->


| 参数 x | 结果 erfcinv(x) |
| --- | --- |
| x > +0 | QNAN |
| +∞ | QNAN |

有用的恒等式：

erfcinv(x) = erfinv(1-x)

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::erfcinv ( float x );
double      sycl::ext::intel::math::erfcinv ( double x );
```

**erfcx**

说明：erfcx(x) 函数返回 x 的缩放余误差函数值：exp(x^2)·erfc(x)。

该计算序列出现在物理学和化学的扩散问题中，可用于避免分别计算 exp(x^2) 和 erfc(x) 时出现的下溢和上溢错误。

特殊值：

| 参数 x | 结果 erfcx(x) |
| --- | --- |
| -∞ | +∞ |
| +∞ | +0 |

有用的恒等式：

erfcx(x) ~ (1/sqrt(π))/x，对于大的 x

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::erfcx ( float x );
double      sycl::ext::intel::math::erfcx ( double x );
```

**erfinv**

说明：erfinv(x) 函数返回 x 的逆误差函数值。

逆误差函数与正态累积分布密切相关，因此在计算金融的蒙特卡洛应用中非常有用。

特殊值：

| 参数 x | 结果 erfinv(x) |
| --- | --- |
| -∞ | QNAN |
| +/-0 | +/-0 |
| +/-1 | +/-∞ |
| \|x\| > 1 | QNAN |
| +∞ | QNAN |

有用的恒等式：

erfinv(x) = erfcinv(1-x)

<!-- ==== PAGE 935 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::erfinv ( float x );
double      sycl::ext::intel::math::erfinv ( double x );
```

**j0**

说明：j0(x) 函数针对输入参数 x 返回 0 阶第一类贝塞尔函数值。

特殊值：

| 参数 x | 结果 j0(x) |
| --- | --- |
| -∞ | +0 |
| +/-0 | +1 |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::j0 ( float x );
double      sycl::ext::intel::math::j0 ( double x );
```

**j1**

说明：j1(x) 函数针对输入参数 x 返回 1 阶第一类贝塞尔函数值。

特殊值：

| 参数 x | 结果 j1(x) |
| --- | --- |
| -∞ | +0 |
| +/-0 | +/-0 |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::j1 ( float x );
double      sycl::ext::intel::math::j1 ( double x );
```

**jn**

说明：jn(n,x) 函数针对输入参数 x 返回给定阶数 n 的第一类贝塞尔函数值。

<!-- ==== PAGE 936 ==== -->


特殊值：

| 参数 n | 参数 x | 结果 jn(n,x) |
| --- | --- | --- |
| 任意 | -∞ | +0 |
| 0 | +/-0 | +1 |
| n >= 1 | +/-0 | +/-0 |
| 任意 | +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::jn ( int n, float x );
double      sycl::ext::intel::math::jn ( int n, double x );
```

**lgamma**

说明：lgamma(x) 函数返回伽马函数绝对值的自然对数值：log( |tgamma(x)| )。

特殊值：

| 参数 x | 结果 lgamma(x) |
| --- | --- |
| -∞ | +∞ |
| 负整数 | +∞ |
| +/-0 | +∞ |
| +1 | +0 |
| +2 | +0 |
| +∞ | +∞ |

有用的恒等式：

lgamma(x) = log(|tgamma(x)|)，精度较低，且受 tgamma 中溢出的影响

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::lgamma ( float x );
double      sycl::ext::intel::math::lgamma ( double x );
```

**tgamma**

说明：tgamma(x) 函数返回 x 的伽马函数值。

特殊值：

| 参数 x | 结果 tgamma(x) |
| --- | --- |
| -∞ | QNAN |
| 负整数 | QNAN |
| +/-0 | +/-∞ |
| x > OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为上溢阈值。OVFL 在 float 精度下约为 35.1，在 double 精度下约为 171.7。

<!-- ==== PAGE 937 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::tgamma ( float x );
double      sycl::ext::intel::math::tgamma ( double x );
```

**y0**

说明：y0(x) 函数针对输入参数 x 返回 0 阶第二类贝塞尔函数值。

特殊值：

| 参数 x | 结果 y0(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::y0 ( float x );
double      sycl::ext::intel::math::y0 ( double x );
```

**y1**

说明：y1(x) 函数针对输入参数 x 返回 1 阶第二类贝塞尔函数值。

特殊值：

| 参数 x | 结果 y0(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::y1 ( float x );
double      sycl::ext::intel::math::y1 ( double x );
```

**yn**

说明：yn(n,x) 函数针对输入参数 x 返回给定阶数 n 的第二类贝塞尔函数值。

特殊值：

| 参数 n | 参数 x | 结果 yn(n,x) |
| --- | --- | --- |
| 任意 | -∞ | QNAN |
| 任意 | x < +0 | QNAN |
| 任意 | +/-0 | -∞ |
| 任意 | +∞ | +0 |

<!-- ==== PAGE 938 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::yn ( int n, float x );
double      sycl::ext::intel::math::yn ( int n, double x );
```

## IMF 设备库舍入函数

IMF 设备库支持以下舍入函数：

**ceil**

说明：ceil(x) 函数针对参数 x 计算向正无穷方向舍入的整数值。

特殊值：

| 参数 x | 结果 ceil(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -1 |
| +/-0 | +0 |
| +1.5 | +2 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::ceil ( float x );
double      sycl::ext::intel::math::ceil ( double x );
```

**floor**

说明：floor(x) 函数针对参数 x 计算向负无穷方向舍入的整数值。

特殊值：

| 参数 x | 结果 floor(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +1 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::floor ( float x );
double      sycl::ext::intel::math::floor ( double x );
```

**llrint**

说明：llrint(x) 函数按执行设备当前的舍入模式，针对给定参数 x 计算整数值，并以 long long int 类型返回该值。

在 Linux 上，llrint(x) 与 lrint(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

<!-- ==== PAGE 939 ==== -->


在 Windows 上，llrint(x) 与 lrint(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 llrint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

注意：此处 llrint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
long long int      sycl::ext::intel::math::llrint ( float x );
ling long int      sycl::ext::intel::math::llrint ( double x );
```

**llround**

说明：llround(x) 函数针对参数 x 计算舍入到最接近整数的值，并以 long long int 类型返回该值。

该函数针对每个向量元素计算舍入到最接近整数的值。介于两个连续整数正中间的输入元素总是向远离零的方向舍入，与舍入模式无关。

在 Linux 上，llround(x) 与 lround(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

在 Windows 上，llround(x) 与 lround(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 llround(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +2 |

调用接口：

**默认精度：**
```c
long long int      sycl::ext::intel::math::llround ( float x );
long long int      sycl::ext::intel::math::llround ( double x );
```

<!-- ==== PAGE 940 ==== -->


**lrint**

说明：lrint(x) 函数按执行设备当前的舍入模式，针对给定参数 x 计算整数值，并以 long int 类型返回该值。

在 Linux 上，lrint(x) 与 llrint(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

在 Windows 上，lrint(x) 与 llrint(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 lrint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

注意：此处 lrint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
long int      sycl::ext::intel::math::lrint ( float x );
long int      sycl::ext::intel::math::lrint ( double x );
```

**lround**

说明：lround(x) 函数针对给定参数 x 计算舍入到最接近整数的值，并以 long int 类型返回该值。

该函数针对每个向量元素计算舍入到最接近整数的值。介于两个连续整数正中间的输入元素总是向远离零的方向舍入，与舍入模式无关。

在 Linux 上，lround(x) 与 llround(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

在 Windows 上，lround(x) 与 llround(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 lround(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +2 |

<!-- ==== PAGE 941 ==== -->


调用接口：

**默认精度：**
```c
long int      sycl::ext::intel::math::lround ( float x );
long int      sycl::ext::intel::math::lround ( double x );
```

**nearbyint**

说明：nearbyint(x) 函数按执行设备当前的舍入模式，针对参数 x 计算整数值。

根据标准，nearbyint(x) 永远不会引发 FE_INEXACT 异常，而 rint(x) 在异常情况下会引发该异常。IMF 设备库支持的平台不支持浮点异常，因此从技术上讲，nearbyint(x) 与 rint(x) 的实现相同。

特殊值：

| 参数 x | 结果 nearbyint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

注意：此处 nearbyint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::nearbyint ( float x );
double      sycl::ext::intel::math::nearbyint ( double x );
```

**rint**

说明：rint(x) 函数按执行设备当前的舍入模式，针对参数 x 计算整数值。

特殊值：

| 参数 x | 结果 rint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

<!-- ==== PAGE 942 ==== -->


注意：此处 rint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rint ( float x );
double      sycl::ext::intel::math::rint ( double x );
```

**round**

说明：round(x) 函数针对参数 x 计算舍入到最接近整数的值。

该函数针对每个向量元素计算舍入到最接近整数的值。介于两个连续整数正中间的输入元素总是向远离零的方向舍入，与舍入模式无关。

特殊值：

| 参数 x | 结果 round(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +2 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::round ( float x );
double      sycl::ext::intel::math::round ( double x );
```

**trunc**

说明：trunc(x) 函数针对参数 x 计算向零方向舍入的整数值。

特殊值：

| 参数 x | 结果 trunc(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -1 |
| +/-0 | +0 |
| +1.5 | +1 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::trunc ( float x );
double      sycl::ext::intel::math::trunc ( double x );
```

## IMF 设备库杂项函数

IMF 设备库支持以下杂项函数：

**copysign**

说明：copysign(x, y) 函数创建具有给定 x 幅值并复制第二个值 y 符号的值。

<!-- ==== PAGE 943 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::copysign ( float x, float y );
double      sycl::ext::intel::math::copysign ( double x, double y );
```

**fdim**

说明：fdim(x, y) 函数在 x > y 时返回正差值 x - y，在 x <= y 时返回零。

特殊值：

| 参数 x | 参数 y | 结果 fdim(y,x) |
| --- | --- | --- |
| 任意 | S/QNAN | QNAN |
| S/QNAN | 任意 | QNAN |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::fdim ( float x, float y );
double      sycl::ext::intel::math::fdim ( double x, double y );
```

**fmod**

说明：fmod(x, y) 函数针对 y 对 x 执行取模运算。

fmod(x, y) 函数针对整数 n 返回值 x - n·y。如果 y 非零，则结果与 x 符号相同，且幅值小于 y 的幅值。fmod(x, y) 函数与 remainder 类似，区别在于它将内部商 n 向零方向舍入为整数，而非舍入到最接近的整数。

特殊值：

| 参数 x | 参数 y | 结果 fmod(y,x) |
| --- | --- | --- |
| x 不为 S/QNAN | +/-0 | QNAN |
| +/-∞ | y 不为 S/QNAN | QNAN |
| +/-0 | y 不为 0 或 S/QNAN | +/-0 |
| x 为有限值 | +/-∞ | x |
| S/QNAN | 任意 | QNAN |
| 任意 | S/QNAN | QNAN |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::fmod ( float x, float y );
double      sycl::ext::intel::math::fmod ( double x, double y );
```

**frexp**

说明：frexp(x, exp) 函数提取浮点值的尾数和指数。

该函数将浮点数 x 转换为有符号规格化分数与 2 的整数次幂的乘积，其中分数位于 (1/2, 1) 区间内。函数返回有符号规格化分数，整数指数存储在 exp 指向的位置。

特殊值：

| 参数 x | 返回值 frexp(x,exp) | 结果 exp |
| --- | --- | --- |
| +/-0 | +/-0 | 0 |

<!-- ==== PAGE 944 ==== -->


| 参数 x | 返回值 frexp(x,exp) | 结果 exp |
| --- | --- | --- |
| +/-∞ | +/-∞ | undef |
| S/QNAN | QNAN | undef |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::frexp ( float x, int* exp );
double      sycl::ext::intel::math::frexp ( double x, int* exp );
```

**isfinite**

说明：isfinite(x) 函数确定给定的浮点数 x 是否具有有限值，例如规格化数、非规格化数或零，但不包括无穷大或非数值（NaN）。

特殊值：

| 参数 x | 结果 isfinite(x) |
| --- | --- |
| x 为有限值 | +1 |
| +/-∞ 或 S/QNAN | +0 |

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::isfinite ( float x );
int       sycl::ext::intel::math::isfinite ( double x );
```

**isinf**

说明：isinf(x) 函数确定给定的浮点数 x 是正无穷还是负无穷。

特殊值：

| 参数 x | 结果 isinf(x) |
| --- | --- |
| +/-∞ | +1 |
| 不为 +/-∞ | +0 |

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::isinf ( float x );
int       sycl::ext::intel::math::isinf ( double x );
```

**isnan**

说明：isnan(x) 函数确定给定的浮点数 x 是否为 NaN 值。

特殊值：

| 参数 x | 结果 isnan(x) |
| --- | --- |
| S/QNAN | +1 |
| 不为 S/QNAN | +0 |

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::isnan ( float x );
int       sycl::ext::intel::math::isnan ( double x );
```

<!-- ==== PAGE 945 ==== -->


**ldexp**

说明：ldexp(x, exp) 将浮点值 x 乘以 2 的 exp 次幂。

该函数返回 x·2^exp 的结果，其中 exp 为整数值。在二进制系统（FLT_RADIX 为 2）上，ldexp 函数与 scalbn 等价。

特殊值：

| 参数 x | 参数 exp | 结果 ldexp(x,exp) |
| --- | --- | --- |
| +/-0 | 任意 | +/-0 |
| +/-∞ | 任意 | +/-∞ |
| 任意 | 0 | x |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::ldexp ( float x, int exp );
double      sycl::ext::intel::math::ldexp ( double x, int exp );
```

**modf**

说明：modf(x, intptr) 函数将浮点值 x 拆分为小数部分和整数部分。

该函数将浮点值 x 分解为小数部分和整数部分，两部分都与 x 符号相同。函数返回 x 的有符号小数部分，整数部分以浮点值形式存储在 intptr 指针指向的位置。

特殊值：

| 参数 x | 返回值 modf(x,exp) | 结果 intptr |
| --- | --- | --- |
| +/-0 | +/-0 | +/-0 |
| +/-∞ | +/-0 | +/-∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::modf ( float x, float* intptr );
double      sycl::ext::intel::math::modf ( double x, double* intptr );
```

**nan**

说明：nan(tagp) 函数返回一个 NaN 值。

该函数返回静默 NaN（quiet NaN）的一种表示形式。参数 tagp 选择其中一种可能的表示形式。

调用接口：

**默认精度：**
```c
float      sycl::ext::intel::math::nanf ( const char* x );
double     sycl::ext::intel::math::nan  ( const char* x );
```

**nextafter**

说明：nextafter(x, y) 函数返回在 y 方向上 x 之后的下一个可表示的浮点值。

<!-- ==== PAGE 946 ==== -->


该函数计算在 y 方向上紧随 x 的下一个可表示的浮点值。例如，如果 y 大于 x，则 nextafter() 返回大于 x 的最小可表示数。返回值与执行设备当前的舍入模式无关。

特殊值：

| 参数 x | 参数 y | 结果 nextafter(y,x) |
| --- | --- | --- |
| -0 | +0 | +0 |
| +0 | -0 | -0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::nextafter ( float x, float y );
double      sycl::ext::intel::math::nextafter ( double x, double y );
```

**remainder**

说明：remainder(x, y) 函数按 IEEE754 标准的要求返回 x REM y 的值。

remainder(x, y) 函数计算 x - n·y 的值，其中 n 是最接近 x / y 精确值的整数。如果两个整数与 x / y 距离相等，则 n 取偶数。如果 n 为零，其符号与 x 相同。remainder(x, y) 函数与 fmod 类似，区别在于它将内部商 n 舍入到最接近的整数，而非向零方向舍入为整数。

特殊值：

| 参数 x | 参数 y | 结果 remainder(y,x) |
| --- | --- | --- |
| x 不为 S/QNAN | +/-0 | QNAN |
| +/-∞ | y 不为 S/QNAN | QNAN |
| +/-0 | y 不为 0 或 S/QNAN | +/-0 |
| x 为有限值 | +/-∞ | x |
| S/QNAN | 任意 | QNAN |
| 任意 | S/QNAN | QNAN |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::remainder ( float x, float y );
double      sycl::ext::intel::math::remainder ( double x, double y );
```

**remquo**

说明：remquo(x, y, quo) 函数计算浮点余数和部分商。

该函数以与 remainder(x, y) 函数相同的方式计算浮点余数。它还通过 quo 指针返回 x 除以 y 的部分商。quo 的值与 x 符号相同，可能不是精确商，但与精确商在低 3 位上一致，这足以确定结果在一个周期内的八分位。

特殊值：

| 参数 x | 参数 y | 返回值 remquo(y,x,quo) | 结果 quo |
| --- | --- | --- | --- |
| x 不为 S/QNAN | +/-0 | QNAN | undef |
| +/-∞ | y 不为 S/QNAN | QNAN | undef |
| +/-0 | y 不为 0 或 S/QNAN | +/-0 | 0 |
| x 为有限值 | +/-∞ | x | 0 |
| S/QNAN | 任意 | QNAN | undef |
| 任意 | S/QNAN | QNAN | undef |

<!-- ==== PAGE 947 ==== -->


调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::remquo ( float x, float y, int* quo );
double      sycl::ext::intel::math::remquo ( double x, double y, int* quo );
```

**saturate**

说明：saturate(x) 函数将输入参数 x 钳制到 [+0.0, 1.0] 范围。

特殊值：

| 参数 x | 结果 saturate(x) |
| --- | --- |
| x < +0 | +0 |
| x > +1 | +1 |
| 0 <= x <= 1 | x |
| S/QNAN | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::saturate ( float x );
```

**scalbn**

说明：scalbn(x, exp) 将浮点值 x 乘以 FLT_RADIX 的 exp 次幂。

该函数返回 x·FLT_RADIX^exp 的结果，其中 exp 为整数值。在二进制系统（FLT_RADIX 为 2）上，scalbn 函数与 ldexp 等价。

特殊值：

| 参数 x | 参数 exp | 结果 scalbn(x,exp) |
| --- | --- | --- |
| +/-0 | 任意 | +/-0 |
| +/-∞ | 任意 | +/-∞ |
| 任意 | 0 | x |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::scalbn ( float x, int exp );
double      sycl::ext::intel::math::scalbn ( double x, int exp );
```

**signbit**

说明：signbit(x) 函数确定给定的浮点数 x 是否为负数。

该函数检测有限值和无限值（包括零、无穷大和 NaN）的符号位。

特殊值：

| 参数 x | 结果 signbit(x) |
| --- | --- |
| x 为负数 | +1 |
| x 为正数 | +0 |
