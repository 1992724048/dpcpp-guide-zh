<!-- ==== PAGE 526 ==== -->

| 运算符 | 对应内建函数 | I64vec 2 | I32vec 4 | I16vec 8 | I8vec16 |
| --- | --- | --- | --- | --- | --- |
| +, += | `_mm_add_[x]` | epi64 | epi32 | epi16 | epi8 |
| -, -= | `_mm_sub_[x]` | epi64 | epi32 | epi16 | epi8 |
| *, *= | `_mm_mullo_[x]` | N/A | N/A | epi16 | N/A |
| /, /= | `_mm_div_[x]` | N/A | N/A | N/A | N/A |
| mul_high | `_mm_mulhi_[x]` | N/A | N/A | epi16 | N/A |
| mul_add | `_mm_madd_[x]` | N/A | N/A | epi16 | N/A |
| sqrt | `_mm_sqrt_[x]` | N/A | N/A | N/A | N/A |
| rcp | `_mm_rcp_[x]` | N/A | N/A | N/A | N/A |
| rcp_nr | `_mm_rcp_[x]`<br>`_mm_add_[x]`<br>`_mm_sub_[x]`<br>`_mm_mul_[x]` | N/A | N/A | N/A | N/A |
| rsqrt | `_mm_rsqrt_[x]` | N/A | N/A | N/A | N/A |
| rsqrt_nr | `_mm_rsqrt_[x]`<br>`_mm_sub_[x]`<br>`_mm_mul_[x]` | N/A | N/A | N/A | N/A |

**Part 2**

| 运算符 | 对应内建函数 | I32vec 2 | I16vec 4 | I8vec8 | F64vec 2 | F32vec 4 | F32vec 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| +, += | `_mm_add_[x]` | pi32 | pi16 | pi8 | pd | ps | ss |
| -, -= | `_mm_sub_[x]` | pi32 | pi16 | pi8 | pd | ps | ss |
| *, *= | `_mm_mullo_[x]` | N/A | pi16 | N/A | pd | ps | ss |
| /, /= | `_mm_div_[x]` | N/A | N/A | N/A | pd | ps | ss |
| mul_high | `_mm_mulhi_[x]` | N/A | pi16 | N/A | N/A | N/A | N/A |
| mul_add | `_mm_madd_[x]` | N/A | pi16 | N/A | N/A | N/A | N/A |
| sqrt | `_mm_sqrt_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rcp | `_mm_rcp_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rcp_nr | `_mm_rcp_[x]`<br>`_mm_add_[x]`<br>`_mm_sub_[x]`<br>`_mm_mul_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rsqrt | `_mm_rsqrt_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rsqrt_nr | `_mm_rsqrt_[x]`<br>`_mm_sub_[x]`<br>`_mm_mul_[x]` | N/A | N/A | N/A | pd | ps | ss |

<!-- ==== PAGE 527 ==== -->

## 移位运算（Shift Operations）

**Part 1**

| 运算符 | 对应内建函数 | I128vec1 | I64vec 2 | I32vec 4 | I16vec 8 | I8vec16 |
| --- | --- | --- | --- | --- | --- | --- |
| >>, >>= | `_mm_srl_[x]`<br>`_mm_srli_[x]`<br>`_mm_sra__[x]`<br>`_mm_srai_[x]` | N/A<br>N/A<br>N/A<br>N/A | epi64<br>epi64<br>N/A<br>N/A | epi32<br>epi32<br>epi32<br>epi32 | epi16<br>epi16<br>epi16<br>epi16 | N/A<br>N/A<br>N/A<br>N/A |
| <<, <<= | `_mm_sll_[x]`<br>`_mm_slli_[x]` | N/A<br>N/A | epi64<br>epi64 | epi32<br>epi32 | epi16<br>epi16 | N/A<br>N/A |

**Part 2**

| 运算符 | 对应内建函数 | I64vec 1 | I32vec 2 | I16vec 4 | I8vec8 |
| --- | --- | --- | --- | --- | --- |
| >>, >>= | `_mm_srl_[x]`<br>`_mm_srli_[x]`<br>`_mm_sra__[x]`<br>`_mm_srai_[x]` | si64<br>si64<br>N/A<br>N/A | pi32<br>pi32<br>pi32<br>pi32 | pi16<br>pi16<br>pi16<br>pi16 | N/A<br>N/A<br>N/A<br>N/A |
| <<, <<= | `_mm_sll_[x]`<br>`_mm_slli_[x]` | si64<br>si64 | pi32<br>pi32 | pi16<br>pi16 | N/A<br>N/A |

<!-- ==== PAGE 528 ==== -->

## 比较运算（Comparison Operations）

**Part 1**

| 运算符 | 对应内建函数 | I32vec 4 | I16vec 8 | I8vec16 | I32vec 2 | I16vec 4 | I8vec8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cmpeq | `_mm_cmpeq_[x]` | epi32 | epi16 | epi8 | pi32 | pi16 | pi8 |
| cmpneq | `_mm_cmpeq_[x]`<br>`_mm_andnot_[y]*` | epi32<br>si128 | epi16<br>si128 | epi8<br>si128 | pi32<br>si64 | pi16<br>si64 | pi8<br>si64 |
| cmpgt | `_mm_cmpgt_[x]` | epi32 | epi16 | epi8 | pi32 | pi16 | pi8 |
| cmpge | `_mm_cmpge_[x]`<br>`_mm_andnot_[y]*` | epi32<br>si128 | epi16<br>si128 | epi8<br>si128 | pi32<br>si64 | pi16<br>si64 | pi8<br>si64 |
| cmplt | `_mm_cmplt_[x]` | epi32 | epi16 | epi8 | pi32 | pi16 | pi8 |
| cmple | `_mm_cmple_[x]`<br>`_mm_andnot_[y]*` | epi32<br>si128 | epi16<br>si128 | epi8<br>si128 | pi32<br>si64 | pi16<br>si64 | pi8<br>si64 |
| cmpngt | `_mm_cmpngt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| cmpnge | `_mm_cmpnge_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| cmpnlt | `_mm_cmpnlt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| cmpnle | `_mm_cmpnle_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

**Part 2**

| 运算符 | 对应内建函数 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- |
| cmpeq | `_mm_cmpeq_[x]` | pd | ps | ss |
| cmpneq | `_mm_cmpeq_[x]`<br>`_mm_andnot_[y]*` | pd | ps | ss |
| cmpgt | `_mm_cmpgt_[x]` | pd | ps | ss |
| cmpge | `_mm_cmpge_[x]`<br>`_mm_andnot_[y]*` | pd | ps | ss |
| cmplt | `_mm_cmplt_[x]` | pd | ps | ss |
| cmple | `_mm_cmple_[x]`<br>`_mm_andnot_[y]*` | pd | ps | ss |
| cmpngt | `_mm_cmpngt_[x]` | pd | ps | ss |
| cmpnge | `_mm_cmpnge_[x]` | pd | ps | ss |
| cmpnlt | `_mm_cmpnlt_[x]` | pd | ps | ss |
| cmpnle | `_mm_cmpnle_[x]` | pd | ps | ss |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

<!-- ==== PAGE 529 ==== -->

## 条件选择运算（Conditional Select Operations）

**Part 1**

