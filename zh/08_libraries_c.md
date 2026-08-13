<!-- ==== PAGE 466 ==== -->

| 成员 | 描述 |
| ---- | ---- |
| static constexpr int rank; | 维数（dimensions）。 |
| static constexpr int row_dimension = rank-1; | 最后一维（行）的索引。 |
| n_index_t() | 默认构造函数。为各尺寸（extent）类型使用默认值。<br>要求：TypeListT 中的每个类型均可默认构造。<br>作用：构造 n_index_t，为每个维度的尺寸使用 TypeListT 中每个类型的默认值。通常仅当每个类型都是 fixed\<NumberT\> 时才能正确初始化。 |
| n_index_t(const n_extent_t &a_other) | 拷贝构造函数。<br>作用：构造 n_index_t，从 a_other 拷贝每个维度的索引值。 |
| explicit n_index_t(const TypeListT & … a_values) | 返回：最后一个尺寸（extent）的固有类型<br>作用：构造 n_index_t，使用作为参数传入的 a_values 列表中的对应值初始化每个维度。使用时，a_values 是一个以逗号分隔的值列表，其长度和类型由 TypeListT 定义。 |
| template\<int DimensionT\> auto get() const | 要求：DimensionT >= 0 且 DimensionT < rank。<br>作用：确定 DimensionT 维度的索引值。<br>返回：以 0 为基的 TypeListT 中 DimensionT 位置所声明的类型，返回指定 DimensionT 维度的索引值。 |
| n_index_t operator +() const | 作用：确定每个维度索引的正一元值，实际上不执行任何操作。<br>返回：当前实例的副本。 |
| auto operator -() const | 作用：确定每个维度索引的负一元值。<br>返回：n_index[-get\<0\>()][-get\<1\>()][-get\<…\>()][-get\<row_dimension\>()] |
| template\<class... OtherTypeListT\> auto operator +(const n_index_t\<OtherTypeListT...\> &a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：构造一个 n_index_t，其每个维度的索引值为本实例与 a_other 各维度索引值相加的结果。<br>返回：n_index[get\<0\>() + a_other.get\<0\>()][get\<1\>() + a_other.get\<1\>()][get\<…\>() + a_other.get\<…\>()][get\<row_dimension\>() + a_other.get\<row_dimension\>()] |

<!-- ==== PAGE 467 ==== -->

| 成员 | 描述 |
| ---- | ---- |
| template\<class... OtherTypeListT\> auto operator -(const n_index_t\<OtherTypeListT...\> &a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：构造一个 n_index_t，其每个维度的索引值为本实例各维度索引值减去 a_other 对应维度索引值的结果。<br>返回：n_index[get\<0\>() - a_other.get\<0\>()][get\<1\>() - a_other.get\<1\>()][get\<…\>() - a_other.get\<…\>()][get\<row_dimension\>() - a_other.get\<row_dimension\>()] |
| template\<class... OtherTypeListT\> bool operator == (const n_index_t\<OtherTypeListT...\> a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：逐维度比较索引是否相等。仅比较数值，不比较各维度的类型。<br>返回：若所有维度数值相等则为 true，否则为 false。 |
| template\<class... OtherTypeListT\> bool operator != (const n_index_t\<OtherTypeListT...\> a_other) const | 要求：a_other 的秩与本实例相同。<br>作用：逐维度比较索引是否不相等。仅比较数值，不比较各维度的类型。<br>返回：若任一维度数值不同则为 true，否则为 false。 |
| template\<int DimensionT\> auto rightmost_dimensions() const | 要求：DimensionT >= 0 且 DimensionT <= rank。<br>作用：通过从本实例拷贝最右侧的 DimensionT 个值，构造一个秩更低的 n_index_t。<br>返回：n_index[get\<rank - DimensionT\>()][get\<rank + 1 - DimensionT\>()][get\<…\>()][get\<row_dimension\>()] |

<!-- ==== PAGE 468 ==== -->

| 成员 | 描述 |
| ---- | ---- |
| template\<class... OtherTypeListT\> auto overlay_rightmost(const n_index_t\<OtherTypeListT...\> &a_other) const | 要求：a_other 的秩 <= 本实例的秩。<br>作用：构造 n_index_t 的副本，其中最右侧维度的值从 a_other 拷贝，实际上是将 a_other 覆盖（overlay）在本实例最右侧的维度之上。<br>返回：n_index[get\<0\>()][get\<1\>()][get\<…\>()][get\<rank-a_other::rank\>()][a_other.get\<0\>()][a_other.get\<…\>()][a_other.get\<a_other::row_dimension\>()] |

下表提供 n_index_t 友元函数（friend functions）的信息：

| 友元函数 | 描述 |
| ---- | ---- |
| std::ostream& operator << (std::ostream& output_stream, const n_index_t &a_indices) | 作用：将 a_indices 值的字符串表示追加到 output_stream。<br>返回：对 output_stream 的引用，以支持链式调用。 |

## n_index_generator

为了更简单地创建 n_index_t 对象，提供了生成器对象（generator object）n_index。

**语法**

```cpp
template<typename... TypeListT>
class n_index_generator;
namespace { 
    // 生成器对象实例
    n_index_generator<> n_index; 
}
```

**描述**

生成器对象为 fixed\<\>、aligned\<\> 和整数值提供递归构造的运算符 []，允许一次一个维度地构建 n_index_t\<…\> 实例。其主要目的是提供一种与 C 语言多维数组定义类似的用法语法。

比较以下示例：实例化三个 n_index_t 实例，并使用生成器对象实例化等价的实例。

```cpp
n_index_t<int, int> idx1(row, col);
n_index_t<int, aligned<16>> idx2(row, aligned<16>(col));
n_index_t<fixed<540>, fixed<960>> idx3(540_fixed, 960_fixed);
```

```cpp
auto idx1 = n_index[row][col];
auto idx2 = n_index[row][aligned<16>(col)];
auto idx3 = n_index[540_fixed][960_fixed];
```

<!-- ==== PAGE 469 ==== -->

### 类层次（Class Hierarchy）

预期 n_index_generator\<…\> 不直接用作数据成员或参数，而是只使用其派生类 n_index_t\<...\>。生成器对象 n_index 可以在任何期望 n_index_t\<…\> 的地方自动向下转换。

下表提供 n_index_generator 的模板参数：

| 模板参数 | 描述 |
| ---- | ---- |
| typename... TypeListT | 以逗号分隔的类型列表，其中提供的类型数量控制生成器当前表示的维度数。列表中的每个类型标识对应维度尺寸的表示方式。维度顺序与 C++ 声明多维数组时下标的顺序相同——从左到右。<br>要求：类型为 int、fixed\<NumberT\> 或 aligned\<AlignmentT\>。 |

下表提供 n_index_generator 中定义为成员类型（除继承自 n_index_t 的成员外）的信息：

| 成员类型 | 描述 |
| ---- | ---- |
| typedef n_index_t\<TypeListT...\> value_type | 任何链式 [] 运算符调用所生成的值的类型。 |

下表提供 n_index_generator 的成员（除继承自 n_index_t 的成员外）信息：

| 成员 | 描述 |
| ---- | ---- |
| n_index_generator() | 要求：TypeListT 为空。<br>作用：构造未指定任何索引的生成器。 |
| n_index_generator(const n_index_generator &a_other) | 作用：构造生成器，从 a_other 拷贝任何索引值。 |
| n_index_generator\<TypeListT..., int\> operator [] (int a_index) const | 要求：a_size >= 0。<br>返回：带有附加最右侧整数索引的 n_index_generator\<…\>。 |
| n_index_generator\<TypeListT..., fixed\<NumberT\>\> operator [] (fixed\<NumberT\> a_index) const | 要求：a_size >= 0。<br>返回：带有附加最右侧 fixed\<NumberT\> 索引的 n_index_generator\<…\>。 |
| n_index_generator\<TypeListT..., aligned\<AlignmentT\>\> operator [] (aligned\<AlignmentT\> a_index) | 要求：a_size >= 0。<br>返回：带有附加最右侧 aligned\<AlignmentT\> 索引的 n_index_generator\<…\>。 |
| value_type value() const | 返回：具有生成器聚合的多维尺寸（extents）的正确类型和值的 n_extent_t\<…\>。 |

<!-- ==== PAGE 470 ==== -->

### index_d 模板函数

**语法**

```cpp
template<int DimensionT, typename ObjT>
auto index_d(const ObjT &a_obj)
```

**描述**

该模板函数提供了一种确定多维对象某维度索引的一致方法。当只需要单个维度的尺寸（extent）时，它可以避免提取整个 n_index_t\<…\>。

| 模板参数 | 描述 |
| ---- | ---- |
| int DimensionT | 从最左侧维度开始的 0 基索引，指示要查询哪个 n 维度的索引。<br>要求：DimensionT >= 0 且 DimensionT < ObjT::rank |
| typename ObjT | 要从中获取尺寸的 n 维对象的类型。<br>要求：ObjT 是以下之一：n_index_t\<…\>、n_index_generator\<…\> |

**返回**

与请求的 a_obj 的 DimensionT 维度对应的、类型正确的索引。

**示例**

```cpp
template <typename IndicesT>
void foo(const IndicesT & a_pos)
{
    int z = index_d<0>(a_pos);
    int y = index_d<1>(a_pos);
    int x = index_d<2>(a_pos);
    /…
}
```

### 便利性与正确性（Convenience and Correctness）

用户可以包含单个头文件 sdlt.h，它包含所有受支持的公共特性；也可以包含将要使用的各个特性的独立头文件（构建可能更快）。换句话说：

```cpp
#include <sdlt/sdlt.h>
```

而不是：

```cpp
#include <sdlt/primitive.h>
#include <sdlt/soa1d_container.h>
```

为方便起见，SDLT 提供了一个宏来封装 #pragma forceinline recursive：

```cpp
SDLT_INLINE_BLOCK
```

<!-- ==== PAGE 471 ==== -->

SDLT 通过信任程序员为其传递模板参数和函数参数的有效值来降低开销。在 SIMD 循环内部添加条件检查可能导致不必要的代码生成，并通过在循环中创建多个出口点而抑制向量化（vectorization）。为帮助验证程序确实向 SDLT 传递了有效值，程序员可以在其构建中添加一个编译标志来定义 SDLT_DEBUG=1：

```bash
-DSDLT_DEBUG=1
```

如果定义了 _DEBUG 而 SDLT_DEBUG 尚未定义为 0 或 1，则 SDLT_DEBUG 会自动设置为 1。当设置为 1 时，每个 operator[] 都会进行边界检查（bounds check），并且所有地址都会验证对齐（alignment）是否正确。这对于追踪任何用法错误非常有用。

宏 __SDLT_VERSION 预定义为 2001。如果未来更新中出现不兼容，程序可以使用它进行条件编译。

C++ 的 std::min 和 std::max 实现有时会对性能产生负面影响。SDLT 定义了 min_val 和 max_val，有助于避免此类性能损失。

### max_val

如果右侧值大于左侧值则返回右侧值，否则返回左侧值。#include \<sdlt/min_max_val.h\>

**语法**

```cpp
template<typename T>
T max_val(const T left, const T right);
```

**参数**

| 参数 | 描述 |
| ---- | ---- |
| typename T | 左侧和右侧值的类型 |

**描述**

C++ 的 std::min 和 std::max 实现会创建返回其参数引用的条件控制流，这可能导致低效的向量代码生成。max_val 是一个非常简单的模板，按值而非按引用返回，从而允许生成更高效的向量代码。在大多数情况下，算法并不需要输入值的引用，按值拷贝即可满足要求。它应该内联（inline），不增加任何开销。在 SIMD 循环内部，我们建议使用 sdlt::max_val 代替 std::max。

要求为类型 T 定义 < 运算符。

### min_val

如果右侧值大于左侧值则返回左侧值，否则返回右侧值。#include \<sdlt/min_max_val.h\>

**语法**

```cpp
template<typename T>
T min_val(const T left, const T right);
```

**参数**

| 参数 | 描述 |
| ---- | ---- |
| typename T | 左侧和右侧值的类型 |

<!-- ==== PAGE 472 ==== -->

**描述**

C++ 的 std::min 和 std::max 实现会创建返回其参数引用的条件控制流，这可能导致低效的向量代码生成。min_val 是一个非常简单的模板，按值而非按引用返回，从而允许生成更高效的向量代码。在大多数情况下，算法并不需要输入值的引用，按值拷贝即可满足要求。它应该内联，不增加任何开销。在 SIMD 循环内部，我们建议使用 sdlt::min_val 代替 std::min。

要求为类型 T 定义 < 运算符。

### 示例（Examples）

本节中的示例程序演示了以下内容：

- 使用 SDLT 及其数组结构（Structure of Arrays, SoA）方法相对于典型的结构数组（Array of Structures, AoS）的效率
- 更复杂 SDLT 原语（primitive）的构造
- 前向依赖（forward-dependency）情况下的性能改进
- 在 SDLT 原语上使用偏移量（offsets）和调用方法
- RGB 到 YUV 的转换

### 使用数组结构（SoA）的效率示例

本示例通过比较使用结构数组（AoS）方法的简单 SIMD 循环生成的汇编代码与使用 SDLT 的 SoA 方法生成的汇编代码，演示使用数组结构（SoA）方法的效率。

#### 结构数组：非单位步长访问版本

源代码：

```cpp
#include <stdio.h>
#define N 1024
typedef struct RGBs {
    float r;
    float g;
    float b;
} RGBTy;
void main()
{
    RGBTy a[N];  
    #pragma omp simd
    for (int k = 0; k<N; ++k) {
        a[k].r = k*1.5;  // non-unit stride access
        a[k].g = k*2.5;  // non-unit stride access
        a[k].b = k*3.5;  // non-unit stride access
    }
    std::cout << "k =" << 10 <<
        ", a[k].r =" << a[10].r <<
        ", a[k].g =" << a[10].g <<
        ", a[k].b =" << a[10].b << std::endl;
}
```

生成的 AVX2 汇编代码（69 条指令）：

```asm
..TOP_OF_LOOP:
        vcvtdq2ps %ymm7, %ymm1
        lea       (%rax), %rcx
```

<!-- ==== PAGE 473 ==== -->

```asm
        vcvtdq2ps %ymm5, %ymm2
        vpaddd    %ymm3, %ymm7, %ymm7
        vpaddd    %ymm3, %ymm5, %ymm5
        vmulps    %ymm1, %ymm4, %ymm8
        vmulps    %ymm1, %ymm6, %ymm12
        vmulps    %ymm2, %ymm6, %ymm14
        vmulps    %ymm1, %ymm0, %ymm1
        vmulps    %ymm2, %ymm4, %ymm10
        addl      $16, %edx
        vextractf128 $1, %ymm8, %xmm9
        vmovss    %xmm8, (%rsp,%rcx)
        vmovss    %xmm9, 48(%rsp,%rcx)
        vextractps $1, %xmm8, 12(%rsp,%rcx)
        vextractps $2, %xmm8, 24(%rsp,%rcx)
        vextractps $3, %xmm8, 36(%rsp,%rcx)
        vmulps    %ymm2, %ymm0, %ymm8
        vextractps $1, %xmm9, 60(%rsp,%rcx)
        vextractps $2, %xmm9, 72(%rsp,%rcx)
        vextractps $3, %xmm9, 84(%rsp,%rcx)
        vextractf128 $1, %ymm12, %xmm13
        vextractf128 $1, %ymm14, %xmm15
        vextractf128 $1, %ymm1, %xmm2
        vextractf128 $1, %ymm8, %xmm9
        vmovss    %xmm12, 4(%rsp,%rax)
        vmovss    %xmm13, 52(%rsp,%rax)
        vextractps $1, %xmm12, 16(%rsp,%rax)
        vextractps $2, %xmm12, 28(%rsp,%rax)
        vextractps $3, %xmm12, 40(%rsp,%rax)
        vextractps $1, %xmm13, 64(%rsp,%rax)
        vextractps $2, %xmm13, 76(%rsp,%rax)
        vextractps $3, %xmm13, 88(%rsp,%rax)
        vmovss    %xmm14, 100(%rsp,%rax)
        vextractps $1, %xmm14, 112(%rsp,%rax)
        vextractps $2, %xmm14, 124(%rsp,%rax)
        vextractps $3, %xmm14, 136(%rsp,%rax)
        vmovss    %xmm15, 148(%rsp,%rax)
        vextractps $1, %xmm15, 160(%rsp,%rax)
        vextractps $2, %xmm15, 172(%rsp,%rax)
        vextractps $3, %xmm15, 184(%rsp,%rax)
        vmovss    %xmm1, 8(%rsp,%rax)
        vextractps $1, %xmm1, 20(%rsp,%rax)
        vextractps $2, %xmm1, 32(%rsp,%rax)
        vextractps $3, %xmm1, 44(%rsp,%rax)
        vmovss    %xmm2, 56(%rsp,%rax)
        vextractps $1, %xmm2, 68(%rsp,%rax)
        vextractps $2, %xmm2, 80(%rsp,%rax)
        vextractps $3, %xmm2, 92(%rsp,%rax)
        vmovss    %xmm8, 104(%rsp,%rax)
        vextractps $1, %xmm8, 116(%rsp,%rax)
        vextractps $2, %xmm8, 128(%rsp,%rax)
        vextractps $3, %xmm8, 140(%rsp,%rax)
        vmovss    %xmm9, 152(%rsp,%rax)
        vextractps $1, %xmm9, 164(%rsp,%rax)
        vextractps $2, %xmm9, 176(%rsp,%rax)
        vextractps $3, %xmm9, 188(%rsp,%rax)
        addq      $192, %rax
        vextractf128 $1, %ymm10, %xmm11
        vmovss    %xmm10, 96(%rsp,%rcx)
```

<!-- ==== PAGE 474 ==== -->

```asm
        vmovss    %xmm11, 144(%rsp,%rcx)
        vextractps $1, %xmm10, 108(%rsp,%rcx)
        vextractps $2, %xmm10, 120(%rsp,%rcx)
        vextractps $3, %xmm10, 132(%rsp,%rcx)
        vextractps $1, %xmm11, 156(%rsp,%rcx)
        vextractps $2, %xmm11, 168(%rsp,%rcx)
        vextractps $3, %xmm11, 180(%rsp,%rcx)
        cmpl      $1024, %edx
        jb        ..TOP_OF_LOOP
```

#### 数组结构：使用 SDLT 实现单位步长访问

为引入 SDLT 的使用，以下代码将：

- 声明一个原语（primitive）
- 使用 soa1d_container 代替数组
- 在 SIMD 循环内部使用访问器（accessor）以生成高效的代码
- 使用代理对象（proxy object）的数据成员接口访问容器内元素的数据成员

源代码：

```cpp
#include <stdio.h>
#include <sdlt/sdlt.h>
#define N 1024
typedef struct RGBs {
    float r;
    float g;
    float b;
} RGBTy;
SDLT_PRIMITIVE(RGBTy, r, g, b)
void main()
{
    // Use SDLT to get SOA data layout
    sdlt::soa1d_container<RGBTy> aContainer(N);
    auto a = aContainer.access();
    // use SDLT Data Member Interface to access struct members r, g, and b.
    // achieve unit-stride access after vectorization
    #pragma omp simd
    for (int k = 0; k<N; k++) {
        a[k].r() = k*1.5;
        a[k].g() = k*2.5;
        a[k].b() = k*3.5;
    }
    std::cout << "k =" << 10 <<
        ", a[k].r =" << a[10].r() <<
        ", a[k].g =" << a[10].g() <<
        ", a[k].b =" << a[10].b() << std::endl;
}
```

生成的 AVX2 汇编代码（19 条指令）：

```asm
..TOP_OF_LOOP:
        vpaddd    %ymm4, %ymm3, %ymm12
        vcvtdq2ps %ymm3, %ymm7
```

<!-- ==== PAGE 475 ==== -->

```asm
        vcvtdq2ps %ymm12, %ymm10
        vmulps    %ymm7, %ymm2, %ymm5
        vmulps    %ymm7, %ymm1, %ymm6
        vmulps    %ymm7, %ymm0, %ymm8
        vmulps    %ymm10, %ymm2, %ymm3
        vmulps    %ymm10, %ymm1, %ymm9
        vmulps    %ymm10, %ymm0, %ymm11
        vmovups   %ymm5, (%r13,%rax,4)
        vmovups   %ymm6, (%r15,%rax,4)
        vmovups   %ymm8, (%rbx,%rax,4)
        vmovups   %ymm3, 32(%r13,%rax,4)
        vmovups   %ymm9, 32(%r15,%rax,4)
        vmovups   %ymm11, 32(%rbx,%rax,4)
        vpaddd    %ymm4, %ymm12, %ymm3
        addq      $16, %rax
        cmpq      $1024, %rax
        jb        ..TOP_OF_LOOP
```

两个版本似乎都将循环展开了两次。检查为 AVX2 指令集生成的汇编代码时，可以看到当能够使用 SDLT 执行单位步长访问时，指令数量显著减少（19 条对比 69 条）。此外，在运行时，soa1d_container 对其数据分配进行了对齐，并将获得使用对齐而非未对齐 SIMD 存储所带来的任何架构优势。

### 复杂 SDLT 原语构造示例

本示例演示嵌套原语（nested primitives）的使用以及在 SIMD 循环内部使用访问器以生成高效的代码。

```cpp
#include <stdio.h>
#include <sdlt/sdlt.h>
#define N 1024
typedef struct XYZs {
    float x;
    float y;
    float z;
} XYZTy;
SDLT_PRIMITIVE(XYZTy, x, y, z)
typedef struct RGBs {
    float r;
    float g;
    float b;
    XYZTy w;
} RGBTy;
SDLT_PRIMITIVE(RGBs, r, g, b, w)
void main()
{
    sdlt::soa1d_container<RGBTy> aContainer(N);
    auto a = aContainer.access();
    #pragma omp simd
    for (int k = 0; k<N; k++) {
        RGBTy c;
```

<!-- ==== PAGE 476 ==== -->

```cpp
        c.r = k*1.5f;
        c.g = k*2.5f;
        c.b = k*3.5f;
        c.w.x = k*4.5f;
        c.w.y = k*5.5f;
        c.w.z = k*6.5f;
        a[k] = c;
    }
    const RGBTy c = a[10];
    printf("k = %d, a[k].r = %f, a[k].g = %f, a[k].b = %f \n",
        10, c.r, c.g, c.b);
    printf("k = %d, a[k].w.x = %f, a[k].w.y = %f, a[k].w.z = %f \n",
        10, c.w.x, c.w.y, c.w.z);
```

### 前向依赖示例

本示例演示声明一个数组结构（SoA）与前向依赖（forward dependency）交互的情况。

```cpp
#include <stdio.h>
#include <sdlt/primitive.h>
#include <sdlt/soa1d_container.h>
#define N 1024
typedef struct RGBs {
    float r;
    float g;
    float b;
} RGBTy;
SDLT_PRIMITIVE(RGBTy, r, g, b)
void main()
{
    // RGBTy a[N];  // AOS data layout
    sdlt::soa1d_container<RGBTy> aContainer(N);
    auto a = aContainer.access();    // SOA data layout
    // use SDLT access method to access struct members r, g, and b.
    // with unit-stride access  after vectorization
    #pragma omp simd
    for (int k = 0; k<N; k++) {
        a[k].r() = k*1.5;
        a[k].g() = k*2.5;
        a[k].b() = k*3.5;
    }
    // Test forward-dependency on SOA memory access
    #pragma omp simd
    for (int i = 0; i<N - 1; i++) {
        sdlt::linear_index k(i);
        a[k].r() = a[k + 1].r() + k*1.5;
        a[k].g() = a[k + 1].g() + k*2.5;
        a[k].b() = a[k + 1].b() + k*3.5;
    }
    std::cout << "k =" << 10 <<
```

<!-- ==== PAGE 477 ==== -->

```cpp
        ", a[k].r =" << a[10].r() <<
        ", a[k].g =" << a[10].g() <<
        ", a[k].b =" << a[10].b() << std::endl;
}
```

### 在 SDLT 原语上使用偏移量和方法的示例

本示例演示使用内嵌偏移量（embedded offsets）的线性化二维模板算子（stencil），并在原语上调用方法。

```cpp
#include <sdlt/sdlt.h>
// Typical C++ object to represent a pixel in an image
struct RGBs
{
    float red;
    float green;
    float blue;
    RGBs() {}
    RGBs(const RGBs &iOther)
        : red(iOther.red)
        , green(iOther.green)
        , blue(iOther.blue)
    {
    }
    RGBs & operator =(const RGBs &iOther)
    {
        red = iOther.red;
        green = iOther.green;
        blue = iOther.blue;
        return *this;
    }
    RGBs operator + (const RGBs &iOther) const
    {
        RGBs sum;
        sum.red = red + iOther.red;
        sum.green = green + iOther.green;
        sum.blue = blue + iOther.blue;
        return sum;
    }
    RGBs operator * (float iScalar) const
    {
        RGBs scaledColor;
        scaledColor.red = red * iScalar;
        scaledColor.green = green * iScalar;
        scaledColor.blue = blue * iScalar;
        return scaledColor;
    }
};
SDLT_PRIMITIVE(RGBs, red, green, blue)
const int StencilHaloSize = 1;
const int width = 1920;
const int height = 1080;
```

<!-- ==== PAGE 478 ==== -->

```cpp
template<typename AccessorT> void loadImageStub(AccessorT) {}
template<typename AccessorT> void saveImageStub(AccessorT) {}
// performs average color filtering with neighbors left,right,above,below
void main(void)
{
    // We are padding +-1 so we can avoid boundary conditions
    const int paddedWidth = width + 2 * StencilHaloSize;
    const int paddedHeight = height + 2 * StencilHaloSize;
    int elementCount = paddedWidth*paddedHeight;
    sdlt::soa1d_container<RGBs> inputImage(elementCount);
    sdlt::soa1d_container<RGBs> outputImage(elementCount);
    loadImageStub(inputImage.access());
    SDLT_INLINE_BLOCK
    {
        const int endOfY = StencilHaloSize + height;
        const int endOfX = StencilHaloSize + width;
        for (int y = StencilHaloSize; y < endOfY; ++y)
        {
            // Embed offsets into Accessors to get the to correct row
            auto prevRow = inputImage.const_access((y - 1)*paddedWidth);
            auto curRow = inputImage.const_access(y*paddedWidth);
            auto nextRow = inputImage.const_access((y + 1)*paddedWidth);
            auto outputRow = outputImage.access(y*paddedWidth);
            #pragma omp simd
            for (int ix = StencilHaloSize; ix < endOfX; ++ix)
            {
                sdlt::linear_index x(ix);
                const RGBs color1 = curRow[x - 1];
                const RGBs color2 = curRow[x];
                const RGBs color3 = curRow[x + 1];
                const RGBs color4 = prevRow[x];
                const RGBs color5 = nextRow[x];
                // Despite looking like AOS code, compiler is able to create
                // privatized instances and call inlinable methods on the objects
                // keeping the algorithm at very high level
                const RGBs sumOfColors = color1 + color2 + color3 + color4 + color5;
                const RGBs averageColor = sumOfColors*(1.0f / 5.0f);
                outputRow[x] = averageColor;
            }
        }
    }
    saveImageStub(outputImage.access());
}
```

<!-- ==== PAGE 479 ==== -->

### RGB 到 YUV 转换示例

本示例将二维图像从 RGB 格式转换为 YUV 格式。它演示了将两幅图像存储于二维 SoA n_container 中如何提高性能。

```cpp
#include <iostream>
#include <sdlt/sdlt.h>
using namespace sdlt;
#define WIDTH 1024
#define HEIGHT 1024
struct RGBs {
    float r;
    float g;
    float b;
};
struct YUVs {
    float y;
    float u;
    float v;
    
    YUVs(){ };
    YUVs& operator=(const RGBs &tmp){
        y = 0.229f * tmp.r + 0.587f * tmp.g + 0.114f * tmp.b;
        u = -0.147f * tmp.r - 0.289f * tmp.g + 0.436f * tmp.b;
        v = 0.615 * tmp.r - 0.515f * tmp.g - 0.100 * tmp.b;
        return *this;
    }
    YUVs(const RGBs &tmp){
        y = 0.229f * tmp.r + 0.587f * tmp.g + 0.114f * tmp.b;
        u = -0.147f * tmp.r - 0.289f * tmp.g + 0.436f * tmp.b;
        v = 0.615 * tmp.r - 0.515f * tmp.g - 0.100 * tmp.b;
   }
};
SDLT_PRIMITIVE(RGBs, r, g, b)
SDLT_PRIMITIVE(YUVs, y, u, v)
int main(){
    typedef layout::soa<> LayoutT;
    n_extent_t<int, int> extents(HEIGHT, WIDTH);
    /*  Creating a typedef for SoA N-dimensional container.
        RGBTy and YUVTy are user defined structures whose collection needs to be stored in SoA 
format in memory.
        Layout in memory specified as layout::soa.
        In the below case N-dimensional SoA container is used in 2-D context
    */
    typedef sdlt::n_container< RGBs, LayoutT, decltype(extents) > ContainerRGB;
    typedef sdlt::n_container< YUVs, LayoutT, decltype(extents) > ContainerYUV;
    //Instantiate Input and Output Containers
    ContainerRGB inputRGB(extents);
    ContainerYUV outputYUV(extents);
    auto input = inputRGB.const_access();   //Get Constant Accessor object for inputRGB
    auto output = outputYUV.access();       //Get Accessor object for outputYUV
```

<!-- ==== PAGE 480 ==== -->

```cpp
    //Select the iteration range in each dimension
    const auto iRGB1 = bounds_d<1>(input);  //bound_d<1>(input);
    const auto iRGB0 = bounds_d<0>(input);  //bound_d<0>(input);
    for(int y = iRGB0.lower(); y < iRGB0.upper(); y++)
    {
        #pragma simd
        for (int x = iRGB1.lower(); x < iRGB1.upper(); x++){
            const RGBs temp1 = input[y][x];
            YUVs temp2 = temp1;
            output[y][x] = temp2;
        }
    }
    return 0;
}
```

## Intel® C++ 类库（Intel® C++ Class Libraries）

Intel® C++ 类库支持单指令多数据（Single-Instruction, Multiple-Data，SIMD）操作。SIMD 操作的原理是通过并行处理来利用微处理器架构。并行处理的效果是以更少的时钟周期提高数据吞吐量。其目标是提升复杂且计算密集的音频、视频和图形数据比特流的应用程序性能。

### 硬件和软件要求

Intel® C++ 类库是从 Intel® 处理器上可用的指令扩展中抽象出来的函数。

### 库的详细信息

用于 SIMD 操作的 Intel® C++ 类库提供了便捷的接口，用于访问上述处理器的底层指令。这些处理器指令扩展使用单指令多数据（SIMD）技术实现并行处理，如下图所示。

### SIMD 数据流

使用单条指令执行四次操作，可使该特定指令的效率提高四倍。

这些新的处理器指令可以通过汇编内联（assembly inlining）、内建函数（intrinsics）或 C++ SIMD 类来实现。比较使用每种可用接口将四个 32 位浮点值相加所需的编码：

<!-- ==== PAGE 481 ==== -->

#### 内联、内建函数与类库之间的比较

下表显示了使用汇编内联、内建函数和类库对四个单精度浮点值进行加法运算。可以看到使用 Intel C++ SIMD 类库编码要容易得多。除了更少的击键次数和更少的代码行之外，其符号表示与 C++ 中的标准符号类似，使得实现比其它方法容易得多。

| 汇编内联 | 内建函数（Intrinsics） | SIMD 类库 |
| ---- | ---- | ---- |
| ```cpp<br>... __m128 a,b,c;<br>__asm{ movaps xmm0,b<br>movaps xmm1,c addps<br>xmm0,xmm1 movaps a,<br>xmm0 } ...``` | ```cpp<br>#include <xmmintrin.h> ...<br>__m128 a,b,c; a =<br>_mm_add_ps(b,c); ...``` | ```cpp<br>#include <fvec.h> ...<br>F32vec4 a,b,c; a = b<br>+c; ...``` |

### C++ 类与 SIMD 操作

使用 C++ 类进行 SIMD 操作允许在单个操作中处理数据数组或向量。考虑两个向量 A 和 B 的加法，其中每个向量包含四个元素。使用整型向量类，A[i] 和 B[i] 这两个数组中各元素按照下面示例片段中典型的循环逐元素相加方法求和：

```cpp
int a[4], b[4], c[4]; 
for (i=0; i<4; i++) /* needs four iterations */ 
c[i] = a[i] + b[i]; /* computes c[0], c[1], c[2], c[3] */
```

以下示例显示使用整型类通过一次操作获得相同的结果，展示了使用 Ivec 类进行元素相加的 SIMD 方法：

```cpp
Is16vec4 ivecA, ivecB, ivec C; /*needs one iteration*/ 
ivecC = ivecA + ivecB; /*computes ivecC0, ivecC1, ivecC2, ivecC3 */
```

### 可用类

C++ SIMD 类提供了使用 C++ 典型机制难以实现的并行性。下表显示了 C++ 类如何使用 SIMD 类和库。

#### SIMD 向量类

| 指令集 | 类 | 有符号性 | 数据类型 | 位宽 | 元素数 | 头文件 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| MMX™ 技术 | I64vec1 | 未指定 | __m64 | 64 | 1 | ivec.h |
| MMX™ 技术 | I32vec2 | 未指定 | int | 32 | 2 | ivec.h |
| MMX™ 技术 | Is32vec2 | 有符号 | int | 32 | 2 | ivec.h |
| MMX™ 技术 | Iu32vec2 | 无符号 | int | 32 | 2 | ivec.h |
| MMX™ 技术 | I16vec4 | 未指定 | short | 16 | 4 | ivec.h |
| MMX™ 技术 | Is16vec4 | 有符号 | short | 16 | 4 | ivec.h |
| MMX™ 技术 | Iu16vec4 | 无符号 | short | 16 | 4 | ivec.h |
| MMX™ 技术 | I8vec8 | 未指定 | char | 8 | 8 | ivec.h |
| MMX™ 技术 | Is8vec8 | 有符号 | char | 8 | 8 | ivec.h |

<!-- ==== PAGE 482 ==== -->

| 指令集 | 类 | 有符号性 | 数据类型 | 位宽 | 元素数 | 头文件 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| MMX™ 技术 | Iu8vec8 | 无符号 | char | 8 | 8 | ivec.h |
| Intel® 流式 SIMD 扩展（Intel® SSE） | F32vec4 | 未指定 | float | 32 | 4 | fvec.h |
| Intel® 流式 SIMD 扩展（Intel® SSE） | F32vec1 | 未指定 | float | 32 | 1 | fvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | F64vec2 | 未指定 | double | 64 | 2 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I128vec1 | 未指定 | __m128i | 128 | 1 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I64vec2 | 未指定 | long int | 64 | 2 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I32vec4 | 未指定 | int | 32 | 4 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Is32vec4 | 有符号 | int | 32 | 4 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Iu32vec4 | 无符号 | int | 32 | 4 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I16vec8 | 未指定 | int | 16 | 8 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Is16vec8 | 有符号 | int | 16 | 8 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Iu16vec8 | 无符号 | int | 16 | 8 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | I8vec16 | 未指定 | char | 8 | 16 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Is8vec16 | 有符号 | char | 8 | 16 | dvec.h |
| Intel® 流式 SIMD 扩展 2（Intel® SSE2） | Iu8vec16 | 无符号 | char | 8 | 16 | dvec.h |
| Intel® 高级矢量扩展（Intel® AVX） | F32vec8 | 未指定 | float | 32 | 8 | dvec.h |
| Intel® 高级矢量扩展（Intel® AVX） | F64vec4 | 未指定 | double | 64 | 4 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | F32vec16 | 未指定 | float | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | F64vec8 | 未指定 | double | 64 | 8 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | M512vec | 未指定 | __m512i | 512 | 1 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | I32vec16 | 未指定 | int | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Is32vec16 | 有符号 | int | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Iu32vec16 | 无符号 | int | 32 | 16 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | I64vec8 | 未指定 | long int | 64 | 8 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Is64vec8 | 有符号 | long int | 64 | 8 | dvec.h |
| Intel® 高级矢量扩展 512（Intel® AVX-512）基础 | Iu64vec8 | 无符号 | long int | 64 | 8 | dvec.h |

<!-- ==== PAGE 483 ==== -->

| 指令集 | 类 | 有符号性 | 数据类型 | 位宽 | 元素数 | 头文件 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Intel® AVX-512 字节和字指令（BWI） | I16vec32 | 未指定 | int | 16 | 32 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Is16vec32 | 有符号 | int | 16 | 32 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Iu16vec32 | 无符号 | int | 16 | 32 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | I8vec64 | 未指定 | int | 8 | 64 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Is8vec64 | 有符号 | int | 8 | 64 | dvec.h |
| Intel® AVX-512 字节和字指令（BWI） | Iu8vec64 | 无符号 | int | 8 | 64 | dvec.h |

大多数类对所有数据类型都包含类似的功能，并由所有可用的内建函数表示。然而，某些能力在从一种数据类型转换到另一种数据类型时会遭受性能损失，因此被排除在个别类之外。

注意：使用立即值（immediate values）且难以在类中表达的内建函数没有实现。例如：

- _mm_shuffle_ps
- _mm_shuffle_pi16
- _mm_shuffle_ps
- _mm_extract_pi16
- _mm_insert_pi16

#### 使用头文件访问类

所需的类头文件随 Intel® oneAPI DPC++/C++ Compiler 安装到 include 目录中。要启用这些类，请在程序文件中使用 #include 指令，如下表所示。

启用类的包含指令：

| 指令集扩展 | 包含指令 |
| ---- | ---- |
| MMX™ 技术 | #include \<ivec.h\> |
| Intel® SSE | #include \<fvec.h\> |
| Intel® SSE2 | #include \<dvec.h\> |
| Intel® 流式 SIMD 扩展 3（Intel® SSE3） | #include \<dvec.h\> |
| Intel® 流式 SIMD 扩展 4（Intel® SSE4） | #include \<dvec.h\> |
| Intel® AVX | #include \<dvec.h\> |

自上而下的每个后续文件都包含前一个类。如果只想同时使用 Ivec 和 Fvec 类，只需包含 fvec.h。同样，要使用包括 Intel® SSE2 类在内的所有类，只需包含 dvec.h 文件。

<!-- ==== PAGE 484 ==== -->

### 使用注意事项（Usage Precautions）

使用 C++ 类时，应遵循一些通用准则。每个类更详细的使用规则列在整型向量类（Integer Vector Classes）和浮点向量类（Floating-point Vector Classes）中。

#### 清空 MMX™ 技术寄存器

如果同时使用 Ivec 和 Fvec 类，程序可能会将 Ivec 类调用的 MMX™ 技术指令与 Fvec 类调用的 Intel® 架构浮点指令混用。x87 浮点指令存在于以下 Fvec 函数中：

- fvec 构造函数
- 调试函数（cout 和元素访问）
- rsqrt_nr

注意：MMX™ 技术寄存器是浮点寄存器的别名，因此在发出 x87 浮点指令之前，应使用 EMMS 指令内建函数清空 MMX™ 技术状态。

示例：

| 用法 | 说明 |
| ---- | ---- |
| ivecA = ivecA & ivecB; | 使用 MMX™ 技术指令的 Ivec 逻辑操作。 |
| empty (); | 创建清空状态。 |
| cout << f32vec4a; | 使用 x87 浮点指令的 F32vec4 操作。 |

小心：未能清空 MMX™ 技术寄存器可能因寄存器状态不正确而导致错误执行或性能不佳。

### C++ SIMD 类的能力

每个 C++ SIMD 类的基本能力包括：

- 计算（Computation）
- 水平数据支持（Horizontal data support）
- 分支压缩/消除（Branch compression/elimination）
- 缓存提示（Caching hints）

理解这些能力中的每一个以及它们如何交互，对于实现预期结果至关重要。

#### 计算

SIMD C++ 类为大多数算术运算提供垂直运算符支持，包括移位和饱和（saturation）。

计算操作包括：+、-、*、/、倒数（rcp 和 rcp_nr）、平方根（sqrt）和倒数平方根（rsqrt 和 rsqrt_nr）。

rcp 和 rsqrt 操作是近似指令，具有非常短的延迟，产生至少 12 位精度的结果。如果在非 Intel 处理器上使用，可能会得到不同的答案。rcp_nr 和 rsqrt_nr 操作使用软件求精技术来提高近似值的精度，对性能的影响最小。（nr 代表 Newton-Raphson，一种使用近似结果提高性能的数学技术。）

<!-- ==== PAGE 485 ==== -->

#### 水平数据支持

C++ SIMD 类为某些算术操作提供水平支持。术语"水平"表示在一个向量的各元素之间进行计算，而不是在两个不同向量之间进行的逐元素垂直操作。

add_horizontal、unpack_low 和 pack_sat 函数是水平数据支持的示例。此支持使得某些无法利用 SIMD 指令全部潜力的算法得以实现。

Shuffle 内建函数是水平数据流的另一个示例。由于其立即参数，shuffle 内建函数不在 C++ 类中表达。然而，C++ 类实现允许将 shuffle 内建函数与其它 C++ 函数混合使用。例如：

```cpp
F32vec4 fveca, fvecb, fvecd; 
fveca += fvecb; 
fvecd = _mm_shuffle_ps(fveca,fvecb,0);
```

#### 分支压缩与消除

SIMD 架构中的分支可能复杂且代价高昂。SIMD C++ 类提供使用逻辑运算、max 和 min 函数、条件选择（conditional selects）和比较来消除分支的函数。考虑以下示例：

```cpp
short a[4], b[4], c[4];
for (i=0; i<4; i++) 
c[i] = a[i] > b[i] ? a[i] : b[i];
```

此操作与 i 的值无关。对于每个 i，结果可能是 A 或 B，取决于实际值。完全消除分支的一种简单方法是使用 select_gt 函数，如下所示：

```cpp
Is16vec4 a, b, c 
c = select_gt(a, b, a, b)
```

#### 缓存提示

Intel® 流式 SIMD 扩展提供预取（prefetching）和流式（streaming）提示。预取数据可以最大限度地减少内存延迟的影响。流式提示允许指定某些数据不应被缓存。

## 整型向量类（Integer Vector Classes）

Ivec 类使用各种大小的整型向量提供单指令多数据（SIMD）处理接口。类层次结构如下图所示。

### Ivec 类层次结构

<!-- ==== PAGE 486 ==== -->

M64 和 M128 类定义了 __m64 和 __m128i 数据类型，其余 Ivec 类都派生自它们。第一代子类（中间类）基于 128、64、32、16 和 8 位的元素大小派生：

I128vec1, I64vec1, I64vec2, I32vec2, I32vec4, I16vec4, I16vec8, I8vec8, I8vec16

第二代指定有符号性：

Is64vec2, Iu64vec2, Is32vec2, Iu32vec2, Is32vec4, Iu32vec4, Is16vec4, Iu16vec4, Is16vec8, Iu16vec8, Is8vec8, Iu8vec8, Is8vec16, Iu8vec16

小心：混合使用 M64 和 M128 数据类型将导致意外行为。

### 术语与语法

以下是本章中用于描述类及其相关操作功能的特殊术语和语法。

#### Ivec 类语法约定

每个类的名称使用以下通用格式表示数据类型、有符号性、位大小和元素数量：

```
<type><signedness><bits>vec<elements>
{ F | I } { s | u } { 128 | 64 | 32 | 16 | 8 } vec { 16 | 8 | 4 | 2 | 1 }
```

其中：

- type 表示浮点（F）或整型（I）。
- signedness 表示有符号（s）或无符号（u）。对于 Ivec 类，将此字段留空表示中间类。对于 Fvec 类，此字段为空，因为没有无符号 Fvec 类。
- bits 指定每个元素的位数。
- elements 指定元素数量。

#### 特殊术语与约定

以下术语用于定义本手册中定义的类和操作的功能与特性。

- 最近公共祖先（Nearest Common Ancestor）：两个大小相同的类的中间类或父类。例如，Iu8vec8 和 Is8vec8 的最近公共祖先是 I8vec8，而 Iu8vec8 与 I16vec4 之间的最近公共祖先是 M64。
- 类型转换（Casting）：将数据类型从一类更改为另一类。当操作使用不同数据类型作为操作数时，操作的返回值必须赋给单一数据类型，并且一个或多个数据类型必须转换为所需的数据类型。这种转换称为类型转换（typecast）。虽然类型转换偶尔是自动的，但在非自动的情况下，必须使用特殊语法显式地自行进行类型转换。
- 运算符重载（Operator Overloading）：能够在给定类的用户自定义数据类型上使用各种运算符。对于 Ivec 和 Fvec 类，一旦声明了变量，就可以进行加、减、乘以及一系列操作。每个类族接受指定范围的运算符，并且必须遵守头文件中定义的有关类型转换和运算符重载的规则与限制。

#### 运算符规则

要使用 Ivec 类的运算符，必须使用以下三种语法约定之一，其中：

- [ operator ] 表示运算符（例如，&、| 或 ^）
- [ Ivec_Class ] 表示 Ivec 类
- R、A、B 变量使用相关的 Ivec 类声明

<!-- ==== PAGE 487 ==== -->

**约定一**

语法：

```
[ Ivec_Class ] R = [ Ivec_Class ] A [ operator ][ Ivec_Class ] B
```

示例：

```cpp
 I64vec1 R = I64vec1 A & I64vec1 B;
```

**约定二**

语法：

```
[ Ivec_Class ] R =[ operator ] ([ Ivec_Class ] A,[ Ivec_Class ] B)
```

示例：

```cpp
 I64vec1 R = andnot(I64vec1 A, I64vec1 B);
```

**约定三**

语法：

```
[ Ivec_Class ] R [ operator ]= [ Ivec_Class ] A
```

示例：

```cpp
 I64vec1 R &= I64vec1 A;
```

##### 主要运算符规则汇总

下表列出了自动和显式的符号与大小类型转换。显式意味着在没有显式类型转换的情况下混合不同类型是非法的。自动意味着可以自由混合类型，编译器将为你进行类型转换。

| 运算符 | 符号类型转换 | 大小类型转换 | 其它类型转换要求 |
| ---- | ---- | ---- | ---- |
| 赋值 | 不适用 | 不适用 | 不适用 |
| 逻辑 | 自动 | 自动（向左） | 赋值右侧非逻辑表达式中使用不同类型时需要显式类型转换。 |
| 加法和减法 | 自动 | 显式 | 不适用 |
| 乘法 | 自动 | 显式 | 不适用 |
| 移位 | 自动 | 显式 | 需要类型转换以确保算术移位。 |
| 比较 | 自动 | 显式 | 对于有符号类的小于或大于操作，需要显式类型转换。 |
| 条件选择 | 自动 | 显式 | 对于有符号类的小于或大于操作，需要显式类型转换。 |

<!-- ==== PAGE 488 ==== -->

#### 数据声明与初始化

下表列出了所有类大小的构造函数声明和数据初始化的字面示例。所有值均按最高有效元素在左侧、最低有效元素在右侧的方式初始化。

| 操作 | 类 | 语法 |
| ---- | ---- | ---- |
| 声明 | M128 | I128vec1 A; Iu8vec16 A; |
| 声明 | M64 | I64vec1 A; Iu8vec8 A; |
| __m128 初始化 | M128 | I128vec1 A(__m128 m); Iu16vec8(__m128 m); |
| __m64 初始化 | M64 | I64vec1 A(__m64 m); Iu8vec8 A(__m64 m); |
| __int64 初始化 | M64 | I64vec1 A = __int64 m; Iu8vec8 A =__int64 m; |
| int i 初始化 | M64 | I64vec1 A = int i; Iu8vec8 A = int i; |
| int 初始化 | I32vec2 | I32vec2 A(int A1, int A0); Is32vec2 A(signed int A1, signed int A0); Iu32vec2 A(unsigned int A1, unsigned int A0); |
| int 初始化 | I32vec4 | I32vec4 A(int A3, int A2, int A1, int A0); Is32vec4 A(signed int A3, ..., signed int A0); Iu32vec4 A(unsigned int A3, ..., unsigned int A0); |
| short int 初始化 | I16vec4 | I16vec4 A(short A3, short A2, short A1, short A0); Is16vec4 A(signed short A3, ..., signed short A0); Iu16vec4 A(unsigned short A3, ..., unsigned short A0); |
| short int 初始化 | I16vec8 | I16vec8 A(short A7, short A6, ..., short A1, short A0); Is16vec8 A(signed A7, ..., signed short A0); Iu16vec8 A(unsigned short A7, ..., unsigned short A0); |
| char 初始化 | I8vec8 | I8vec8 A(char A7, char A6, ..., char A1, char A0); |

<!-- ==== PAGE 489 ==== -->

| 操作 | 类 | 语法 |
| ---- | ---- | ---- |
| char 初始化 | I8vec8 | Is8vec8 A(signed char A7, ..., signed char A0); Iu8vec8 A(unsigned char A7, ..., unsigned char A0); |
| char 初始化 | I8vec16 | I8vec16 A(char A15, ..., char A0); Is8vec16 A(signed char A15, ..., signed char A0); Iu8vec16 A(unsigned char A15, ..., unsigned char A0); |

#### 赋值运算符

任何 Ivec 对象都可以赋给任何其它 Ivec 对象；从一个 Ivec 对象到另一个对象的赋值转换是自动的。例如：

```cpp
Is16vec4 A;
Is8vec8 B;
I64vec1 C;
A = B; /* assign Is8vec8 to Is16vec4 */
B = C; /* assign I64vec1 to Is8vec8 */
B = A & C; /* assign M64 result of '&' to Is8vec8 */
```

#### 逻辑运算符

逻辑运算符使用下表中列出的符号和内建函数。

| 按位操作 | 标准运算符符号 | 带赋值的运算符符号 | 标准语法用法 | 带赋值的语法用法 | 对应内建函数 |
| ---- | ---- | ---- | ---- | ---- | ---- |
| AND | & | &= | R = A & B | R &= A | _mm_and_si64<br>_mm_and_si128 |
| OR | \| | \|= | R = A \| B | R \|= A | _mm_and_si64<br>_mm_and_si128 |
| XOR | ^ | ^= | R = A^B | R ^= A | _mm_and_si64<br>_mm_and_si128 |
| ANDNOT | andnot | 不适用 | R = A andnot B | 不适用 | _mm_and_si64<br>_mm_and_si128 |

#### 示例与其它例外

- A 和 B 转换为 M64。结果赋给 Iu8vec8：

```cpp
I64vec1 A;
Is8vec8 B;
```

<!-- ==== PAGE 490 ==== -->

```cpp
Iu8vec8 C;
C = A & B;
```

- 相同大小和符号性的运算符返回最近公共祖先：

```cpp
I32vec2 R = Is32vec2 A ^ Iu32vec2 B;
```

- A&B 返回 M64，转换为 Iu8vec8：

```cpp
C = Iu8vec8(A&B)+ C;
```

- 当 A 和 B 属于同一类时，返回相同类型。当 A 和 B 属于不同类时，返回值是最近公共祖先的返回类型。

##### Ivec 逻辑运算符重载

以下表中列出的逻辑运算符对不同类组合返回的值，适用于 A 和 B 属于不同类的情况。

| 返回值 | AND | OR | XOR | NAND | 操作数 A | 操作数 B |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| I64vec1 R | & | \| | ^ | andnot | I[s\|u]64vec2 A | I[s\|u]64vec2 B |
| I64vec2 R | & | \| | ^ | andnot | I[s\|u]64vec2 A | I[s\|u]64vec2 B |
| I32vec2 R | & | \| | ^ | andnot | I[s\|u]32vec2 A | I[s\|u]32vec2 B |
| I32vec4 R | & | \| | ^ | andnot | I[s\|u]32vec4 A | I[s\|u]32vec4 B |
| I16vec4 R | & | \| | ^ | andnot | I[s\|u]16vec4 A | I[s\|u]16vec4 B |
| I16vec8 R | & | \| | ^ | andnot | I[s\|u]16vec8 A | I[s\|u]16vec8 B |
| I8vec8 R | & | \| | ^ | andnot | I[s\|u]8vec8 A | I[s\|u]8vec8 B |
| I8vec16 R | & | \| | ^ | andnot | I[s\|u]8vec16 A | I[s\|u]8vec16 B |

##### 带赋值的 Ivec 逻辑运算符重载

对于带赋值的逻辑运算符，R 的返回值始终与预先声明的 R 的数据类型相同，如下表所列：

| 返回类型 | 左侧 | AND | OR | XOR | 右侧（任何 Ivec 类型） |
| ---- | ---- | ---- | ---- | ---- | ---- |
| I128vec1 | I128vec1 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I64vec1 | I64vec1 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I64vec2 | I64vec2 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |

<!-- ==== PAGE 491 ==== -->

| 返回类型 | 左侧 | AND | OR | XOR | 右侧（任何 Ivec 类型） |
| ---- | ---- | ---- | ---- | ---- | ---- |
| I[x]32vec4 | I[x]32vec4 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]32vec2 | I[x]32vec2 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]16vec8 | I[x]16vec8 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]16vec4 | I[x]16vec4 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]8vec16 | I[x]8vec16 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |
| I[x]8vec8 | I[x]8vec8 R | &= | \|= | ^= | I[s\|u][N]vec[N] A; |

