<!-- ==== PAGE 556 ==== -->
- Produce result（产生结果）
- Produce no result（不产生结果）
- Do not signal FP exception（不引发 FP 异常）
- Quiet-computational（静默计算）
- Non-computational（非计算）

此外，该标准还根据通用计算操作（general-computational operations）的浮点操作数格式与结果格式对操作进行区分：

1. 同类（homogeneous）通用计算操作，其浮点操作数与浮点结果采用相同格式。
2. formatOf 通用计算操作，其浮点操作数与浮点结果采用不同格式。

注意：IEEE 754-2008 标准要求所有 formatOf 通用计算操作在转换为目标格式（destination format）之前，必须以无任何精度损失的方式计算。这与大多数硬件和软件上实现这些操作的方式可能有所不同。

例如，当所有操作数均为 binary64 格式且目标格式为 binary32 时，大多数硬件和软件实现会先计算一个以 binary64 舍入的中间结果，然后将该中间结果转换为 binary32。在某些舍入模式（rounding mode）下，这种双重舍入（double rounding）过程可能产生与标准定义不同的结果。例如：x = 0x3ff0000010000000 = 1.000000000000000000000001_2，y = 0x3ca0000000000000 = 1.0_2*2^(-53)，x+y = 1.00000000000000000000000100000000000000000000000000001_2

当舍入方向属性（rounding-direction attribute）设置为 roundTiesToEven 时，采用双重舍入过程，加法结果在 binary64 中舍入为 1.000000000000000000000001_2 (0x3ff0000010000000)，随后在 binary32 中舍入为 1 (0x3f800000)。另一方面，根据标准，加法结果在 binary32 中应舍入为 1.00000000000000000000001_2 (0x3f800001)。

## Data Types（数据类型）

下表将标准中定义操作所用的格式名称与本库中所用的 C99 类型相关联。

| 格式名称 | 定义 | C99 类型 |
| --- | --- | --- |
| binary32 | IEEE 754-2008 binary32 交换格式（interchange format） | float |
| binary64 | IEEE 754-2008 binary64 交换格式 | double |
| int | 整数操作数格式 | int, unsigned int, long |
| long int | 整数操作数格式 | unsigned long |
| long long int | 整数操作数格式 | long long int |
| int32 | 有符号 32 位整数 | int |
| uint32 | 无符号 32 位整数 | unsigned int |
| int64 | 有符号 64 位整数 | long long int |
| uint64 | 无符号 64 位整数 | unsigned long long int |

<!-- ==== PAGE 557 ==== -->
| 格式名称 | 定义 | C99 类型 |
| --- | --- | --- |
| boolean | 由通用整数类型表示的布尔值 | int |
| enum | 浮点类别的枚举值 | int |
| enum | 浮点基数（radix）的枚举值 | int |
| logBFormat | logB 操作的目标类型及 scaleB 操作的标度指数（scale exponent）操作数类型 | int |
| decimalCharacterSequence | 十进制字符序列 | char* |
| hexCharacterSequence | 十六进制有效数字符序列 | char* |
| exceptionGroup | 以布尔值集合表示的异常集合 | int |
| flags | 状态标志（status flags）集合 | int |
| binaryRoundingDirection | 二进制舍入方向 | int |
| modeGroup | 动态可指定模式（dynamically-specifiable modes） | int |
| void | 无显式操作数或结果 | void |

## Use the Intel® IEEE 754-2008 Binary Floating-Point Conformance Library（使用 Intel® IEEE 754-2008 二进制浮点一致性库）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

要使用该库，请在程序中包含头文件 bfp754.h。

以下示例程序演示了如何在 Linux* OS 上使用该库。

注意：不能在 SYCL 内核（kernel）中使用这些库。

```c
//binary.c
#include <stdio.h>
#include <bfp754.h>
int main(){
  double a64, b64;
  float c32;
  a64 = 1.000000059604644775390625;
  b64 = 1.1102230246251565404236316680908203125e-16;
  c32 = __binary32_add_binary64_binary64(a64, b64);
  printf("The addition result using the libary: %8.8f\n", c32);
  c32 = a64 + b64;
  printf("The addition result without the libary: %8.8f\n", c32);
  return 0;
}
```

<!-- ==== PAGE 558 ==== -->
要编译 binary.c，请使用以下命令：

```bash
icx -fp-model source -fp-model except binary.c –lbfp754
```

a.out 的输出将类似于以下内容：

```
The addition result using the libary: 1.00000012
The addition result without the libary: 1.00000000
```

## 另请参阅

- 函数列表（Function List）

## Function List（函数列表）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于同类通用计算操作的函数：

**同类通用计算操作函数（Homogeneous General-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| ilogb | logB |
| maxnum | maxNum |
| maxnum_mag | maxNumMag |
| minnum | minNum |
| minnum_mag | minNumMag |
| next_down | nextDown |
| next_up | nextUp |
| rem | remainder |
| round_integral_exact | roundToIntegralExact |
| round_integral_nearest_away | roundToIntegralTiesToAway |
| round_integral_nearest_even | roundToIntegralTiesToEven |
| round_integral_negative | roundToIntegralTowardNegative |
| round_integral_positive | roundToIntegralTowardPositive |
| round_integral_zero | roundToIntegralTowardZero |
| scalbn | scaleB |

**通用计算操作函数（General-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| add | addition |
| binary32_to_binary64、binary64_to_binary32 | convertFormat |
| div | division |
| fma | fusedMultiplyAdd |
| from_int32、from_uint32、from_int64、from_uint64 | convert |
| from_hexstring | convertFromHexCharacter |
| from_string | convertFromDecimalCharacter |
| mul | multiplication |
| sqrt | squareRoot |
| sub | subtraction |
| to_hexstring | convertToHexCharacter |
| to_int32_ceil、to_uint32_ceil、to_int64_ceil、to_uint64_ceil | convertToIntegerTowardPositive |
| to_int32_floor、to_uint32_floor、to_int64_floor、to_uint64_floor | convertToIntegerTowardNegative |
| to_int32_int、to_uint32_int、to_int64_int、to_uint64_int | convertToIntegerTowardZero |
| to_int32_rnint、to_uint32_rnint、to_int64_rnint、to_uint64_rnint | convertToIntegerTiesToEven |
| to_int32_rninta、to_uint32_rninta、to_int64_rninta、to_uint64_rninta | convertToIntegerTiesToAway |
| to_int32_xceil、to_uint32_xceil、to_int64_xceil、to_uint64_xceil | convertToIntegerExactTowardPositive |
| to_int32_xfloor、to_uint32_xfloor、to_int64_xfloor、to_uint64_xfloor | convertToIntegerExactTowardNegative |
| to_int32_xint、to_uint32_xint、to_int64_xint、to_uint64_xint | convertToIntegerExactTowardZero |
| to_int32_xrnint、to_uint32_xrnint、to_int64_xrnint、to_uint64_xrnint | convertToIntegerExactTiesToEven |
| to_int32_xrninta、to_uint32_xrninta、to_int64_xrninta、to_uint64_xrninta | convertToIntegerExactTiesToAway |
| to_string | convertToDecimalCharacter |