| 运算符 | 对应内建函数 | I32vec 4 | I16vec 8 | I8vec16 | I32vec 2 | I16vec 4 | I8vec8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| select_eq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_neq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_gt | `_mm_cmpgt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_ge | `_mm_cmpge_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_lt | `_mm_cmplt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_le | `_mm_cmple_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | epi32<br>si128<br>si128<br>si128 | epi16<br>si128<br>si128<br>si128 | epi8<br>si128<br>si128<br>si128 | pi32<br>si64<br>si64<br>si64 | pi16<br>si64<br>si64<br>si64 | pi8<br>si64<br>si64<br>si64 |
| select_ngt | `_mm_cmpgt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| select_nge | `_mm_cmpge_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| select_nlt | `_mm_cmplt_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |
| select_nle | `_mm_cmple_[x]` | N/A | N/A | N/A | N/A | N/A | N/A |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

**Part 2**

| 运算符 | 对应内建函数 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- |
| select_eq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_neq | `_mm_cmpeq_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_gt | `_mm_cmpgt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_ge | `_mm_cmpge_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_lt | `_mm_cmplt_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_le | `_mm_cmple_[x]`<br>`_mm_and_[y]`<br>`_mm_andnot_[y]*`<br>`_mm_or_[y]` | pd | ps | ss |
| select_ngt | `_mm_cmpgt_[x]` | pd | ps | ss |
| select_nge | `_mm_cmpge_[x]` | pd | ps | ss |
| select_nlt | `_mm_cmplt_[x]` | pd | ps | ss |
| select_nle | `_mm_cmple_[x]` | pd | ps | ss |

* 注意：`_mm_andnot_[y]` 内建函数不适用于 fvec 类。

<!-- ==== PAGE 530 ==== -->

## 打包与解包运算（Packing and Unpacking Operations）

**Part 1**

| 运算符 | 对应内建函数 | I64vec 2 | I32vec 4 | I16vec 8 | I8vec16 | I32vec 2 |
| --- | --- | --- | --- | --- | --- | --- |
| unpack_high | `_mm_unpackhi_[x]` | epi64 | epi32 | epi16 | epi8 | pi32 |
| unpack_low | `_mm_unpacklo_[x]` | epi64 | epi32 | epi16 | epi8 | pi32 |
| pack_sat | `_mm_packs_[x]` | N/A | epi32 | epi16 | N/A | pi32 |
| packu_sat | `_mm_packus_[x]` | N/A | N/A | epi16 | N/A | N/A |
| sat_add | `_mm_adds_[x]` | N/A | N/A | epi16 | epi8 | N/A |
| sat_sub | `_mm_subs_[x]` | N/A | N/A | epi16 | epi8 | N/A |

<!-- ==== PAGE 531 ==== -->

**Part 2**

| 运算符 | 对应内建函数 | I16vec 4 | I8vec8 | F64vec 2 | F32vec 4 | F32vec 1 |
| --- | --- | --- | --- | --- | --- | --- |
| unpack_high | `_mm_unpackhi_[x]` | pi16 | pi8 | pd | ps | N/A |
| unpack_low | `_mm_unpacklo_[x]` | pi16 | pi8 | pd | ps | N/A |
| pack_sat | `_mm_packs_[x]` | pi16 | N/A | N/A | N/A | N/A |
| packu_sat | `_mm_packus_[x]` | pu16 | N/A | N/A | N/A | N/A |
| sat_add | `_mm_adds_[x]` | pi16 | pi8 | pd | ps | ss |
| sat_sub | `_mm_subs_[x]` | pi16 | pi8 | pi16 | pi8 | pd |

## 转换运算（Conversions Operations）

转换操作只能使用内建函数来执行。没有为实现这些内建函数对应实现任何类。

| 运算符 | 对应内建函数 |
| --- | --- |
| F64vec2ToInt | `_mm_cvttsd_si32` |
| F32vec4ToF64vec2 | `_mm_cvtps_pd` |
| F64vec2ToF32vec4 | `_mm_cvtpd_ps` |
| IntToF64vec2 | `_mm_cvtsi32_sd` |
| F32vec4ToInt | `_mm_cvtt_ss2si` |
| F32vec4ToIs32vec2 | `_mm_cvttps_pi32` |
| IntToF32vec4 | `_mm_cvtsi32_ss` |
| Is32vec2ToF32vec4 | `_mm_cvtpi32_ps` |

<!-- ==== PAGE 532 ==== -->

## 编程示例（Programming Example）

此示例程序使用 F32vec4 类对二十个元素的浮点数组的元素求平均值。

```
//Include Intel® Streaming SIMD Extension (Intel® SSE) Class Definitions
 #include <fvec.h>
//Shuffle any two single precision floating point from a 
//into low two SP FP and shuffle any two SP FP from b 
//into high two SP FP of destination
 
#define SHUFFLE(a,b,i) (F32vec4)_mm_shuffle_ps(a,b,i) 
#include <stdio.h> 
#define SIZE 20
//Global variables
 float result; 