#### 加法和减法运算符

当右侧操作数符号不同时，加法和减法运算符返回最近公共祖先的类。以下代码片段展示了用法示例及其它例外。

- 返回最近公共祖先类型 I16vec4：

```cpp
Is16vec4 A;
Iu16vec4 B;
I16vec4 C;
C = A + B;
```

- 返回左侧操作数类型：

```cpp
Is16vec4 A;
Iu16vec4 B;
A += B;
B -= A;
```

- 显式将 B 转换为 Is16vec4：

```cpp
Is16vec4 A,C;
Iu32vec24 B;
C = A + C;
C = A + (Is16vec4)B;
```

下表列出加法和减法运算符及其对应的内建函数：

| 操作 | 符号 | 语法 | 对应内建函数 |
| ---- | ---- | ---- | ---- |
| 加法 | +<br>+= | R = A + B<br>R += A | _mm_add_epi64<br>_mm_add_epi32<br>_mm_add_epi16<br>_mm_add_epi8<br>_mm_add_pi32<br>_mm_add_pi16<br>_mm_add_pi8 |
| 减法 | -<br>-= | R = A - B<br>R -= A | _mm_sub_epi64<br>_mm_sub_epi32<br>_mm_sub_epi16<br>_mm_sub_epi8<br>_mm_sub_pi32<br>_mm_sub_pi16<br>_mm_sub_pi8 |