<!-- ==== PAGE 559 ==== -->
**静默计算操作函数（Quiet-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| abs | abs |
| copy | copy |
| copysign | copySign |
| negate | negate |

<!-- ==== PAGE 560 ==== -->
**信号计算操作函数（Signaling-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| quiet_equal | compareQuietEqual |
| quiet_greater | compareQuietGreater |
| quiet_greater_equal | compareQuietGreaterEqual |
| quiet_greater_unordered | compareQuietGreaterUnordered |
| quiet_less | compareQuietLess |
| quiet_less_equal | compareQuietLessEqual |
| quiet_less_unordered | compareQuietLessUnordered |
| quiet_not_equal | compareQuietNotEqual |
| quiet_not_greater | compareQuietNotGreater |
| quiet_not_less | compareQuietNotLess |
| quiet_ordered | compareQuietOrdered |
| quiet_unordered | compareQuietUnordered |
| signaling_equal | compareSignalingEqual |
| signaling_greater | compareSignalingGreater |
| signaling_greater_equal | compareSignalingGreaterEqual |
| signaling_greater_unordered | compareSignalingGreaterUnordered |
| signaling_less | compareSignalingLess |
| signaling_less_equal | compareSignalingLessEqual |
| signaling_less_unordered | compareSignalingLessUnordered |
| signaling_not_equal | compareSignalingNotEqual |
| signaling_not_greater | compareSignalingNotGreater |
| signaling_not_less | compareSignalingNotLess |

**非计算操作函数（Non-Computational Operations Functions）**

| 函数 | IEEE 标准等价函数 |
| --- | --- |
| class | class |
| defaultMode | defaultModes |
| getBinaryRoundingDirection | getBinaryRoundingDirection |
| is754version1985 | is754version1985 |
| is754version2008 | is754version2008 |
| isCanonical | isCanonical |
| isFinite | isFinite |
| isInfinite | isInfinite |
| isNaN | isNaN |
| isNormal | isNormal |
| isSignaling | isSignaling |
| isSignMinus | isSignMinus |
| isSubnormal | isSubnormal |
| isZero | isZero |
| lowerFlags | lowerFlags |
| radix | radix |
| raiseFlags | raiseFlags |
| restoreFlags | restoreFlags |
| restoreModes | restoreModes |
| saveFlags | saveAllFlags |
| saveModes | saveModes |
| setBinaryRoundingDirection | setBinaryRoundingDirection |
| testFlags | testFlags |
| testSavedFlags | testSavedFlags |
| totalOrder | totalOrder |
| totalOrderMag | totalOrderMag |

<!-- ==== PAGE 561 ==== -->
## Homogeneous General-Computational Operations Functions（同类通用计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于同类通用计算操作的函数：

### round_integral_nearest_even

说明：该函数将浮点数 x 舍入到与其最接近的整数值，恰好居中（tied）的情况舍入到偶数。

调用接口：

```c
float __binary32_round_integral_nearest_even(float x);
double __binary64_round_integral_nearest_even(double x);
```

### round_integral_nearest_away

说明：该函数将浮点数 x 舍入到与其最接近的整数值，恰好居中的情况远离零舍入。

调用接口：

```c
float __binary32_round_integral_nearest_away(float x);
double __binary64_round_integral_nearest_away(double x);
```

<!-- ==== PAGE 562 ==== -->
### round_integral_zero

说明：该函数将浮点数 x 舍入到向零方向的最近整数值。

调用接口：

```c
float __binary32_round_integral_zero(float x);
double __binary64_round_integral_zero(double x);
```

### round_integral_positive

说明：该函数将浮点数 x 舍入到向正无穷方向的最近整数值。

调用接口：

```c
float __binary32_round_integral_positive(float x);
double __binary64_round_integral_positive(double x);
```

### round_integral_negative

说明：该函数将浮点数 x 舍入到向负无穷方向的最近整数值。

调用接口：

```c
float __binary32_round_integral_negative(float x);
double __binary64_round_integral_negative(double x);
```

### round_integral_exact

说明：该函数根据适用的舍入方向，将浮点数 x 舍入到与其最接近的整数值。

调用接口：

```c
float __binary32_round_integral_exact(float x);
double __binary64_round_integral_exact(double x);
```

### next_up

说明：该函数返回与 x 同格式、且大于 x 的最小浮点数。

调用接口：

```c
float __binary32_next_up(float x);
double __binary64_next_up(double x);
```

### next_down

说明：该函数返回与 x 同格式、且小于 x 的最大浮点数。

调用接口：

```c
float __binary32_next_down(float x);
double __binary64_next_down(double x);
```

### rem

说明：该函数返回 x 和 y 的余数（remainder）。

调用接口：

```c
float __binary32_rem(float x, float y);
double __binary64_rem(double x, double y);
```

<!-- ==== PAGE 563 ==== -->
### minnum

说明：该函数返回 x 和 y 中的最小值。

调用接口：

```c
float __binary32_minnum(float x, float y);
double __binary64_minnum(double x, double y);
```

### maxnum

说明：该函数返回 x 和 y 中的最大值。

调用接口：

```c
float __binary32_maxnum(float x, float y);
double __binary64_maxnum(double x, double y);
```

### minnum_mag

说明：该函数返回 x 和 y 中绝对值最小的值。

调用接口：

```c
float __binary32_minnum_mag(float x, float y);
double __binary64_minnum_mag(double x, double y);
```

### maxnum_mag

说明：该函数返回 x 和 y 中绝对值最大的值。

调用接口：

```c
float __binary32_maxnum_mag(float x, float y);
double __binary64_maxnum_mag(double x, double y);
```

### scalbn

说明：该函数计算 x × 2^n，其中 n 为整数值。

调用接口：

```c
float __binary32_scalbn(float x, int n);
double __binary64_scalbn(double x, int n);
```

### ilogb

说明：该函数以整数形式返回 x 的指数（exponent）部分。

调用接口：

```c
int __binary32_ilogb(float x);
int __binary64_ilogb(double x);
```

## General-Computational Operation Functions（通用计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于 formatOf 通用计算操作的函数：

<!-- ==== PAGE 564 ==== -->
### add

说明：该函数计算两个浮点数之和，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_add_binary32_binary32(float x, float y);
float __binary32_add_binary32_binary64(float x, double y);
float __binary32_add_binary64_binary32(double x, float y);
float __binary32_add_binary64_binary64(double x, double y);
double __binary64_add_binary32_binary32(float x, float y);
double __binary64_add_binary32_binary64(float x, double y);
double __binary64_add_binary64_binary32(double x, float y);
double __binary64_add_binary64_binary64(double x, double y);
```

### sub

说明：该函数计算两个浮点数之差，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_sub_binary32_binary32(float x, float y);
float __binary32_sub_binary32_binary64(float x, double y);
float __binary32_sub_binary64_binary32(double x, float y);
float __binary32_sub_binary64_binary64(double x, double y);
double __binary64_sub_binary32_binary32(float x, float y);
double __binary64_sub_binary32_binary64(float x, double y);
double __binary64_sub_binary64_binary32(double x, float y);
double __binary64_sub_binary64_binary64(double x, double y);
```