_MM_ALIGN16 float array[SIZE];
//***************************************************** 
// Function: Add20ArrayElements 
// Add all the elements of a twenty element array 
//*****************************************************
void Add20ArrayElements (F32vec4 *array, float *result) {
   F32vec4 vec0, vec1;
   vec0 = _mm_load_ps ((float *) array); // Load array's first four floats
   //*****************************************************
   // Add all elements of the array, four elements at a time
   //******************************************************
   vec0 += array[1]; // Add elements 5-8
   vec0 += array[2]; // Add elements 9-12
   vec0 += array[3]; // Add elements 13-16
   vec0 += array[4]; // Add elements 17-20
   //*****************************************************
   // There are now four partial sums.
   // Add the two lowers to the two raises,
   // then add those two results together
   //*****************************************************
   vec1 = SHUFFLE(vec1, vec0, 0x40);
   vec0 += vec1;
   vec1 = SHUFFLE(vec1, vec0, 0x30);
   vec0 += vec1;
   vec0 = SHUFFLE(vec0, vec0, 2);
   _mm_store_ss (result, vec0); // Store the final sum 
} 
int main(int argc, char *argv[]) {
   int i;
 
//Initialize the array
   for (i=0; i < SIZE; i++) { array[i] = (float) i; }
//Call function to add all array elements
   Add20ArrayElements ((F32vec4 *)array, &result);
//Print average array element value
```

<!-- ==== PAGE 533 ==== -->

```
   printf ("Average of all array values = %f\n", result/20.);
   printf ("The correct answer is %f\n\n\n", 9.5);
   return 0; 
}
```

## Intel 的 valarray 实现（Intel's valarray Implementation）

Intel® oneAPI DPC++/C++ 编译器为 C++ 标准 STL 的 valarray 容器提供了专用的一维 valarray 操作的高性能实现。

标准 C++ valarray 模板包含用于高性能计算的数组/向量操作。这些操作旨在利用并行性等高性能硬件特性，从而获得性能优势。

Intel 的 valarray 实现使用 Intel® 集成性能基元（Intel® Integrated Performance Primitives，Intel® IPP），它是产品的一部分。安装产品时请选择 Intel® IPP。

valarray 实现包含一个替换头文件 `<valarray>`，它为以下运算符和类型提供专用、高性能的实现：

| 运算符 | 类型 |
| --- | --- |
| abs、acos、acosh、asin、asinh、atan、atan2、atanh、cbrt、cdfnorm、ceil、cos、cosh、erf、erfc、erfinv、exp、expm1、floor、hypot、inv、invcbrt、invsqrt、ln、log、log10、log1p、nearbyint、pow、pow2o3、pow3o2、powx、rint、round、sin、sinh、sqrt、tan、tanh、trunk | float、double |
| add、conj、div、mul、mulbyconj、mul、sub | Ipp32fc、Ipp64fc |
| 加法、减法、除法、乘法 | float、double |
| 按位或、按位与、按位异或 | （全部无符号）char、short、int |
| min、max、sum | signed 或 short/signed int、float、double |

### 在源代码中使用 valarray（Use valarray in Source Code）

valarray 不适用于 SYCL。

Intel 的 valarray 实现允许您声明大型数组以进行并行处理。改进的 valarray 实现与调用 Intel® IPP 库（属于 Intel® IPP 的一部分）相关联。

要在源代码中使用 valarray，请包含 valarray 头文件 `<valarray>`。`<valarray>` 头文件位于路径 `<installdir>/perf_header` 下。

以下示例展示了通过 Intel 的 valarray 实现特化的 valarray 加法运算（+）：

```
#include <valarray>
void test( )
{
    std::valarray<float> vi(N), va(N);
    …
    vi = vi + va;  //array addition
    …
}
```

<!-- ==== PAGE 534 ==== -->

**注意：** 要使用包含所有 CPU 特定优化版本的库代码的静态合并库，您需要在任何 Intel® IPP 调用之前先调用 ippStaticInit 函数。这可以确保在运行时自动分派到适用于 Intel® 处理器的库代码版本，以及适用于非 Intel 处理器的通用版本库代码。如果您不先调用 ippStaticInit，合并库将使用代码的通用实例。如果您使用的是库的动态版本，则无需调用 ippStaticInit。

### 编译 valarray 源代码（Compiling valarray Source Code）

要编译您的 valarray 源代码，需要使用编译器选项 `/Quse-intel-optimized-headers`（Windows）或 `-use-intel-optimized-headers`（Linux），以包含所需的 valarray 头文件和所有必要的 Intel® IPP 库文件。

以下示例说明了如何编译和链接程序，以包含 Intel valarray 替换头文件并与 Intel® IPP 库链接。有关详细信息，请参阅 Intel® IPP 文档。

在以下示例中，合并库使用包含所有 CPU 特定变体库代码的静态库。

#### Linux 示例（Linux Examples）

以下命令行在基于 Intel® 64 架构、运行 Linux 的系统上执行一步编译：

```bash
icpx -use-intel-optimized-headers source.cpp
```

以下命令行在基于 Intel® 64 架构、运行 Linux 的系统上执行分离的编译和链接步骤：

so（动态）：

```bash
icpx -use-intel-optimized-headers -c source.cpp
icpx source.o -use-intel-optimized-headers -shared-intel
```

合并（静态）：

```bash
icpx -use-intel-optimized-headers -c source.cpp
icpx source.o -use-intel-optimized-headers
```

#### Windows 示例（Windows Examples）

以下命令示例在运行 Windows 的系统上执行一步编译：

```bash
icx /Quse-intel-optimized-headers source.cpp
```

以下命令示例在运行 Windows 的系统上执行分离的编译和链接步骤：

DLL（动态）：

```bash
icx /Quse-intel-optimized-headers /c source.cpp
icx source.obj /Quse-intel-optimized-headers
```

合并（静态）：

```bash
icx /Quse-intel-optimized-headers /Qipp-link:static /c source.cpp
icx source.obj /Quse-intel-optimized-headers /Qipp-link:static
```

<!-- ==== PAGE 535 ==== -->

## 产品与性能信息（Product and Performance Information）

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

## Intel 面向 Windows 的 C++ 异步 I/O 扩展（Intel's C++ Asynchronous I/O Extensions for Windows）

Intel 的 C/C++ 异步输入/输出（Intel's C/C++ AIO）扩展与库函数或类类似，可以通过以异步模式执行 I/O 操作来提高 C/C++ 应用程序的性能。这些扩展发起 I/O 操作后立即恢复正常任务，而 I/O 操作则并行执行。

Intel 的 C/C++ AIO 库函数和模板类在 libicaio.lib 库中实现。该库随 Intel® oneAPI DPC++/C++ 编译器包一起提供，并安装到公共目录：`<install-dir>/lib`。

### Intel 的 C/C++ 异步 I/O 扩展的类型（Types of Intel's C/C++ Asynchronous I/O Extensions）

Intel 的 C/C++ 异步 I/O 扩展包括以下内容：

- 异步 I/O 库：一组基于 POSIX 的异步 I/O 库函数，支持 Windows 操作系统，适用于以 C/C++ 语言编写的应用程序。接口文件为 aio.h。
- 异步 I/O 模板类：一个 asych_class 模板类，支持 Windows 操作系统，适用于以 C++ 语言编写的应用程序。该模板类可用于在标准模板库（STL）的流类中引入 I/O 操作的异步执行。接口文件为 aiostream.h。

### Intel 面向 Windows 的 C++ 异步 I/O 库（Intel's C++ Asynchronous I/O Library for Windows）

Intel 的 C/C++ 异步 I/O（AIO）库在 Windows 上的实现与 POSIX AIO 库在 Linux 上的实现类似。

Intel 的 C/C++ AIO Windows 实现与标准 POSIX AIO 实现之间的差异如下所列：

- 对于 struct aiocb：
  - Windows 兼容类型 HANDLE 取代了用于文件描述符 aio_fildes 的 POSIX AIO 类型 unsigned int。
  - 类型 intptr_t 取代了 POSIX AIO 类型 ssize_t 和 __off_t。
  - 指定信号事件描述符的结构 struct sigevent 与 POSIX AIO 库的 Linux 实现类似。它与 Linux 实现的不同之处在于：
    - 支持信号通知和线程回调的非通知。
    - 不支持 AIO 操作完成时的信号通知。
- 对于已为 Linux/Unix 编写并移植到 Windows 的程序来说，这一点成立——这些程序在未于 aiocb 结构中设置处理器名称的情况下设置 AIO 完成处理器。由于 Windows 中支持信号的方式，这一点无法实现。对于新应用程序或移植现有应用程序，您应在调用 aio_read 或 aio_write 例程之前设置处理器的名称。例如：

```
static void aio_CompletionRoutine(sigval_t sigval)
{
    // … code …
}
… code …
```

<!-- ==== PAGE 536 ==== -->

```
my_aio.aio_sigevent.sigev_notify          = SIGEV_THREAD;
my_aio.aio_sigevent.sigev_notify_function = aio_CompletionRoutine;
```

**注意：** POSIX AIO 库和 Microsoft SDK 提供相似的 AIO 函数。POSIX AIO 函数与基于 Windows 的 AIO 函数之间的主要区别在于，POSIX 允许您对任何文件执行 AIO 操作，而 Windows 仅对标记了 FILE_FLAG_OVERLAPPED 的文件执行 AIO 操作。

下面列出的 Intel 异步 I/O 库函数均基于 POSIX AIO 函数。它们在 aio.h 文件中定义。

### aio_read

执行异步读操作。

**语法：**

```c
int aio_read(struct aiocb *aiocbp);
```

**说明：**

aio_read() 函数请求执行异步读操作，调用函数 `"ReadFile(hFile, lpBuffer, nNumberOfBytesToRead, lpNumberOfBytesRead, NULL);"` 其中，

- hFile 由 aiocbp->aio_fildes 给出
- lpBuffer 由 aiocbp->aio_buf 给出
- nNumberOfBytesToRead 由 aiocbp->aio_nbytes 给出

使用函数 aio_return() 检索 lpNumberOfBytesRead 中实际读取的字节数。

使用扩展 `aiocb->aio_offset == (intptr_t)-1` 可在最后一条读取记录之后开始读操作。此扩展避免了额外的文件定位并提高了性能。

**返回值：**

- 0：成功
- -1：出错

要获得正确的错误代码，请使用 errno。要获得异步读操作期间发生的错误，请使用 aio_error() 函数。

**另请参阅：**

- aio_read() 的示例代码（Example Code for aio_read()）

### aio_write

执行异步写操作。

**语法：**

```c
int aio_write(struct aiocb *aiocbp);
```

**说明：**

aio_write() 函数请求执行异步写操作，调用函数 `"WriteFile(hFile, lpBuffer, nNumberOfBytesToWrite, lpNumberOfBytesWritten, NULL);"` 其中，

<!-- ==== PAGE 537 ==== -->

- hFile 由 aiocbp->aio_fildes 给出
- lpBuffer 由 aiocbp->aio_buf 给出
- nNumberOfBytesToWrite 由 aiocbp->aio_nbytes 给出

使用函数 aio_return() 检索 lpNumberOfBytesWritten 中实际写入的字节数。

使用扩展 `aiocb->aio_offset == (intptr_t)-1` 可在最后一条写入记录之后开始写操作。此扩展避免了额外的文件定位并提高了性能。

**返回值：**

- 0：成功
- -1：出错

要获得正确的错误代码，请使用 errno。要获得异步写操作期间发生的错误，请使用 aio_error() 函数。

**另请参阅：**

- aio_write() 的示例代码（Example Code for aio_write()）

### aio_read 与 aio_write 函数示例（Example for aio_read and aio_write Functions）

该示例说明了与同步 I/O 使用相比，异步 I/O 使用带来的性能提升。在示例中，5.6 MB 的数据与主程序计算（两个向量的标量乘法并进行一些归一化）异步写入。

#### 执行标量乘法的 C 源文件（C-source File Executing a Scalar Multiplication）

```
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
 