<!-- ==== PAGE 492 ==== -->

##### 加法和减法运算符重载

下表列出了当右侧操作数符号不同时，类组合的加法和减法返回值。两个操作数必须大小相同，否则必须显式指明类型转换。

| 返回值 | 加 | 减 | 右侧操作数（A） | 右侧操作数（B） |
| ---- | ---- | ---- | ---- | ---- |
| I64vec2 R | + | - | I[s\|u]64vec2 A | I[s\|u]64vec2 B |
| I32vec4 R | + | - | I[s\|u]32vec4 A | I[s\|u]32vec4 B |
| I32vec2 R | + | - | I[s\|u]32vec2 A | I[s\|u]32vec2 B |
| I16vec8 R | + | - | I[s\|u]16vec8 A | I[s\|u]16vec8 B |
| I16vec4 R | + | - | I[s\|u]16vec4 A | I[s\|u]16vec4 B |
| I8vec8 R | + | - | I[s\|u]8vec8 A | I[s\|u]8vec8 B |
| I8vec16 R | + | - | I[s\|u]8vec2 A | I[s\|u]8vec16 B |

##### 带赋值的加法和减法

下表列出了带赋值的加法和减法运算符操作数的返回数据类型值。左侧操作数决定返回值的大小和符号性。右侧操作数必须与左侧操作数大小相同；否则必须使用显式类型转换。