### mul

说明：该函数计算两个浮点数之积，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_mul_binary32_binary32(float x, float y);
float __binary32_mul_binary32_binary64(float x, double y);
float __binary32_mul_binary64_binary32(double x, float y);
float __binary32_mul_binary64_binary64(double x, double y);
double __binary64_mul_binary32_binary32(float x, float y);
double __binary64_mul_binary32_binary64(float x, double y);
double __binary64_mul_binary64_binary32(double x, float y);
double __binary64_mul_binary64_binary64(double x, double y);
```

### div

说明：该函数计算两个浮点数之商，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_div_binary32_binary32(float x, float y);
float __binary32_div_binary32_binary64(float x, double y);
float __binary32_div_binary64_binary32(double x, float y);
float __binary32_div_binary64_binary64(double x, double y);
double __binary64_div_binary32_binary32(float x, float y);
```

<!-- ==== PAGE 565 ==== -->
```c
double __binary64_div_binary32_binary64(float x, double y);
double __binary64_div_binary64_binary32(double x, float y);
double __binary64_div_binary64_binary64(double x, double y);
```

### sqrt

说明：该函数计算浮点数的平方根，然后将结果转换为目标格式。

调用接口：

```c
float __binary32_sqrt_binary32(float x);
float __binary32_sqrt_binary64(double x);
double __binary32_sqrt_binary32(float x);
double __binary32_sqrt_binary64(double x);
```

### fma

说明：该函数计算三个浮点数 x、y 和 z 的融合乘加（fused multiply and add），即 (x×y) + z；然后将结果转换为目标格式。

调用接口：

```c
float __binary32_fma_binary32_binary32_binary32(float x, float y, float z);
float __binary32_fma_binary32_binary32_binary64(float x, float y, double z);
float __binary32_fma_binary32_binary64_binary32(float x, double y, float z);
float __binary32_fma_binary32_binary64_binary64(float x, double y, double z);
float __binary32_fma_binary64_binary32_binary32(double x, float y, float z);
float __binary32_fma_binary64_binary32_binary64(double x, float y, double z);
float __binary32_fma_binary64_binary64_binary32(double x, double y, float z);
float __binary32_fma_binary64_binary64_binary64(double x, double y, double z);
double __binary64_fma_binary32_binary32_binary32(float x, float y, float z);
double __binary64_fma_binary32_binary32_binary64(float x, float y, double z);
double __binary64_fma_binary32_binary64_binary32(float x, double y, float z);
double __binary64_fma_binary32_binary64_binary64(float x, double y, double z);
double __binary64_fma_binary64_binary32_binary32(double x, float y, float z);
double __binary64_fma_binary64_binary32_binary64(double x, float y, double z);
double __binary64_fma_binary64_binary64_binary32(double x, double y, float z);
double __binary64_fma_binary64_binary64_binary64(double x, double y, double z);
```

### from_int32 / from_uint32 / from_int64 / from_uint64

说明：该函数将指定整数格式的整数值转换为浮点数。

调用接口：

```c
float __binary32_from_int32(int n);
double __binary64_from_int32(int n);
float __binary32_from_uint32(unsigned int n);
double __binary64_from_uint32(unsigned int n);
float __binary32_from_int64(long long int n);
double __binary64_from_int64(long long int n);
float __binary32_from_uint64(unsigned long long int n);
double __binary64_from_uint64(unsigned long long int n);
```

<!-- ==== PAGE 566 ==== -->
### to_int32_rnint / to_uint32_rnint / to_int64_rnint / to_uint64_rnint

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况舍入到偶数，不引发不精确（inexact）异常。

调用接口：

```c
int __binary32_to_int32_rnint(float x);
int __binary64_to_int32_rnint(double x);
unsigned int __binary32_to_uint32_rnint(float x);
unsigned int __binary64_to_uint32_rnint(double x);
long long int __binary32_to_int64_rnint(float x);
long long int __binary64_to_int64_rnint(double x);
unsigned long long int __binary32_to_uint64_rnint(float x);
unsigned long long int __binary64_to_uint64_rnint(double x);
```

### to_int32_int / to_uint32_int / to_int64_int / to_uint64_int

说明：该函数将浮点数舍入为指定整数格式的向零方向的最近整数值，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_int(float x);
int __binary64_to_int32_int(double x);
unsigned int __binary32_to_uint32_int(float x);
unsigned int __binary64_to_uint32_int(double x);
long long int __binary32_to_int64_int(float x);
long long int __binary64_to_int64_int(double x);
unsigned long long int __binary32_to_uint64_int(float x);
unsigned long long int __binary64_to_uint64_int(double x);
```

### to_int32_ceil / to_uint32_ceil / to_int64_ceil / to_uint64_ceil

说明：该函数将浮点数舍入为指定整数格式的向正无穷方向的最近整数值，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_ceil(float x);
int __binary64_to_int32_ceil(double x);
unsigned int __binary32_to_uint32_ceil(float x);
unsigned int __binary64_to_uint32_ceil(double x);
long long int __binary32_to_int64_ceil(float x);
long long int __binary64_to_int64_ceil(double x);
unsigned long long int __binary32_to_uint64_ceil(float x);
unsigned long long int __binary64_to_uint64_ceil(double x);
```

### to_int32_floor / to_uint32_floor / to_int64_floor / to_uint64_floor

说明：该函数将浮点数舍入为指定整数格式的向负无穷方向的最近整数值，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_floor(float x);
int __binary64_to_int32_floor(double x);
unsigned int __binary32_to_uint32_floor(float x);
unsigned int __binary64_to_uint32_floor(double x);
long long int __binary32_to_int64_floor(float x);
```

<!-- ==== PAGE 567 ==== -->
```c
long long int __binary64_to_int64_floor(double x);
unsigned long long int __binary32_to_uint64_floor(float x);
unsigned long long int __binary64_to_uint64_floor(double x);
```

### to_int32_rninta / to_uint32_rninta / to_int64_rninta / to_uint64_rninta

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况远离零舍入，不引发不精确异常。

调用接口：

```c
int __binary32_to_int32_rninta(float x);
int __binary64_to_int32_rninta(double x);
unsigned int __binary32_to_uint32_rninta(float x);
unsigned int __binary64_to_uint32_rninta(double x);
long long int __binary32_to_int64_rninta(float x);
long long int __binary64_to_int64_rninta(double x);
unsigned long long int __binary32_to_uint64_rninta(float x);
unsigned long long int __binary64_to_uint64_rninta(double x);
```

### to_int32_xrnint / to_uint32_xrnint / to_int64_xrnint / to_uint64_xrnint

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况舍入到偶数，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xrnint(float x);
int __binary64_to_int32_xrnint(double x);
unsigned int __binary32_to_uint32_xrnint(float x);
unsigned int __binary64_to_uint32_xrnint(double x);
long long int __binary32_to_int64_xrnint(float x);
long long int __binary64_to_int64_xrnint(double x);
unsigned long long int __binary32_to_uint64_xrnint(float x);
unsigned long long int __binary64_to_uint64_xrnint(double x);
```