double do_compute(double A, double B, int arr_len)
{
  int i;
  double   res = 0;
  double  *xA = malloc(arr_len * sizeof(double));
  double  *xB = malloc(arr_len * sizeof(double));
  if ( !xA || !xB )
   abort();
   for (i = 0; i < arr_len; i++) {
    xA[i] = sin(A);
    xB[i] = cos(B);
    res = res + xA[i]*xA[i];
   }
  free(xA);
  free(xB);
 return res;
}
```

#### 使用异步 I/O 实现的 C 主源文件（示例一）（C-main-source File Using Asynchronous I/O Implementation (Example One)）

```
#define DIM_X   123/*123*/
#define DIM_Y   70000
double  aio_dat[DIM_Y /*12MB*/] = {0};
double  aio_dat_tmp[DIM_Y /*12MB*/];
#include <stdio.h>
#include <aio.h>
typedef struct aiocb  aiocb_t;
   aiocb_t   my_aio;
```

<!-- ==== PAGE 538 ==== -->

```
   aiocb_t  *my_aio_list[1] = {&my_aio};
   
int main()
{
  double do_compute(double A, double B, int arr_len);
  int i, j;
  HANDLE fd = CreateFile("aio.dat",
  GENERIC_READ | GENERIC_WRITE,
  FILE_SHARE_READ,
  NULL,
  OPEN_ALWAYS,
  FILE_ATTRIBUTE_NORMAL,
  NULL);
/* Do some complex computation */
for (i = 0; i < DIM_X; i++) {
 for ( j = 0; j < DIM_Y; j++ )
 aio_dat[j] = do_compute(i, j, DIM_X);
 
  if (i) aio_suspend(my_aio_list, 1, 0);
  my_aio.aio_fildes = fd;
  my_aio.aio_buf    = memcpy(aio_dat_tmp, aio_dat, sizeof(aio_dat_tmp));
  my_aio.aio_nbytes = sizeof(aio_dat_tmp);
  my_aio.aio_offset = (intptr_t)-1;
  my_aio.aio_sigevent.sigev_notify = SIGEV_NONE;
  
  if ( aio_write((void*)&my_aio) == -1 ) {
  printf("ERROR!!! %s\n", "aio_write()==-1");
  abort();}
  }
 aio_suspend(my_aio_list, 1, 0);
 return 0;
}
```

#### 使用异步 I/O 实现的 C 主源文件（示例二）（C-main-source File Using Asynchronous I/O Implementation (Example Two)）

```
// icx -c do_compute.c
// icx aio_sample2.c do_compute.obj
// aio_sample2.exe
#define DIM_X   123
#define DIM_Y    70
double  aio_dat[DIM_Y] = {0};
double  aio_dat_tmp[DIM_Y];
static volatile int aio_flg = 1;
#include <aio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define WAIT { while (!aio_flg); aio_flg = 0; }
#define aio_OPEN(_fname )\
CreateFile(_fname,                       \
           GENERIC_READ | GENERIC_WRITE, \
           FILE_SHARE_READ,              \
           NULL,                         \
           OPEN_ALWAYS,                  \
           FILE_ATTRIBUTE_NORMAL,        \
           NULL)
static void aio_CompletionRoutine(sigval_t sigval)
```

<!-- ==== PAGE 539 ==== -->

```
{
    aio_flg = 1;
}
int main()
{
    double do_compute(double A, double B, int arr_len);
    int      i, j, res;
    char    *fname = "aio_sample2.dat";
    HANDLE   aio_fildes = aio_OPEN(fname);
    my_aio.aio_fildes = aio_fildes;
    my_aio.aio_nbytes = sizeof(aio_dat_tmp);
    my_aio.aio_sigevent.sigev_notify          = SIGEV_THREAD;
    my_aio.aio_sigevent.sigev_notify_function = aio_CompletionRoutine;
    /*
    ** writing
    */
    my_aio.aio_offset = -1;
    printf("Writing\n");
    for (i = 0; i < DIM_X; i++) {
        for (j = 0; j < DIM_Y; j++)
            aio_dat[j] = do_compute(i, j, DIM_X);
        WAIT;
        my_aio.aio_buf = memcpy(aio_dat_tmp, aio_dat, sizeof(aio_dat_tmp));
        res = aio_write(&my_aio);
        if (res) {printf("res!=0\n");abort();}
    }
    //
    // flushing
    //
    printf("Flushing\n");
    WAIT;
    res = aio_fsync(O_SYNC, &my_aio);
    if (res) {printf("res!=0\n");abort();}
    WAIT;
    //
    // reading
    //
    printf("Reading\n");
    my_aio.aio_offset = 0;
    my_aio.aio_buf    = (volatile char*)aio_dat_tmp;
    for (i = 0; i < DIM_X; i++) {
        aio_read(&my_aio);
        for (j = 0; j < DIM_Y; j++)
            aio_dat[j] = do_compute(i, j, DIM_X);
        WAIT;
        res = aio_return(&my_aio);
        if (res != sizeof(aio_dat)) {
            printf("aio_read() did read %d bytes, expecting %d bytes\n", res, sizeof(aio_dat));
        }
        for (j = 0; j < DIM_Y; j++)
            if ( aio_dat[j] != aio_dat_tmp[j] )
                {printf("ERROR: aio_dat[j] != aio_dat_tmp[j]\n I=%d J=%d\n", i, j); abort();}
```

<!-- ==== PAGE 540 ==== -->

```
        my_aio.aio_offset += my_aio.aio_nbytes;
    }
    CloseHandle(aio_fildes);
    printf("\nDone\n");
return 0;
}
```

**另请参阅：**

- aio_read()
- aio_write()

### aio_suspend

挂起调用进程，直到某个异步 I/O 操作完成。

**语法：**

```c
int aio_suspend(const struct aiocb * const cblist[], int n, const struct timespec *timeout);
```

**参数：**

- cblist[]：指向发起 I/O 的控制块的指针
- n：cblist 列表的长度
- *timeout：挂起调用进程的时间间隔

**说明：**

aio_suspend() 函数类似于等待操作。它挂起调用进程，直到：

- 列表 cblist（长度为 n）中至少有一个异步 I/O 请求已完成
- 有信号被投递
- timeout 中指示的时间间隔不为 NULL 且已经过

cblist 列表中的每一项必须为 NULL（此时被忽略），或者是指向使用 aio_read()、aio_write() 或 lio_listio() 函数发起 I/O 的控制块的指针。

**返回值：**

- 0：成功
- -1：出错

要获得正确的错误代码，请使用 errno。

**另请参阅：**

- aio_suspend() 的示例代码（Example Code for aio_suspend()）

<!-- ==== PAGE 541 ==== -->

### aio_suspend 函数示例（Example for aio_suspend Function）

以下示例说明了如何使用 aio_suspend() 函数执行等待操作。do_compute 函数的定义请参阅 aio_read 与 aio_write 函数示例（Example for aio_read and aio_write Functions）。

```
// icx -c do_compute.c
// icx aio_sample3.c do_compute.obj
// aio_sample3.exe
#define DIM_X   123
#define DIM_Y    70
double  aio_dat[DIM_Y] = {0};
static volatile int aio_flg = 1;
#include <aio.h>
#include <stdio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
  {memset(&_aio, 0, sizeof(_aio)); \
  _aio.aio_fildes = _fd;          \
  _aio.aio_buf    = _dat;         \
  _aio.aio_nbytes = _len;         \
  _aio.aio_offset = _off;}