| 返回值 | 左侧操作数 | 加 | 减 | 右侧操作数 |
| ---- | ---- | ---- | ---- | ---- |
| I[x]32vec4 | I[x]32vec2 R | += | -= | I[s\|u]32vec4 A; |
| I[x]32vec2 | I[x]32vec2 R | += | -= | I[s\|u]32vec2 A; |
| I[x]16vec8 | I[x]16vec8 | += | -= | I[s\|u]16vec8 A; |
| I[x]16vec4 | I[x]16vec4 | += | -= | I[s\|u]16vec4 A; |
| I[x]8vec16 | I[x]8vec16 | += | -= | I[s\|u]8vec16 A; |

<!-- ==== PAGE 493 ==== -->

| 返回值 | 左侧操作数 | 加 | 减 | 右侧操作数 |
| ---- | ---- | ---- | ---- | ---- |
| I[x]8vec8 | I[x]8vec8 | += | -= | I[s\|u]8vec8 A; |

#### 乘法运算符

乘法运算符只能接受和返回 I[s|u]16vec4 或 I[s|u]16vec8 类的数据类型，如以下示例所示：

- 显式将 B 转换为 Is16vec4：

```cpp
Is16vec4 A,C; 
Iu32vec2 B; 
C = A * C; 
C = A * (Is16vec4)B; 
```