### to_int32_xint / to_uint32_xint / to_int64_xint / to_uint64_xint

说明：该函数将浮点数舍入为指定整数格式的向零方向的最近整数值，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xint(float x);
int __binary64_to_int32_xint(double x);
unsigned int __binary32_to_uint32_xint(float x);
unsigned int __binary64_to_uint32_xint(double x);
long long int __binary32_to_int64_xint(float x);
long long int __binary64_to_int64_xint(double x);
unsigned long long int __binary32_to_uint64_xint(float x);
unsigned long long int __binary64_to_uint64_xint(double x);
```

### to_int32_xceil / to_uint32_xceil / to_int64_xceil / to_uint64_xceil

说明：该函数将浮点数舍入为指定整数格式的向正无穷方向的最近整数值，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xceil(float x);
int __binary64_to_int32_xceil(double x);
```

<!-- ==== PAGE 568 ==== -->
```c
unsigned int __binary32_to_uint32_xceil(float x);
unsigned int __binary64_to_uint32_xceil(double x);
long long int __binary32_to_int64_xceil(float x);
long long int __binary64_to_int64_xceil(double x);
unsigned long long int __binary32_to_uint64_xceil(float x);
unsigned long long int __binary64_to_uint64_xceil(double x);
```

### to_int32_xfloor / to_uint32_xfloor / to_int64_xfloor / to_uint64_xfloor

说明：该函数将浮点数舍入为指定整数格式的向负无穷方向的最近整数值，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xfloor(float x);
int __binary64_to_int32_xfloor(double x);
unsigned int __binary32_to_uint32_xfloor(float x);
unsigned int __binary64_to_uint32_xfloor(double x);
long long int __binary32_to_int64_xfloor(float x);
long long int __binary64_to_int64_xfloor(double x);
unsigned long long int __binary32_to_uint64_xfloor(float x);
unsigned long long int __binary64_to_uint64_xfloor(double x);
```

### to_int32_xrninta / to_uint32_xrninta / to_int64_xrninta / to_uint64_xrninta

说明：该函数将浮点数舍入为指定整数格式的最近整数值，恰好居中的情况远离零舍入，如结果不精确则引发异常。

调用接口：

```c
int __binary32_to_int32_xrninta(float x);
int __binary64_to_int32_xrninta(double x);
unsigned int __binary32_to_uint32_xrninta(float x);
unsigned int __binary64_to_uint32_xrninta(double x);
long long int __binary32_to_int64_xrninta(float x);
long long int __binary64_to_int64_xrninta(double x);
unsigned long long int __binary32_to_uint64_xrninta(float x);
unsigned long long int __binary64_to_uint64_xrninta(double x);
```

### binary32_to_binary64

说明：该函数将 binary32 格式的浮点数转换为 binary64 格式。

调用接口：

```c
double __binary32_to_binary64(float x);
```

### binary64_to_binary32

说明：该函数将 binary64 格式的浮点数舍入为 binary32 格式。

调用接口：

```c
float __binary64_to_binary32(double x);
```

### from_string

说明：该函数将十进制字符序列转换为浮点数。

调用接口：

```c
float __binary32_from_string(char * s);
double __binary64_from_string(char * s);
```

<!-- ==== PAGE 569 ==== -->
### to_string

说明：该函数将浮点数转换为十进制字符序列。

调用接口：

```c
void__binary32_to_string(char * s, float x);
void__binary64_to_string(char * s, double x);
```

### from_hexstring

说明：该函数将十六进制字符序列转换为浮点数。

调用接口：

```c
float __binary32_from_hexstring(char * s);
double __binary64_from_hexstring(char * s);
```

### to_hexstring

说明：该函数将浮点数转换为十六进制字符序列。

调用接口：

```c
void__binary32_to_hexstring(cgar * s, float x);
void__binary64_to_hexstring(char * s, double x);
```

## Quiet-Computational Operations Functions（静默计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于静默计算操作的函数：

### copy

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号保持不变。

调用接口：

```c
float __binary32_copy(float x);
double __binary64_copy(double x);
```

### negate

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号取反。

调用接口：

```c
float __binary32_negate(float x);
double __binary64_negate(double x);
```

### abs

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号设为正。

调用接口：

```c
float __binary32_abs(float x);
double __binary64_abs(double x);
```

<!-- ==== PAGE 570 ==== -->
### copysign

说明：该函数将输入浮点数 x 以相同的浮点格式复制到输出，符号与 y 相同。

调用接口：

```c
float __binary32_copysign(float x, float y);
double __binary64_copysign(double x, double y);
```

注意：对于列出的静默计算操作函数，当第一个输入为信号 NaN（signaling NaN）时，标准允许两种不同的结果。该操作要么引发无效操作（invalid operation）异常并以静默化后的信号 NaN 作为输出，要么不引发任何异常而直接以信号 NaN 作为输出。

## Signaling-Computational Operations Functions（信号计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于信号计算操作的函数：

### quiet_equal

说明：当两个输入 x 和 y 的关系为相等时，该函数返回 1（真），否则返回 0（假）。当输入中包含信号 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_equal_binary32 (float x, float y);
int __binary32_quiet_equal_binary64(float x, double y);
int __binary64_quiet_equal_binary32(double x, float y);
int __binary64_quiet_equal_ binary64(double x, double y);
```

### quiet_not_equal

说明：当两个输入 x 和 y 的关系为不相等时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_not_equal_binary32(float x, float y);
int __binary32_quiet_not_equal_binary64(float x, double y);
int __binary64_quiet_not_equal_binary32(double x, float y);
int __binary64_quiet_not_equal_binary64(double x, double y);
```

### signaling_equal

说明：当两个输入 x 和 y 的关系为相等时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_equal_binary32(float x, float y);
int __binary32_signaling_equal_binary64(float x, double y);
```

<!-- ==== PAGE 571 ==== -->
```c
int __binary64_signaling_equal_binary32(double x, float y);
int __binary64_signaling_equal_binary64(double x, double y);
```

### signaling_greater

说明：当两个输入 x 和 y 的关系为大于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_greater_binary32(float x, float y);
int __binary32_signaling_greater_binary64(float x, double y);
int __binary64_signaling_greater_binary32(double x, float y);
int __binary64_signaling_greater_binary64(double x, double y);
```

### signaling_greater_equal

说明：当两个输入 x 和 y 的关系为大于或等于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_greater_equal_binary32(float x, float y);
int __binary32_signaling_greater_equal_binary64(float x, double y);
int __binary64_signaling_greater_equal_binary32(double x, float y);
int __binary64_signaling_greater_equal_binary64(double x, double y);
```