int main()
{
    double do_compute(double A, double B, int arr_len);
    char    *fname = "aio_sample2.dat";
        
    HANDLE fd = CreateFile("dat",
      GENERIC_READ | GENERIC_WRITE,
      FILE_SHARE_READ,
      NULL,
      OPEN_ALWAYS,
      FILE_ATTRIBUTE_NORMAL,
      NULL);
    static struct aiocb   aio[2]; 
    static struct aiocb  *aio_list[2] = {&aio[0], &aio[1]}; 
    int i, j, ret; 
    my_aio.aio_fildes = fd;
 
    /* Data initialization */ 
    IC_AIO_DATA_INIT(aio[0], fd, "rec#1\n", strlen("rec#1\n"), 0)
    IC_AIO_DATA_INIT(aio[1], fd, "rec#2\n", strlen("rec#2\n"), aio[0].aio_nbytes)
    /* Asynch-write */
    if (aio_write(&aio[0]) == -1) return errno;
    if (aio_write(&aio[1]) == -1) return errno;
    /* Do some complex computation */ 
   for (i = 0; i < DIM_X; i++) {
       for (j = 0; j < DIM_Y; j++)
           aio_dat[j] = do_compute(i, j, DIM_X);
   }
    /* do the wait operation using sleep() */ 
```

<!-- ==== PAGE 542 ==== -->

```
    ret = aio_suspend(aio_list, 2, 0); 
    if (ret == -1) return errno; 
    CloseHandle(fd);
    printf("\nDone\n");
    return 0;
}
```

**执行结果（Execution Result）：**

```
> aio_sample3.exe
Done
> type dat
rec#1 rec#2_
```

**另请参阅：**

- aio_suspend()

### aio_error

返回异步 I/O 请求的错误状态。

**语法：**

```c
int aio_error(const struct aiocb *aiocbp);
```

**参数：**

- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_error() 函数返回 aiocbp 所指向的控制块中的异步 I/O 请求的错误状态。

**返回值：**

- EINPROGRESS：异步 I/O 请求未完成时
- ECANCELED：异步 I/O 请求被取消时
- 0：成功
- 错误值：出错时

要获得正确的错误值/代码，请使用 errno。这与 ReadFile()、WriteFile() 或 FlushFileBuffers() 操作期间发生错误时返回的错误值相同。

**另请参阅：**

- aio_error() 的示例代码（Example Code for aio_error()）

### aio_return

返回异步 I/O 请求的最终返回状态。

**语法：**

```c
ssize_t aio_return(struct aiocb *aiocbp);
```

<!-- ==== PAGE 543 ==== -->

**参数：**

- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_return 函数返回由 aiocbp 指向的控制块的异步 I/O 请求的最终返回状态。

对于任何给定请求，请在 aio_error() 返回 EINPROGRESS 以外的值之后，仅调用此函数一次。

**返回值：**

- 同步 ReadFile()/WriteFile()/FlushFileBuffer() 请求的返回值：异步 I/O 操作完成时
- 未定义的返回值：异步 I/O 操作未完成时
- 错误值：发生错误时

要获得正确的错误代码/值，请使用 errno。

**另请参阅：**

- aio_return() 的示例代码（Example Code for aio_return()）

### aio_error 与 aio_return 函数示例（Example for aio_error and aio_return Functions）

以下示例说明了如何使用 aio_error() 和 aio_return() 函数。

```
// icx aio_sample4.c 
// aio_sample4.exe
#include <aio.h>
#include <stdio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
 {memset(&_aio, 0, sizeof(_aio)); \
 _aio.aio_fildes = _fd;  \
 _aio.aio_buf    = _dat;  \
 _aio.aio_nbytes = _len;  \
 _aio.aio_offset = _off;}
int main()
{
    static struct aiocb aio;
    static struct aiocb *aio_list[] = {&aio};
    int    ret;
    char  *dat = "Hello from Ex-3\n";
     
    
    HANDLE fd  = CreateFile("dat",
      GENERIC_READ | GENERIC_WRITE,
      FILE_SHARE_READ,
      NULL,
      OPEN_ALWAYS,
      FILE_ATTRIBUTE_NORMAL,
      NULL);
```

<!-- ==== PAGE 544 ==== -->

```
      
    /* Data initialization and asynchronously writing */
    IC_AIO_DATA_INIT(aio, fd, dat, strlen(dat), 0);
     aio_write(&aio) ;
    ret = aio_error(&aio);
    if ( ret == EINPROGRESS ) {
        fprintf(stderr, "ERRNO=%d STR=%s\n", ret, strerror(ret));
        ret = aio_suspend(aio_list, 1, NULL);
        if (ret == -1) return errno;
    }
    else if (ret) return ret;
    ret = aio_error(&aio);
    if (ret) return ret;
    ret = aio_return(&aio);
    printf("ret=%d\n", ret);
    return 0;
}
```

**执行结果（Execution Result）：**

```
> ./a.out
ERRNO=996 STR=Unknown error
>  type dat
Hello from Ex-3
```

**另请参阅：**

- aio_error()
- aio_return()

### aio_fsync

同步所有未完成的异步 I/O 操作。

**语法：**

```c
int aio_fsync(int op, struct aiocb *aiocbp);
```

**参数：**

- op：同步请求操作的类型
- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_fsync() 函数对与 aiocbp->aio_fildes 相关联的所有未完成异步 I/O 操作执行同步请求操作。

**返回值：**

- 0：成功执行同步请求
- -1：出错；要获得正确的错误代码，请使用 errno

<!-- ==== PAGE 545 ==== -->

### aio_cancel

取消文件描述符 fd 的未完成异步 I/O 请求。

**语法：**

```c
int aio_cancel(HANDLE fd, struct aiocb *aiocbp);
```

**参数：**

- fd：文件描述符
- *aiocbp：指向生成异步 I/O 请求的控制块的指针

**说明：**

aio_cancel() 函数取消文件描述符 fd 的未完成异步 I/O 请求。如果 aiocbp 为 NULL，则取消所有未完成的异步 I/O 请求。如果 aiocbp 不为 NULL，则仅取消由 aiocbp 指向的控制块所描述的请求。

被取消的请求会发生正常的异步通知。请求的返回状态设置为 -1，请求的错误状态设置为 ECANCELED。无法取消的请求的控制块不会更改。

如果 aiocbp 不为 NULL，且 fd 与发起异步操作的文件描述符不同，则结果未指定。

**返回值：**

- AIO_CANCELLED：所有指定请求均成功取消
- AIO_NOTCANCELLED：至少有一个指定请求仍在取消过程中；使用 aio_error 检查请求的状态
- AIO_ALLDONE：所有指定请求在放置取消调用之前已完成
- -1：发生某些错误。要获得正确的错误代码，请使用 errno

**另请参阅：**

- aio_cancel() 的示例代码（Example Code for aio_cancel()）

### aio_cancel 函数示例（Example for aio_cancel Function）

以下示例说明了如何使用 aio_cancel() 函数。

```
// icx aio_sample5.c
// aio_sample5.exe
#include <aio.h>
#include <stdio.h>
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
 {memset(&_aio, 0, sizeof(_aio)); \
 _aio.aio_fildes = _fd;          \
 _aio.aio_buf    = _dat;         \
 _aio.aio_nbytes = _len;         \
 _aio.aio_offset = _off;}