- 返回最近公共祖先类型 I16vec4：

```cpp
Is16vec4 A; 
Iu16vec4 B; 
I16vec4 C; 
C = A + B; 
```

- mul_high 和 mul_add 函数只接受 Is16vec4 数据：

```cpp
Is16vec4 A,B,C,D; 
C = mul_high(A,B);
D = mul_add(A,B);
```

##### 乘法运算符及其对应内建函数

| 符号 | 语法用法 | 内建函数 |
| ---- | ---- | ---- |
| *<br>*= | R = A * B<br>R *= A | _mm_mullo_pi16<br>_mm_mullo_epi16 |
| mul_high | 不适用<br>R = mul_high(A, B) | _mm_mulhi_pi16<br>_mm_mulhi_epi16 |
| mul_add | 不适用<br>R = mul_high(A, B) | _mm_madd_pi16<br>_mm_madd_epi16 |

##### 乘法运算符重载

乘法返回运算符始终返回最近公共祖先，如下表所列。两个操作数必须为 16 位大小，否则必须显式指明类型转换。

| R | 乘 | 操作数 A | 操作数 B |
| ---- | ---- | ---- | ---- |
| I16vec4 R | * | I[s\|u]16vec4 A | I[s\|u]16vec4 B |
| I16vec8 R | * | I[s\|u]16vec8 A | I[s\|u]16vec8 B |