### signaling_less

说明：当两个输入 x 和 y 的关系为小于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_less_binary32(float x, float y);
int __binary32_signaling_less_binary64(float x, double y);
int __binary64_signaling_less_binary32(double x, float y);
int __binary64_signaling_less_binary64(double x, double y);
```

### signaling_less_equal

说明：当两个输入 x 和 y 的关系为小于或等于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_less_equal_binary32(float x, float y);
int __binary32_signaling_less_equal_binary64(float x, double y);
int __binary64_signaling_less_equal_binary32(double x, float y);
int __binary64_signaling_less_equal_binary64(double x, double y);
```

### signaling_not_equal

说明：当两个输入 x 和 y 的关系为不相等时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_not_equal_binary32(float x, float y);
int __binary32_signaling_not_equal_binary64(float x, double y);
int __binary64_signaling_not_equal_binary32(double x, float y);
int __binary64_signaling_not_equal_binary64(double x, double y);
```

<!-- ==== PAGE 572 ==== -->
### signaling_not_greater

说明：当两个输入 x 和 y 的关系为不大于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_not_greater_binary32(float x, float y);
int __binary32_signaling_not_greater_binary64(float x, double y);
int __binary64_signaling_not_greater_binary32(double x, float y);
int __binary64_signaling_not_greater_binary64(double x, double y);
```

### signaling_less_unordered

说明：当两个输入 x 和 y 的关系为小于或无序（unordered）时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_less_unordered_binary32(float x, float y);
int __binary32_signaling_less_unordered_binary64(float x, double y);
int __binary64_signaling_less_unordered_binary32(double x, float y);
int __binary64_signaling_less_unordered_binary64(double x, double y);
```

### signaling_not_less

说明：当两个输入 x 和 y 的关系为不小于时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_not_less_ binary32(float x, float y);
int __binary32_signaling_not_less_binary64(float x, double y);
int __binary64_signaling_not_less_binary32(double x, float y);
int __binary64_signaling_not_less_binary64 (double x, double y);
```

### signaling_greater_unordered

说明：当两个输入 x 和 y 的关系为大于或无序时，该函数返回 1（真），否则返回 0（假）。当输入中包含 NaN 时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_signaling_greater_unordered_binary32(float x, float y);
int __binary32_signaling_greater_unordered_binary64(float x, double y);
int __binary64_ signaling_greater_unordered_binary32(double x, float y);
int __binary64_signaling_greater_unordered_binary64(double x, double y);
```

### quiet_greater

说明：当两个输入 x 和 y 的关系为大于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_greater_binary32(float x, float y);
int __binary32_quiet_greater_binary64(float x, double y);
int __binary64_quiet_greater_binary32(double x, float y);
int __binary64_quiet_greater_binary64(double x, double y);
```

<!-- ==== PAGE 573 ==== -->
### quiet_greater_equal

说明：当两个输入 x 和 y 的关系为大于或等于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_greater_equal_binary32(float x, float y);
int __binary32_quiet_greater_equal_binary64(float x, double y);
int __binary64_quiet_greater_equal_binary32(double x, float y);
int __binary64_quiet_greater_equal_binary64(double x, double y);
```

### quiet_less

说明：当两个输入 x 和 y 的关系为小于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_less_binary32(float x, float y);
int __binary32_quiet_less_binary64(float x, double y);
int __binary64_quiet_less_binary32(double x, float y);
int __binary64_quiet_less_binary64(double x, double y);
```

### quiet_less_equal

说明：当两个输入 x 和 y 的关系为小于或等于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_less_equal_binary32(float x, float y);
int __binary32_quiet_less_equal_binary64(float x, double y)
int __binary64_quiet_less_equal_binary32(double x, float y);
int __binary64_quiet_less_equal_binary64(double x, double y);
```

### quiet_unordered

说明：当两个输入 x 和 y 的关系为无序时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_unordered_binary32(float x, float y);
int __binary32_quiet_unordered_binary64(float x, double y);
int __binary64_quiet_unordered_binary32(double x, float y);
int __binary64_quiet_unordered_binary64(double x, double y);
```

### quiet_not_greater

说明：当两个输入 x 和 y 的关系为不大于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_not_greater_binary32(float x, float y);
int __binary32_quiet_not_greater_binary64(float x, double y);
int __binary64_quiet_not_greater_binary32(double x, float y);
```

<!-- ==== PAGE 574 ==== -->
```c
int __binary64_quiet_not_greater_binary64(double x, double y);
```

### quiet_less_unordered

说明：当两个输入 x 和 y 的关系为小于或无序时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_less_unordered_binary32(float x, float y);
int __binary32_quiet_less_unordered_binary64(float x, double y);
int __binary64_quiet_less_unordered_binary32(double x, float y);
int __binary64_quiet_less_unordered_binary64(double x, double y);
```

### quiet_not_less

说明：当两个输入 x 和 y 的关系为不小于时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_not_less_binary32(float x, float y);
int __binary32_quiet_not_less_binary64(float x, double y);
int __binary64_quiet_not_less_binary32(double x, float y);
int __binary64_quiet_not_less_binary64(double x, double y);
```

### quiet_greater_unordered

说明：当两个输入 x 和 y 的关系为大于或无序时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_greater_unordered_binary32(float x, float y);
int __binary32_quiet_greater_unordered_binary64(float x, double y);
int __binary64_quiet_greater_unordered_binary32(double x, float y);
int __binary64_quiet_greater_unordered_binary64(double x, double y);
```

### quiet_ordered

说明：当两个输入 x 和 y 的关系为有序（ordered）时，该函数返回 1（真），否则返回 0（假）。当信号 NaN 是输入之一时，该函数引发无效操作异常。

调用接口：

```c
int __binary32_quiet_ordered_binary32(float x, float y);
int __binary32_quiet_ordered_binary64(float x, double y);
int __binary64_quiet_ordered_binary32(double x, float y);
int __binary64_quiet_ordered_binary64(double x, double y);
```

## Non-Computational Operations Functions（非计算操作函数）

libbfp754 库中的许多例程针对 Intel® 微处理器进行了优化，优化程度高于非 Intel 微处理器。

Intel® IEEE 754-2008 二进制一致性库支持以下用于非计算操作的函数：

<!-- ==== PAGE 575 ==== -->
### is754version1985

说明：当且仅当此编程环境符合 IEEE Std. 754-1985 时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_is754version1985(void);
```

注意：此库中的该函数始终返回 0。

### is754version2008

说明：当且仅当此编程环境符合 IEEE Std. 754-2008 时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_is754version2008(void);
```

注意：此库中的该函数始终返回 1。

### class