int main()
{
```

<!-- ==== PAGE 546 ==== -->

```
    static struct aiocb   aio;
    static struct aiocb  *aio_list[] = {&aio};
    int    ret;
    char  *dat = "Hello from Ex-4\n";
    
    HANDLE fd = CreateFile("dat",
      GENERIC_READ | GENERIC_WRITE,
      FILE_SHARE_READ,
      NULL,
      OPEN_ALWAYS,
      FILE_ATTRIBUTE_NORMAL,
      NULL);
    printf("AIO_CANCELED=%d AIO_NOTCANCELED=%d\n", AIO_CANCELED,   AIO_NOTCANCELED);
     
    /* Data initialization and asynchronously writing */
     
    IC_AIO_DATA_INIT(aio, fd, dat, strlen(dat), 0);
    if (aio_write(&aio) == -1) return errno;
     
    ret = aio_cancel(fd, &aio);
    if ( ret == AIO_CANCELED ) fprintf(stderr, "1 ERRNO=%d STR=%s\n", ret, strerror(ret));
    else if (ret) return ret;
    ret = aio_cancel(fd, &aio);
    if ( ret == AIO_NOTCANCELED ) {
        fprintf(stderr, "2 ERRNO=%d STR=%s\n", ret, strerror(ret));
        ret = aio_suspend(aio_list, 1, NULL);
        if (ret == -1) return errno;
    }
    return 0;
}
```

**执行结果（Execution Result）：**

```
> aio_sample5.exe
AIO_CANCELED=1 AIO_NOTCANCELED=2
1 ERRNO=1 STR=Operation not permitted
> type dat
Hello from Ex-4
```

**另请参阅：**

- aio_cancel()

### lio_listio

执行异步读操作。

**语法：**

```c
int lio_listio(int mode, struct aiocb *list[], int nent, struct sigevent *sig);
```

**参数：**

- mode：取值如下（在 `<aio.h>` 文件中声明）：
  - LIO_WAIT：当您希望函数仅在完成 I/O 操作后才返回时使用（同步 I/O 操作）
  - LIO_NOWAIT：当您希望函数在 I/O 操作排队后立即返回时使用（异步 I/O 请求）
- *list[]：指定提交的 I/O 请求的 aiocb 指针数组；数组中的 NULL 元素被忽略
- nent：数组中的元素数量
- *sig：确定所有 I/O 操作完成后是否发送异步通知；取值如下：
  - 0：发生异步通知；当异步 I/O 请求发生时，将生成带有应用程序定义值的排队信号
  - 1：即使处理了异步 I/O 请求，也不发生异步通知
  - 2：发生异步通知；调用通知函数执行通知

**说明：**

lio_listio() 函数通过一次函数调用发起一组 I/O 请求。

mode 参数决定函数是在所有 I/O 操作完成时返回，还是在操作排队后立即返回。

如果 mode 参数为 LIO_WAIT，函数将等待直到所有 I/O 操作完成。在这种情况下，sig 参数被忽略。

如果 mode 参数为 LIO_NOWAIT，函数立即返回。在所有 I/O 操作完成后，根据 sig 参数进行异步通知。

**返回值：**

当 mode=LIO_NOWAIT 时，lio_listio() 函数返回：

- 0：I/O 操作成功排队
- -1：错误；I/O 操作未排队；要获得正确的错误代码，请使用 errno

当 mode=LIO_WAIT 时，lio_listio() 函数返回：

- 0：指定的 I/O 操作成功完成
- -1：错误；I/O 操作未完成；要获得正确的错误代码，请使用 errno

**另请参阅：**

- lio_listio() 的示例代码（Example Code for lio_listio()）

<!-- ==== PAGE 547 ==== -->

### lio_listio 函数示例（Example for lio_listio Function）

以下示例说明了如何使用 lio_listio() 函数。

```
// icx aio_sample6.c 
// aio_sample6.exe
#include <aio.h>
#include <stdio.h>
```

<!-- ==== PAGE 548 ==== -->

```
typedef struct aiocb  aiocb_t;
aiocb_t               my_aio;
#define IC_AIO_DATA_INIT(_aio, _fd, _dat, _len, _off)\
  {memset(&_aio, 0, sizeof(_aio)); \
   _aio.aio_fildes = _fd;          \
   _aio.aio_buf    = _dat;         \
   _aio.aio_nbytes = _len;         \
   _aio.aio_offset = _off;}
int main()
{
    static struct aiocb   aio[2];
    static struct aiocb  *aio_list[2] = {&aio[0], &aio[1]};
    int               i, ret;
    HANDLE fd = CreateFile("dat",
       GENERIC_READ | GENERIC_WRITE,
       FILE_SHARE_READ,
       NULL,
       OPEN_ALWAYS,
       FILE_ATTRIBUTE_NORMAL,
       NULL);
    /*
    ** Data initialization and Synchronously writing
    */
    IC_AIO_DATA_INIT(aio[0], fd, "rec#1\n", strlen("rec#1\n"), 0)
    IC_AIO_DATA_INIT(aio[1], fd, "rec#2\n", strlen("rec#2\n"),
    aio[0].aio_nbytes)
    aio[0].aio_lio_opcode = aio[1].aio_lio_opcode = LIO_WRITE;
    ret = lio_listio(LIO_WAIT, aio_list, 2, 0);
    if (ret) return ret;
    return 0;
}
```

**执行结果（Execution Result）：**

```
>aio_sample6.exe
>type dat
rec#1
rec#2
```

aio_lio_opcode 指的是每个 aiocb 结构中指定要执行的操作的字段。支持的操作有 LIO_READ（执行读操作）、LIO_WRITE（执行写操作）和 LIO_NOP（不执行任何操作）；这些符号在 `<aio.h>` 中定义。

**另请参阅：**

- lio_listio()

### 异步 I/O 函数错误（Asynchronous I/O Function Errors）

此主题仅适用于 Windows* 操作系统。

errno 宏用于获取异步请求函数（如 aio_read()、aio_write()、aio_fsync() 和 lio_listio()）或异步控制函数（如 aio_cancel()、aio_error()、aio_return() 和 aio_suspend()）期间发生的错误。

<!-- ==== PAGE 549 ==== -->

以下示例说明了如何使用 errno。

```
#include <stdio.h>
#include <stdlib.h>
#include <aio.h>
 