<!-- ==== PAGE 494 ==== -->

| R | 乘 | 操作数 A | 操作数 B |
| ---- | ---- | ---- | ---- |
| Is16vec4 R | mul_add | Is16vec4 A | Is16vec4 B |
| Is16vec8 | mul_add | Is16vec8 A | Is16vec8 B |
| Is32vec2 R | mul_high | Is16vec4 A | Is16vec4 B |
| Is32vec4 R | mul_high | s16vec8 A | Is16vec8 B |

##### 带赋值的乘法

下表列出了带赋值的乘法运算符操作数的返回值和数据类型赋值。所有操作数大小必须为 16 字节。如果操作数大小不正确，必须使用显式类型转换。

| 返回值 | 左侧操作数 | 乘 | 右侧操作数 |
| ---- | ---- | ---- | ---- |
| I[x]16vec8 | I[x]16vec8 | *= | I[s\|u]16vec8 A; |
| I[x]16vec4 | I[x]16vec4 | *= | I[s\|u]16vec4 A; |

#### 移位运算符

右移位参数可以是任何整数或 Ivec 值，并隐式转换为 M64 数据类型。<< 的第一个或左侧操作数可以是除 I[s|u]8vec[8|16] 之外的任何类型。例如：

- 自动的大小和符号转换：