说明：该函数返回输入浮点数 x 所属的十个类别之一：signalingNaN、quietNaN、negativeInfinity、negativeNormal、negativeSubnormal、negativeZero、positiveZero、positiveSubnormal、positiveNormal、positiveInfinity。

| 返回值 | 类别 |
| --- | --- |
| 0 | signalingNaN |
| 1 | quietNaN |
| 2 | negativeInfinity |
| 3 | negativeNormal |
| 4 | negativeSubnormal |
| 5 | negativeZero |
| 6 | positiveZero |
| 7 | positiveSubnormal |
| 8 | positiveNormal |
| 9 | positiveInfinity |

调用接口：

```c
int __binary32_class(float x);
int __binary64_class(double x);
```

<!-- ==== PAGE 576 ==== -->
### isSignMinus

说明：当且仅当其参数具有负号时，该函数返回 1。

调用接口：

```c
int __binary32_isSignMinus(float x);
int __binary64_isSignMinus(double x);
```

### isNormal

说明：当且仅当其参数是正规数（normal，即非零、非次正规数、非无穷、非 NaN）时，该函数返回 1。

调用接口：

```c
int __binary32_isNormal(float x);
int __binary64_isNormal(double x);
```

### isFinite

说明：当且仅当其参数是有限数（finite，即非无穷、非 NaN）时，该函数返回 1。

调用接口：

```c
int __binary32_isFinite(float x);
int __binary64_isFinite(double x);
```

### isZero

说明：当且仅当其参数为 ±0 时，该函数返回 1。

调用接口：

```c
int __binary32_isZero(float x);
int __binary64_isZero(double x);
```

### isSubnormal

说明：当且仅当其参数是次正规数（subnormal）时，该函数返回 1。

调用接口：

```c
int __binary32_isSubnormal(float x);
int __binary64_isSubnormal(double x);
```

### isInfinite

说明：当且仅当其参数为无穷时，该函数返回 1。

调用接口：

```c
int __binary32_isInfinite(float x);
int __binary64_isInfinite(double x);
```

### isNaN

说明：当且仅当其参数为 NaN 时，该函数返回 1。

调用接口：

```c
int __binary32_isNaN(float x);
int __binary64_isNaN(double x);
```

### isSignaling

说明：当且仅当其参数是信号 NaN 时，该函数返回 1。

调用接口：

```c
int __binary32_isSignaling(float x);
```

<!-- ==== PAGE 577 ==== -->
```c
int __binary64_isSignaling(double x);
```

### isCanonical

说明：当且仅当其参数是规范形式（canonical）的有限数、无穷或 NaN 时，该函数返回 1。

调用接口：

```c
int __binary32_isCanonical(float x);
int __binary64_isCanonical(double x);
```

注意：此库中的该函数始终返回 1，因为只期望出现规范形式的浮点数。

### radix

说明：该函数返回输入浮点数格式的基数（radix）。

调用接口：

```c
int __binary32_radix(float x);
int __binary64_radix(double x);
```

注意：此库中的该函数始终返回 2，因为该库是为二进制浮点数设计的。

### totalOrder

说明：当且仅当两个浮点输入 x 和 y 完全有序（total ordered）时，该函数返回 1，否则返回 0。

调用接口：

```c
int _binary32_totalOrder(float x, float y);
int _binary64_totalOrder(double x, double y);
```

### totalOrderMag

说明：totalOrderMag(x, y) 与 totalOrder(abs(x), abs(y)) 相同。

调用接口：

```c
int _binary32_totalOrderMag(float x, float y);
int _binary64_totalOrderMag(double x, double y);
```

### lowerFlags

说明：该函数降低（lower）输入所指定的异常组（exception group）的标志（flags）。

| 值 | 异常名称 |
| --- | --- |
| 1 | __BFP754_INVALID |
| 2 | __BFP754_DIVBYZERO |
| 4 | __BFP754_OVERFLOW |

<!-- ==== PAGE 578 ==== -->
| 值 | 异常名称 |
| --- | --- |
| 8 | __BFP754_UNDERFLOW |
| 16 | __BFP754_INEXACT |

调用接口：

```c
void __binary_lowerFlags(int x);
```

### raiseFlags

说明：该函数引发（raise）输入所指定的异常组的标志。

调用接口：

```c
void __binary_raiseFlags(int x);
```

### testFlags