struct aiocb    my_aio;
struct aiocb   *my_aio_list[1] = {&my_aio};
 
int main()
{
  int   res;
  double  arr[123456];
 timespec_t   my_t = {1, 0};
     
/* Data initialization */
 my_aio.aio_fildes = CreateFile("dat",
   GENERIC_READ | GENERIC_WRITE,
   FILE_SHARE_READ,
   NULL,
   OPEN_ALWAYS,
   FILE_ATTRIBUTE_NORMAL,
   NULL);
 my_aio.aio_buf    = (volatile char *)arr;
 my_aio.aio_nbytes = sizeof(arr);
 
/* Do asynchronous writing with computation overlapping */
 aio_write(&my_aio);
 do_compute(arr, 123456);
 
/* Suspend the asynchronous writing for 1 sec */
 res = aio_suspend(my_aio_list, 1, &my_t);
 if ( res ) {
 
/* The call was ended by timeout, before the indicated operations had completed. */
  if ( errno == EAGAIN ) {
  res = aio_suspend(my_aio_list, 1, 0);
  if ( res ) {
  printf("aio_suspend returned non-0\n"); return errno;}
  }
  else
  if ( res ) {
  printf("aio_suspend returned neither 0 nor EAGAIN\n");
  return errno;
  }
 }
 
 CloseHandle(my_aio.aio_fildes);
 printf("\nPass\n");
 
 return 0;
}
```

在示例中，程序使用 aio_write() 执行异步写操作，与某些计算（do_compute() 函数的执行）重叠进行。挂起的写操作使用 aio_suspend() 挂起一秒钟。

异步写操作成功执行后，返回零。如果在指示的操作完成之前调用因超时而结束，则返回 EAGAIN 或任何其他错误值。

<!-- ==== PAGE 550 ==== -->

您可以使用 errno 宏检查 EAGAIN。

## Intel 的 C++ 异步 I/O 类（Windows 版）（Intel's C++ Asynchronous I/O Class for Windows）

async_class 模板类允许用户相对于主程序线程异步执行 I/O 操作。特别是，async_class 模板类可用于在 STL 流类中引入 I/O 操作的异步执行。用户只需对应用程序代码进行最少的更改，即可快速将 STL 流的任何 I/O 操作切换为异步模式。

模板类 async_class 在 aiostream.h 文件中定义。

### 模板类 async_class（Template Class async_class）

此主题仅适用于 Windows* 操作系统。

Intel 的 C++ 异步 I/O 类实现包含 async 命名空间内的两个主要类：async_class 模板类和 thread_control 基类。

头文件/typedef 定义如下：

```
namespace async {
template<class A>
class async_class:
public thread_control, public A
}
```

模板类 async_class 继承了集成在基类 thread_control 中的 I/O 操作异步执行的支持。

控制 STL 流操作队列异步执行的所有功能都封装在基类 thread_control 中，并由模板类 async_class 继承。

在大多数情况下，只需将头文件 aiostream.h 添加到源文件中，并将文件对象声明为新模板类 async:async_class 的实例即可。初始流类必须是模板类的参数。因此，定义的输出运算符 << 和输入运算符 >> 将异步执行。

**注意：** 头文件 aiostream.h 包含 STL 流 I/O 操作的所有必要声明，以添加 thread_control 类的异步功能。它还包含标准 C++ STL 流 I/O 操作扩展的必要声明：输出运算符 >> 和输入运算符 <<。

您可以调用同步方法 wait() 等待文件对象的任何 I/O 操作完成。如果未显式调用 wait() 方法，则会在对象析构函数中隐式调用它。

#### 模板类 async_class 的公共接口（Public Interface of Template Class async_class）

以下方法定义了模板类 async_class 的公共接口：

- `get_last_operation_id()`
- `wait()`
- `get_status()`
- `get_last_error()`
- `get_error_operation_id()`
- `stop_queue()`
- `resume_queue()`
- `clear_queue()`

<!-- ==== PAGE 551 ==== -->

### 库限制（Library Restrictions）

Intel 的 C++ 异步 I/O 模板类不控制异步操作期间对象的完整性或有效性。此类控制应由用户执行。

为了在 Visual Studio 环境中保持应用程序稳定性，请将 libacaio.lib 库的 C++ 部分与多线程 msvcrt 运行时库链接。使用 `/MT` 或 `/MTd` 编译器选项。

**另请参阅：**

- 使用 async_class 模板类的示例（Example of Using async_class Template Class）

### get_last_operation_id

返回最后添加的操作的 ID。

**语法：**

```c
void get_last_operation_id(void)
```

**说明：**

此方法返回最后添加的操作的 ID。使用此 ID 获取操作的状态或等待操作完成。

**返回值：**

无

### wait

停止当前线程的执行。

**语法：**

```c
int wait(void)
int wait(unsigned int operation_id)
```

**说明：**

方法 wait(void) 停止当前线程的执行，直到所有异步操作完成。

方法 wait(operation_id) 停止当前线程的执行，直到由 operation_id 标识的操作完成。

**返回值：**

- -1：队列执行期间出错

调用 get_last_error() 方法检查错误代码。

### get_status

返回指定操作的状态。

**语法：**

```c
void get_status(unsigned int operation_id)
```

**说明：**

此方法返回由 operation_id 指定的操作的状态，而不会停止当前线程的执行。

<!-- ==== PAGE 552 ==== -->

**返回值：**

- STATUS_WAIT：操作正在等待执行
- STATUS_COMPLETED：操作已完成执行
- STATUS_ERROR：操作执行期间发生错误
- STATUS_EXECUTE：操作正在执行
- STATUS_BLOCKED：队列的执行在较早的某些错误之后被阻塞

### get_last_error

返回最后一个失败操作的错误代码。

**语法：**

```c
unsigned int get_last_error()
```

**说明：**

此方法返回最后一个失败操作的错误代码。如果在异步操作执行期间发生错误，异步线程将停止执行异步操作队列，并等待新的用户请求。

要获得错误状态，请使用 wait() 和 get_status() 方法。

**返回值：**

最后一个失败操作的错误代码。

此错误代码等于 Windows* 平台上 GetLastError() 函数返回的值。如果在异步操作执行期间发生错误，异步线程将停止执行异步操作队列，并等待新的用户请求。

### get_error_operation_id

返回最后一个失败操作的 ID。

**语法：**

```c
unsigned int get_error_operation_id()
```

**说明：**

此方法返回最后一个失败操作的 ID。如果在异步操作执行期间发生错误，异步线程将停止执行异步操作队列，并等待新的用户请求。

要获得失败操作的错误状态，请使用 wait() 和 get_status() 方法。

**返回值：**

最后一个失败操作的 ID。

### stop_queue

停止队列执行。

**语法：**

```c
int stop_queue()
```

<!-- ==== PAGE 553 ==== -->

**说明：**

此方法允许您通过停止队列执行来控制异步操作队列。

**返回值：**

- 0：成功
- -1：出错

### resume_queue

恢复队列执行。

**语法：**

```c
int resume_queue()
```

**说明：**

此方法允许您通过恢复队列执行来控制异步操作队列。

**返回值：**

- 0：成功
- -1：出错

### clear_queue

清除已停止或被错误中断的队列。

**语法：**

```c
void push_back_operation(class base_operation*)
```

**说明：**

此方法清除已停止队列或被错误中断的队列的内容。

**返回值：**

- 0：成功
- -1：出错

### 使用 async_class 模板类的示例（Example for Using async_class Template Class）

以下示例说明了如何使用 Intel 的 C++ 异步 I/O 模板类。考虑以下将浮点数组写入外部文件的代码。

```
// Data is array of floats
std::vector<float>  v(10000);
 