```cpp
Is16vec4 A,C;
Iu32vec2 B;
C = A;
```

- A&B 返回 I16vec4，必须转换为 Iu16vec4 以确保逻辑移位而非算术移位：

```cpp
Is16vec4 A, C;
Iu16vec4 B, R;
R = (Iu16vec4)(A & B) C;
```

- A&B 返回 I16vec4，必须转换为 Is16vec4 以确保算术移位而非逻辑移位：

```cpp
R = (Is16vec4)(A & B) C;
```

##### 移位运算符及其对应内建函数

| 操作 | 符号 | 语法用法 | 内建函数 |
| ---- | ---- | ---- | ---- |
| 左移 | <<<br>&= | R = A << B<br>R &= A | _mm_sll_si64<br>_mm_slli_si64<br>_mm_sll_pi32<br>_mm_slli_pi32<br>_mm_sll_pi16<br>_mm_slli_pi16 |
| 右移 | >><br>R = A >> B<br>R >>= A | _mm_srl_si64 | |

<!-- ==== PAGE 495 ==== -->

| 操作 | 符号 | 语法用法 | 内建函数 |
| ---- | ---- | ---- | ---- |
| 右移 | >> | R = A >> B<br>R >>= A | _mm_srli_si64<br>_mm_srl_pi32<br>_mm_srli_pi32<br>_mm_srl_pi16<br>_mm_srli_pi16<br>_mm_sra_pi32<br>_mm_srai_pi32<br>_mm_sra_pi16<br>_mm_srai_pi16 |