说明：当且仅当输入所指定的异常组中任一标志已被引发时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_testFlags(int x);
```

### testSavedFlags

说明：当且仅当输入 y 所指定的异常组中任一标志在 x 中已被引发时，该函数返回 1，否则返回 0。

调用接口：

```c
int __binary_testSavedFlags(int x, int y);
```

### restoreFlags

说明：该函数将标志恢复为 x 所表示的状态。

调用接口：

```c
void __binary_restoreFlags(int x);
```

### saveFlags

说明：该函数返回所有状态标志状态的表示。

调用接口：

```c
int __binary_saveFlags(void);
```

### getBinaryRoundingDirection

说明：该函数返回表示当前所用舍入方向的整数。

| 值 | 异常名称 |
| --- | --- |
| 0 | __BFP754_ROUND_TO_NEAREST_EVEN |
| 1 | __BFP754_ROUND_TOWARD_POSITIVE |
| 2 | __BFP754_ROUND_TOWARD_NEGATIVE |
| 3 | __BFP754_ROUND_TOWARD_ZERO |

调用接口：

```c
int __binary_getBinaryRoundingDirection(void);
```

<!-- ==== PAGE 579 ==== -->
### setBinaryRoundingDirection

说明：该函数根据输入整数设置舍入方向。

调用接口：

```c
void __binary_setBinaryRoundingDirection(int x);
```

### saveModes

说明：该函数保存所有动态可指定模式的值。

调用接口：

```c
int __binary_saveModes(void);
```

注意：saveModes 的行为与 getBinaryRoundingDirection 相同，因为舍入模式是唯一受支持的动态可指定模式。

### restoreModes

说明：该函数将所有动态可指定模式的值恢复为输入值。

调用接口：

```c
int __binary_restoreModes(void);
```

注意：restoreModes 的行为与 setBinaryRoundingDirection 相同，因为舍入模式是唯一受支持的动态可指定模式。

### defaultMode

说明：该函数将所有动态可指定模式的值设置为默认值。

调用接口：

```c
void __binary_defaultMode(void);
```

注意：defaultMode 将舍入方向属性设置为 roundTiesToEven，因为舍入模式是唯一受支持的动态可指定模式。

## Intel's Numeric String Conversion Library（Intel 数字字符串转换库）

Intel 数字字符串转换库（Numeric String Conversion Library）libistrconv 提供了一系列用于在 ASCII 字符串与 C 数据类型之间进行转换的例程，这些例程针对性能进行了优化。

#### 产品与性能信息（Product and Performance Information）

性能因用途、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通知修订版 #20201201

<!-- ==== PAGE 580 ==== -->
## Use Intel's Numeric String Conversion Library（使用 Intel 数字字符串转换库）

Intel 数字字符串转换库 libistrconv 提供了一系列用于在 ASCII 字符串与 C 数据类型之间进行转换的例程，这些例程针对性能进行了优化。istrconv.h 头文件声明了库函数的原型（prototypes）。

在 Linux* 平台上，您可以将 libistrconv 库链接为静态库或共享库。在 Windows* 平台上，您只能将 libistrconv 链接为静态库。

### Use Intel's Numeric String Conversion Library（使用 Intel 数字字符串转换库）

要使用 libistrconv 库，请在程序中包含头文件 istrconv.h。

考虑以下演示如何在该库的辅助下于字符串与浮点数据类型之间进行转换的 conv.c 示例文件。

```c
// conv.c 
#include <stdio.h> 
#include <istrconv.h> 
#define LENGTH 20 
int main() {
 const char pi[] = "3.14159265358979323";
 char s[LENGTH];
 int prec;
 float fx;
 double dx;
 printf("PI: %s\n", pi);
 printf("single-precision\n");
 fx = __IML_string_to_float(pi, NULL);
 prec = 6;
 __IML_float_to_string(s, LENGTH, prec, fx);
 printf("prec: %2d, val: %s\n", prec, s);
 printf("double-precision\n");
 dx = __IML_string_to_double(pi, NULL);
 prec = 15;
 __IML_double_to_string(s, LENGTH, prec, dx);
 printf("prec: %2d, val: %s\n", prec, s);    
 return 0; 
}
```

要使用 Intel 数字字符串转换库（libistrconv）编译 conv.c 文件，请使用以下命令之一。有关所有可用的编译器和驱动程序的信息，请参阅「调用编译器」（Invoke the Compiler）。

**Linux**

```bash
icpx conv.c –libistrconv
```

**Windows**

```bash
icx conv.c libistrconv.lib
```

编译此示例并运行程序后，您应得到以下结果：

```
PI: 3.14159265358979323 
single-precision        
prec: 6, val: 3.14159 
double-precision        
prec: 15, val: 3.14159265358979
```

<!-- ==== PAGE 581 ==== -->
## Integer Conversion Functions Optimized with SSE4.2 Instructions（使用 SSE4.2 指令优化的整数转换函数）

以下整数转换函数使用 SSE4.2 字符串处理指令进行了优化，以获得更好的性能：

- __IML_int_to_string
- __IML_uint_to_string
- __IML_int64_to_string
- __IML_uint64_to_string
- __IML_i_to_str
- __IML_u_to_str
- __IML_ll_to_str
- __IML_ull_to_str
- __IML_string_to_int
- __IML_string_to_uint
- __IML_string_to_int64
- __IML_string_to_uint64
- __IML_str_to_i
- __IML_str_to_u
- __IML_str_to_ll
- __IML_str_to_ull

在以下情况下可以部署这些函数的 SSE4.2 优化版本：

- 在 post-SSE4.2 处理器上通过 Intel 运行时处理器调度（runtime processor dispatching）自动使用
- 通过在包含 `<istrconv.h>` 的 C 预处理器中定义「__SSE4_2__」宏直接调用

在以下情况下可以部署这些函数的通用版本：

- 在 pre-SSE4.2 处理器上通过 Intel 运行时处理器调度自动使用
- 通过在函数名后添加 _generic 后缀直接调用

这些函数的 SSE4.2 优化版本将字符串直接在内存与 XMM 寄存器之间移动，以最大限度地提高性能。这些函数不会覆盖边界之外的内存；但是，当紧随字符串之后的内存位置未分配或不可访问时，这可能会引入内存访问违规（memory access violation）。担心潜在内存访问违规的用户应改用通用版本。

## Function List（函数列表）

本主题列出了 Intel 数字字符串转换库（libistrconv）的函数。

### Routines to Convert Floating-point Numbers to ASCII Strings（将浮点数转换为 ASCII 字符串的例程）

Intel 数字字符串转换库支持以下函数，用于将浮点数 x 以各种格式转换为字符串 s，其中 l 表示允许完整转换的格式化字符串的长度（不包括空终止符）。

#### __IML_float_to_string、__IML_double_to_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*g, p, x) 类似，其中 p 指定定点或指数计数法格式中的最大有效数字位数。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_float_to_string(char * s, size_t n, int p, float x);
int __IML_double_to_string(char * s, size_t n, int p, double x);
```

#### __IML_float_to_string_f、__IML_double_to_string_f

<!-- ==== PAGE 582 ==== -->
说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*f, p, x) 类似，其中 p 指定定点计数法格式中小数点后的位数。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_float_to_string_f(char * s, size_t n, int p, float x);
int __IML_double_to_string_f(char * s, size_t n, int p, double x);
```

#### __IML_float_to_string_e、__IML_double_to_string_e

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*e, p, x) 类似，其中 p 指定指数计数法格式中小数点后的位数。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_float_to_string_e(char * s, size_t n, int p, float x);
int __IML_double_to_string_e(char * s, size_t n, int p, double x);
```

#### __IML_f_to_str、__IML_d_to_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*g, p, x) 类似，其中 p 指定定点或指数计数法格式中的最大有效数字位数。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_f_to_str(char * s, size_t n, int p, float x);
int __IML_d_to_str(char * s, size_t n, int p, double x);
```

#### __IML_f_to_str_f、__IML_d_to_str_f

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*f, p, x) 类似，其中 p 指定定点计数法格式中小数点后的位数。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_f_to_str_f(char * s, size_t n, int p, float x);
int __IML_d_to_str_f(char * s, size_t n, int p, double x);
```

#### __IML_f_to_str_e、__IML_d_to_str_e

说明：这些函数与 stdio.h 中的 snprintf(s, n, %.*e, p, x) 类似，其中 p 指定指数计数法格式中小数点后的位数。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_f_to_str_e(char * s, size_t n, int p, float x);
```

<!-- ==== PAGE 583 ==== -->
```c
int __IML_d_to_str_e(char * s, size_t n, int p, double x);
```

### Routines to Convert Integers to ASCII Strings（将整数转换为 ASCII 字符串的例程）

Intel 数字字符串转换库支持以下函数，用于将整数 x 转换为字符串 s，其中 l 表示允许完整转换的格式化字符串的长度（不包括空终止符）。

#### __IML_int_to_string、__IML_uint_to_string、__IML_int64_to_string、__IML_uint64_to_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[d|u|lld|llu], x) 类似。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_int_to_string(char * s, size_t n, int x);
int __IML_uint_to_string(char * s, size_t n, unsigned int x);
int __IML_int64_to_string(char * s, size_t n, long long x);
int __IML_uint64_to_string(char * s, size_t n, unsigned long long x);
```