// User defines new operator << for std::vector<float> type
std::ofstream& operator << (std::ofstream & str, std::vector<float> & vec)
{
// User output actions
...
 }
...
// Output file declaration – object of standard ofstream STL class
std::ofstream external_file(output.txt);
```

<!-- ==== PAGE 554 ==== -->

```
...
// Output operations
external_file << v;
```

以下代码说明了要对上述代码进行的更改，以异步执行输出操作。

```
// Add new header to support STL asynchronous IO operations
 
#include <aiostream.h>
...
 
std::vector<float>  v(10000); 
 
std::ofstream& operator << (std::ofstream & str, std::vector<float> & vec)
{... }
...
// Declare output file as the instance of new async::async_class template
// class.
// New inherited from STL ofstream type is declared
async::async_class<std::ofstream> external_file(output.txt);
...
external_file << v;
...
// Add stop operation, to wait the completion of all asynchronous IO //operations
external_file.wait();
…
```

### 性能建议（Performance Recommendations）

建议不要对小对象使用异步模式。例如，当循环中输出标准类型值的执行时间比将同一值输出到 STL 流的时间更短时，不要在循环中使用异步模式。

但是，如果您能在循环内找到小数据输出与其先前计算之间的平衡，您仍然可以获得稳定的性能提升。

例如，在以下代码中，程序从外部文件读取两个矩阵，计算第三个矩阵的元素，并在循环内打印元素。

```
#define ARR_LEN 900
{
  std::ifstream fA(A.txt);
  fA >> A;
  std::ifstream fB(B.txt);
  fB >> B;
  std::ofstream fC(f);
 
  for(int i=0; i< ARR_LEN; i++)
   {
    for(int j=0; j< ARR_LEN; j++)
    {
     C[i][j] = 0;
     for(int k=0; k < ARR_LEN; k++)
     C[i][j]+ = A[i][k]*B[k][j]*sin((float)(k))*cos((float)(-k))*sin((float)(k+1)
     )*cos((float)(-k-1));
     fC << C[i][j] << std::endl;
    }
   }
}
```

<!-- ==== PAGE 555 ==== -->

通过增大矩阵尺寸，您还可以在从两个文件并行读取数据时获得性能提升。

## IEEE 754-2008 二进制浮点一致性库（IEEE 754-2008 Binary Floating-Point Conformance Library）

Intel® IEEE 754-2008 二进制浮点一致性库提供了 IEEE 754-2008 标准为 binary32 和 binary64 二进制浮点交换格式要求的所有运算。

libbfp754 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

## 产品与性能信息（Product and Performance Information）

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

通告修订版 #20201201

### Intel® IEEE 754-2008 二进制浮点一致性库及用法（Intel® IEEE 754-2008 Binary Floating-Point Conformance Library and Usage）

Intel® IEEE 754-2008 二进制浮点一致性库提供了 IEEE 754-2008 标准为 binary32 和 binary64 二进制浮点交换格式要求的所有运算。库正确运行的最低要求是 Intel® Pentium® 4 处理器和支持 Intel® 流式 SIMD 扩展 2（Intel® SSE2）指令的操作系统。

该库支持 IEEE 754-2008 标准为二进制浮点运算要求的全部四种舍入方向属性：roundTiesToEven、roundTowardPositive、roundTowardNegative、roundTowardZero。额外的舍入方向属性 roundTiesToAway 不是标准要求的，因此该库不完全支持。默认舍入方向属性设置为 roundTiesToEven。

该库还支持所有强制异常（无效操作、除以零、上溢、下溢和不精确），并在默认异常处理下相应设置标志。标准中可选的替代异常处理不受支持。

bfp754.h 头文件包含库函数的原型。有关可用函数的完整列表，请参阅函数列表（Function List）。用户还需要指定链接器选项 `-lbfp754` 和浮点语义控制选项 `-fp-model strict` 才能使用该库。

注意：libbfp754 库不适用于 SYCL。

libbfp754 库中的许多例程针对 Intel® 微处理器的优化程度高于针对非 Intel 微处理器。

### 运算（Operations）

IEEE 标准 754-2008 定义了四种类型的运算。

1. 通用计算运算（General-computational operations）：产生正确舍入的浮点或整数结果。这些运算可能发出浮点异常信号。
2. 静默计算运算（Quiet-computational operations）：产生浮点结果。这些运算不发出任何浮点异常信号。
3. 发信号计算运算（Signaling-computational operations）：不产生浮点结果。这些运算可能发出浮点异常信号。
4. 非计算运算（Non-computational operations）：不产生浮点结果。这些运算不发出浮点异常信号。

|  | 产生结果 | 不产生结果 |
| --- | --- | --- |
| 可能发出 FP 异常信号 | 通用计算运算 | 发信号计算运算 |
| 不发出 FP 异常信号 | 静默计算运算 | 非计算运算 |

<!-- ==== PAGE 556 ==== -->

标准还根据运算的浮点操作数格式和通用计算运算的结果格式来区分运算：

1. 同构通用计算运算（Homogenous general-computational operations）：浮点操作数和浮点结果采用相同格式。
2. formatOf 通用计算运算（formatOf general-computational operations）：浮点操作数和浮点结果采用不同格式。

**注意：** IEEE 754-2008 标准要求所有 formatOf 通用计算运算在转换为目标格式之前，必须在不损失任何精度的情况下进行计算。这可能与大多数硬件和软件上这些运算的实现方式不同。

例如，当所有操作数均为 binary64 格式且目标格式为 binary32 时，大多数硬件和软件实现会首先计算在 binary64 中舍入的中间结果，然后将中间结果转换为 binary32。这种双重舍入过程在某些舍入模式下可能产生与标准定义不同的结果。例如：x = 0x3ff0000010000000 = 1.000000000000000000000001_2，y = 0x3ca0000000000000 = 1.0_2*2^(-53)，x+y = 1.00000000000000000000000100000000000000000000000000001_2

当舍入方向属性设置为 roundTiesToEven 时，使用双重舍入过程，加法结果在 binary64 中舍入为 1.000000000000000000000001_2（0x3ff0000010000000），然后将在 binary32 中舍入为 1（0x3f800000）。另一方面，根据标准，加法结果应在 binary32 中舍入为 1.00000000000000000000001_2（0x3f800001）。

### 数据类型（Data Types）

下表将标准中定义运算时使用的格式名称与该库中使用的 C99 类型相关联。

| 格式名称 | 定义 | C99 类型 |
| --- | --- | --- |
| binary32 | IEEE 754-2008 binary32 交换格式 | float |
| binary64 | IEEE 754-2008 binary64 交换格式 | double |
| int | 整数操作数格式 | int、unsigned int、long long int、unsigned long long int |
| int32 | 有符号 32 位整数 | int |
| uint32 | 无符号 32 位整数 | unsigned int |
| int64 | 有符号 64 位整数 | long long int |
| uint64 | 无符号 64 位整数 | unsigned long long int |