##### 移位运算符重载

带符号数据类型的右移操作使用算术移位。所有无符号和中间类对应逻辑移位。下表列出了返回类型如何由第一个参数类型确定：

| 选项 | R | 右移 | 左移 | A | B |
| ---- | ---- | ---- | ---- | ---- | ---- |
| 逻辑 | I64vec1 | >><br>>> = | <<<br><<= | I64vec1 A; | I64vec1 B; |
| 逻辑 | I32vec2 | >><br>>> = | <<<br><<= | I32vec2 A | I32vec2 B; |
| 算术 | Is32vec2 | >><br>>> = | <<<br><<= | Is32vec2 A | I[s\|u][N]vec[N] B; |
| 逻辑 | Iu32vec2 | >><br>>> = | <<<br><<= | Iu32vec2 A | I[s\|u][N]vec[N] B; |
| 逻辑 | I16vec4 | >><br>>> = | <<<br><<= | I16vec4 A | I16vec4 B |
| 算术 | Is16vec4 | >><br>>> = | <<<br><<= | Is16vec4 A | I[s\|u][N]vec[N] B; |
| 逻辑 | Iu16vec4 | >><br>>> = | <<<br><<= | Iu16vec4 A | I[s\|u][N]vec[N] B; |

#### 比较运算符

相等和不相等比较操作数可以混合符号性，但大小必须相同。小于和大于的比较运算符必须具有相同的符号和大小。例如：

- 相等/不相等比较操作返回最近公共祖先：

```cpp
Iu8vec8 A;
Is8vec8 B;
```

<!-- ==== PAGE 496 ==== -->

```cpp
I8vec8 C;
C = cmpneq(A,B);
```

- 相等/不相等比较需要针对不同大小的元素进行类型转换：

```cpp
Iu8vec8 A, C;
Is16vec4 B;
C = cmpeq(A,(Iu8vec8)B);
```

- 小于和大于比较需要针对符号或大小差异进行类型转换：

```cpp
Iu16vec4 A;
Is16vec4 B, C;
C = cmpge((Is16vec4)A,B);
C = cmpgt(B,C);
```

##### 不相等比较符号及对应内建函数

| 比较运算符 | 语法 | 内建函数 |
| ---- | ---- | ---- |
| 相等 | cmpeq<br>R = cmpeq(A, B) | _mm_cmpeq_pi32<br>_mm_cmpeq_pi16<br>_mm_cmpeq_pi8 |
| 不相等 | cmpneq<br>R = cmpneq(A, B) | _mm_cmpeq_pi32<br>_mm_cmpeq_pi16<br>_mm_cmpeq_pi8<br>_mm_andnot_si64 |
| 大于 | cmpgt<br>R = cmpgt(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8 |
| 大于或等于 | cmpge<br>R = cmpge(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8<br>_mm_andnot_si64 |
| 小于 | cmplt<br>R = cmplt(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8 |
| 小于或等于 | cmple<br>R = cmple(A, B) | _mm_cmpgt_pi32<br>_mm_cmpgt_pi16<br>_mm_cmpgt_pi8<br>_mm_andnot_si64 |

##### 比较运算符重载

比较运算符有一个限制，即操作数的大小和符号必须如下表所列。