#### __IML_int_to_oct_string、__IML_uint_to_oct_string、__IML_int64_to_oct_string、__IML_uint64_to_oct_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[o|llo], x) 类似。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_int_to_oct_string(char * s, size_t n, int x);
int __IML_uint_to_oct_string(char * s, size_t n, unsigned int x);
int __IML_int64_to_oct_string(char * s, size_t n, long long x);
int __IML_uint64_to_oct_string(char * s, size_t n, unsigned long long x);
```

#### __IML_int_to_hex_string、__IML_uint_to_hex_string、__IML_int64_to_hex_string、__IML_uint64_to_hex_string

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[x|llx], x) 类似。如果 n 为零，则不写入任何内容，s 可以是空指针。超出第 (n-1) 个字符的输出字符被丢弃，并在末尾追加一个空字符。成功时返回 l；否则结果未定义。

调用接口：

```c
int __IML_int_to_hex_string(char * s, size_t n, int x);
int __IML_uint_to_hex_string(char * s, size_t n, unsigned int x);
int __IML_int64_to_hex_string(char * s, size_t n, long long x);
int __IML_uint64_to_hex_string(char * s, size_t n, unsigned long long x);
```

#### __IML_i_to_str、__IML_u_to_str、__IML_ll_to_str、__IML_ull_to_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[d|u|lld|llu], x) 类似。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l，否则结果未定义。

<!-- ==== PAGE 584 ==== -->
调用接口：

```c
int __IML_i_to_str(char * s, size_t n, int x);
int __IML_u_to_str(char * s, size_t n, unsigned int x);
int __IML_ll_to_str(char * s, size_t n, long long x);
int __IML_ull_to_str(char * s, size_t n, unsigned long long x);
```

#### __IML_i_to_oct_str、__IML_u_to_oct_str、__IML_ll_to_oct_str、__IML_ull_to_oct_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[o|llo], x) 类似。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l，否则结果未定义。

调用接口：

```c
int __IML_i_to_oct_str(char * s, size_t n, int x);
int __IML_u_to_oct_str(char * s, size_t n, unsigned int x);
int __IML_ll_to_oct_str(char * s, size_t n, long long x);
int __IML_ull_to_oct_str(char * s, size_t n, unsigned long long x);
```

#### __IML_i_to_hex_str、__IML_u_to_hex_str、__IML_ll_to_hex_str、__IML_ull_to_hex_str

说明：这些函数与 stdio.h 中的 snprintf(s, n, %[x|llx], x) 类似。如果 l < n，则所有输出字符都存储到 s 中，末尾带一个空终止符。否则，超出第 n 个字符的输出字符被丢弃，且末尾不追加空字符。如果 n 为零，则不写入任何内容，s 可以是空指针。成功时返回 l，否则结果未定义。

调用接口：

```c
int __IML_i_to_hex_str(char * s, size_t n, int x);
int __IML_u_to_hex_str(char * s, size_t n, unsigned int x);
int __IML_ll_to_hex_str(char * s, size_t n, long long x);
int __IML_ull_to_hex_str(char * s, size_t n, unsigned long long x);
```

### Routines to Convert ASCII Strings to Floating-point Numbers（将 ASCII 字符串转换为浮点数的例程）

Intel 数字字符串转换库支持以下函数，用于将十进制字符串 s 的初始部分转换为浮点数 x。如果无法进行任何转换，则返回零。如果正确值超出返回类型的范围，则返回加号（+）或减号（-）的 HUGE_VALF、HUGE_VAL 或 HUGE_VALL，并将宏 ERANGE 的值存储到 errno 中。

#### __IML_string_to_float、__IML_string_to_double、__IML_string_to_long_double

说明：这些函数与 stdlib.h 中的 strtof(nptr, endptr)、strtod(nptr, endptr) 和 strtold(nptr, endptr) 类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
float __IML_string_to_float(const char * nptr, char ** endptr);
double __IML_string_to_double(const char * nptr, char ** endptr);
long double __IML_string_to_long_double(const char * nptr, char ** endptr);
```

#### __IML_str_to_f、__IML_str_to_d、__IML_str_to_ld

<!-- ==== PAGE 585 ==== -->
说明：这些函数将有效数（significand）字符串的前 n 位十进制数字乘以 10 的指数次方（exponent），将结果作为浮点数返回。endptr 指向存储有效数末尾部分的对象（前提是 endptr 不是空指针）。

调用接口：

```c
float __IML_str_to_f(const char * significand, size_t n, int exponent, char ** endptr);
double __IML_str_to_d(const char * significand, size_t n, int exponent, char ** endptr);
long double __IML_str_to_ld(const char * significand, size_t n, int exponent, char ** endptr);
```

### Routines to Convert ASCII Strings to Integers（将 ASCII 字符串转换为整数的例程）

Intel 数字字符串转换库支持以下函数，用于将字符串 s 的初始部分转换为整数 x。如果无法进行任何转换，则返回零。如果正确值超出返回类型的范围，则返回 INT_MIN、INT_MAX、UINT_MAX、LLONG_MIN、LLONG_MAX、ULLONG_MAX，并将宏 ERANGE 的值存储到 errno 中。

#### __IML_string_to_int、__IML_string_to_uint、__IML_string_to_int64、__IML_string_to_uint64

说明：这些函数与 stdlib.h 中的 ([unsigned] int)strto[u]l(nptr, endptr, 10) 和 strto[u]ll(nptr, endptr, 10) 函数类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
int __IML_string_to_int(const char * nptr, char ** endptr);
unsigned int __IML_string_to_uint(const char * nptr, char ** endptr);
long long __IML_string_to_int64(const char * nptr, char ** endptr);
unsigned long long __IML_string_to_uint64(const char * nptr, char ** endptr);
```

#### __IML_oct_string_to_int、__IML_oct_string_to_uint、__IML_oct_string_to_int64、__IML_oct_string_to_uint64

说明：这些函数与 stdlib.h 中的 ([unsigned] int)strto[u]l(nptr, endptr, 8) 和 strto[u]ll(nptr, endptr, 8) 函数类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
int __IML_oct_string_to_int(const char * nptr,char ** endptr);
unsigned int __IML_oct_string_to_uint(const char * nptr,char ** endptr);
long long __IML_oct_string_to_int64(const char * nptr,char ** endptr);
unsigned long long __IML_oct_string_to_uint64(const char * nptr,char ** endptr);
```

#### __IML_hex_string_to_int、__IML_hex_string_to_uint、__IML_hex_string_to_int64、__IML_hex_string_to_uint64

说明：这些函数与 stdlib.h 中的 ([unsigned] int)strto[u]l(nptr, endptr, 16) 和 strto[u]ll(nptr, endptr, 16) 函数类似，其中当 endptr 不是空指针时，它指向存储 nptr 末尾部分的对象。

调用接口：

```c
int __IML_hex_string_to_int(const char * nptr,char ** endptr);
unsigned int __IML_hex_string_to_uint(const char * nptr,char ** endptr);
long long __IML_hex_string_to_int64(const char * nptr,char ** endptr);
unsigned long long __IML_hex_string_to_uint64(const char * nptr,char ** endptr);
```
