<!-- ==== PAGE 436 ==== -->

| Layout | 说明 |
| --- | --- |
| 注意：如果行的长度在编译时未知，可考虑添加一个固定为 `fixed<Number>` 的额外维度，并按该 `fixed<NumberT>` 划分该行。 | |
| `layout::aos_by_struct` | 按结构体访问的结构数组（Array of Structures Accessed by Struct）：Primitive（原始数据类型）以原生格式在内存中紧邻排列（back to back），访问通过结构体或成员访问进行。嵌套结构体会以嵌套方式沿结构体成员向下深入。 |
| `layout::aos_by_stride` | 按步长访问的结构数组（Array of Structures Accessed by Stride）：Primitive 以原生格式在内存中紧邻排列，并通过指向内置类型的指针访问，指针带有用于容纳 Primitive 大小的步长（stride）。如果 aos_by_struct 无法向量化，此布局可能很有用。 |

这些类为空，仅用于按指定布局对容器进行特化。

### Shape（形状）

可变参数模板类 `n_extent_t` 描述 n 维容器的形状。具体而言，即维度数量以及每个维度的大小。

**语法**

```cpp
template<typename... TypeListT>
class n_extent_t
```

**说明**

`n_extent_t` 将容器的形状表示为每个维度大小组成的序列。每个维度的大小可由不同类型的值表示。这种灵活性使得同一个接口既可以用于声明维度在编译时完全已知（使用 `fixed<int NumberT>`）的 `n_extents_t`，也可以用于仅在运行时才知道（使用 `int`）的 `n_extents_t`，或者仅在运行时才知道但保证是对齐（`aligned<int Alignment>`）的倍数的 `n_extents_t`。有关详细信息，请参阅「Number Representation（数值表示）」一节。

下表提供有关 `n_extent_t` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的大小应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。每个描述相应维度大小（extent）的值，其类型必须为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`，按 C++ 下标的常规顺序——从外层到内层。 |

下表提供有关 `n_extent_t` 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int rank;` | 维度数量。 |
| `static constexpr int row_dimension = rank-1;` | 最后一个维度（行，row）的索引。 |

<!-- ==== PAGE 437 ==== -->

| 成员 | 说明 |
| --- | --- |
| `n_extent_t()` | 要求：`TypeListT` 中的每个类型都可默认构造。效果：构造 `n_extent_t`，使用 `TypeListT` 中每个类型的默认值作为维度大小。一般而言，只有当每个类型都是 `fixed<NumberT>` 时才会被正确初始化。 |
| `n_extent_t(const n_extent_t &a_other)` | 效果：构造 `n_extent_t`，从 `a_other` 复制每个维度的大小。 |
| `explicit n_extent_t(const TypeListT & … a_values)` | 效果：构造 `n_extent_t`，使用作为参数传入的 `a_values` 列表中对应的值初始化每个维度。使用时，`a_values` 是一个以逗号分隔的值列表，其长度和类型由 `TypeListT` 定义。 |
| `template<int DimensionT> auto get() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：确定 `DimensionT` 的 extent（维度大小）。返回值：以 `DimensionT` 在 0 基 `TypeListT` 中的位置所声明的类型，返回指定 `DimensionT` 的 extent。 |
| `template<int DimensionT> auto rightmost_dimensions() const` | 要求：`DimensionT >= 0` 且 `DimensionT <= rank`。效果：通过从本实例复制最右侧的 `DimensionT` 个值，构造一个较低秩（rank）的 `n_extent_t`。返回值：`n_extent[get<rank - DimensionT>()][get<rank + 1 - DimensionT>()][get<…>()][get<row_dimension>()]` |
| `template<class... OtherTypeListT> bool operator == (const n_extent_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩（rank）与本实例相同。效果：比较每个维度的大小是否相等。仅比较数值，不比较各维度的类型。返回值：若所有维度数值相等则返回 `true`，否则返回 `false`。 |

<!-- ==== PAGE 438 ==== -->

| 成员 | 说明 |
| --- | --- |
| `template<class... OtherTypeListT> bool operator != (const n_extent_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的大小是否不相等。仅比较数值，不比较各维度的类型。返回值：若任一维度数值不同则返回 `true`，否则返回 `false`。 |
| `size_t size() const` | 返回值：extent 指定的元素数量。效果：通过将每个维度的当前 extent 值相乘，计算这些 extent 所表示的单元数量。返回值：`get<0>()*get<1>()*get<…>()*get<rank-1>()` |

下表提供有关 `n_extent_t` 友元函数的信息。

| 友元函数 | 说明 |
| --- | --- |
| `std::ostream& operator << (std::ostream& output_stream, const n_extent_t & a_extents)` | 效果：将 `a_extents` 值的字符串表示形式追加到 `a_output_stream`。返回值：返回对 `a_output_stream` 的引用，以支持链式调用。 |

### n_extent_generator

用于更简单、更清晰地创建 `n_extent_t` 对象。

**语法**

```cpp
template<typename... TypeListT>
class n_extent_generator;

namespace {
    // Instance of generator object
    n_extent_generator<> n_extent;
}
```

**说明**

生成器对象提供递归构造的 `operator []` 重载，可接受 `fixed<>`、`aligned<>` 和整数值，从而一次一个维度地构建 `n_extent_t<…>` 实例。其主要目的是支持与 C 多维数组定义类似的用法语法：

对比以下示例：直接实例化三个 `n_extent_t` 实例，与使用生成器对象实例化等效的实例。

```cpp
n_extent_t<int, int> ext1(height, width);
n_extent_t<int, aligned<128>> ext2(height, width);
n_extent_t<fixed<1080>, fixed<1920>> ext3(1080_fixed, 1920_fixed);
```

```cpp
auto ext1 = n_extent[height][width];
auto ext2 = n_extent[height][aligned<128>(width)];
auto ext3 = n_extent[1080_fixed][1920_fixed];
```

#### Class Hierarchy（类层次结构）

<!-- ==== PAGE 439 ==== -->

预期 `n_extent_generator<…>` 不会直接用作数据成员或参数，而只使用其派生的 `n_extent_t<...>`。生成器对象 `n_extent` 可在任何期望 `n_extent_t<…>` 的位置被自动向下转型（downcast）。

下表提供 `n_extent_generator` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定生成器当前表示的维度数量。列表中的每个类型标识相应维度的大小应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

下表提供有关 `n_extent_generator` 中除继承自 `n_extent_t` 之外所定义的成员类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef n_extent_t<TypeListT...> value_type` | 任何链式 `[]` 运算符调用所产生的值的类型。 |

下表提供有关 `n_extent_generator` 中除继承自 `n_extent_t` 之外所定义的成员的信息。

| 成员 | 说明 |
| --- | --- |
| `n_extent_generator()` | 要求：`TypeListT` 为空。效果：构造未指定任何 extent 的生成器。 |
| `n_extent_generator(const n_extent_generator &a_other)` | 效果：构造生成器，从 `a_other` 复制任何 extent 值。 |
| `n_extent_generator<TypeListT..., int> operator [] (int a_size) const` | 要求：`a_size >= 0`。返回值：带额外最右侧整数基 extent 的 `n_extent_generator<…>`。 |
| `n_extent_generator<TypeListT..., fixed<NumberT>> operator [] (fixed<NumberT> a_size) const` | 要求：`a_size >= 0`。返回值：带额外最右侧 `fixed<NumberT>` extent 的 `n_extent_generator<…>`。 |
| `n_extent_generator<TypeListT..., aligned<AlignmentT>> operator [] (aligned<AlignmentT> a_size)` | 要求：`a_size >= 0`。返回值：带额外最右侧基于 `aligned<AlignmentT>` 的 extent 的 `n_extent_generator<…>`。 |
| `value_type value() const` | 返回值：具有由生成器聚合的多维 extent 的正确类型和值的 `n_extent_t<…>`。 |

#### make_n_container 模板函数

<!-- ==== PAGE 440 ==== -->

用于基于传入的 `n_extent_t` 构造类型正确的 `n_container<…>` 实例的工厂函数。

**语法**

```cpp
template<
    typename PrimitiveT,
    typename LayoutT,
    typename AllocatorT = allocator::default_alloc,
    typename ExtentsT
>
auto make_n_container(const ExtentsT &_extents)
->n_container<PrimitiveT, LayoutT, ExtentsT, AllocatorT>
```

**说明**

使用 `make_n_container` 可以通过模板参数推导（template argument deduction）更轻松地创建 n 维容器，并避免指定 extents 的类型。

下面是实例化高清（High Definition）图像对象的示例。

```cpp
typedef n_container<RGBAs, layout::soa,
                    n_extent_t<int, int>> HdImage;
HdImage image1(n_extent[1080][1920]);
```

或者，也可以使用带 C++11 关键字 `auto` 的工厂函数，如下所示。

```cpp
auto image1 = make_n_container<RGBAs,
                          layout::soa>(n_extent[1080][1920]);
```

#### extent_d 模板函数

**语法**

```cpp
template<int DimensionT, typename ObjT>
auto extent_d(const ObjT &a_obj)
```

**说明**

该模板函数提供了一种一致的方式来确定多维对象某个维度的 extent。当只需要单个维度的 extent 时，可以避免提取完整的 `n_extent_t<…>`。

| 模板参数 | 说明 |
| --- | --- |
| `int DimensionT` | 从最左侧维度开始的 0 基索引，指示要查询哪个 n 维度的 extent。要求：`DimensionT >= 0` 且 `DimensionT < ObjT::rank`。 |

<!-- ==== PAGE 441 ==== -->

| 模板参数 | 说明 |
| --- | --- |
| `typename ObjT` | 要从中检索 extent 的 n 维对象的类型。要求：`ObjT` 为以下之一：`n_container<…>`、`n_extent_t<…>`、`n_extent_generator<…>`。 |

**返回值**

返回与所请求的 `a_obj` 的 `DimensionT` 对应的、类型正确的 extent。

**示例**

```cpp
template <typename VolumeT>
void foo(const VolumeT & a_volume)
{
    int extent_z = extent_d<0>(volume);
    int extent_y = extent_d<1>(volume);
    int extent_x = extent_d<2>(volume);
    /…
}
```

### Bounds（边界）

本节提供与 SIMD 数据布局模板（SDLT）的边界（bounds）相关的信息。

#### bounds_t

表示具有下界和上界的半开区间（half-open interval）的类。`#include <sdlt/bounds.h>`

**语法**

```cpp
template<typename LowerT = int, typename UpperT = int>
struct bounds_t
```

**说明**

`bounds_t` 保存半开区间的下界和上界。它是模板化的，允许下界和上界使用不同的表示。支持的类型包括 `fixed<NumberT>`、`aligned<AlignmentT>` 和整数值。`bounds_t` 对单个维度上的有效迭代空间（iteration space）进行建模。`bounds_t` 可用于表示维度整个 extent 上的迭代空间，也可用于将迭代空间限制在 extent 之内。`n_bounds_t` 聚合多个 `bounds_t` 对象，以允许构造限制多个 extent 的多维子区域。

该类接口与 C++ 基于范围的循环（range-based loops）兼容，以简化迭代。

| 模板参数 | 说明 |
| --- | --- |
| `typename LowerT = int` | 下界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |
| `typename UpperT = int` | 上界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

| 成员类型 | 说明 |
| --- | --- |
| `typedef LowerT lower_type` | 下界的类型。 |

<!-- ==== PAGE 442 ==== -->

| 成员类型 | 说明 |
| --- | --- |
| `typedef UpperT upper_type` | 上界的类型。 |
| `typedef implementation-defined iterator` | 用于支持 C++ 基于范围的循环的迭代器类型。 |

| 成员 | 说明 |
| --- | --- |
| `bounds_t()` | 效果：构造下界和上界均未初始化的 `bounds_t`。 |
| `bounds_t(lower_type l, upper_type u)` | 要求：`u >= l`。效果：构造表示半开区间 `[l, u)` 的 `bounds_t`。 |
| `bounds_t(const bounds_t & a_other)` | 效果：构造 `bounds_t`，其下界和上界以 `a_other` 的对应值初始化。 |
| `template<typename OtherLowerT, typename OtherUpperT> bounds_t(const bounds_t<OtherLowerT, OtherUpperT> & a_other)` | 要求：`OtherLowerT` 和 `OtherUpperT` 可以合法地转换为 `lower_type` 和 `upper_type`。例如，将 `int` 转换为 `fixed<8>()` 是非法的。效果：构造 `bounds_t`，其下界和上界以 `a_other` 的对应值初始化。 |
| `void set(lower_type l, upper_type u)` | 效果：设置包含式（inclusive）下界的索引和排他式（exclusive）上界的索引。 |
| `void set_lower(lower_type a_lower)` | 效果：设置包含式下界的索引。 |
| `void set_upper(upper_type a_upper)` | 效果：设置排他式上界的索引。 |
| `lower_type lower() const` | 返回值：包含式下界的索引。 |
| `upper_type upper() const` | 返回值：排他式上界的索引。 |
| `iterator begin() const` | 返回值：包含式下界的索引迭代器。注意：C++11 基于范围的循环需要 `begin()` 和 `end()`。 |
| `iterator end() const` | 返回值：排他式上界的索引迭代器。注意：C++11 基于范围的循环需要 `begin()` 和 `end()`。 |
| `auto width() const` | 效果：确定 `lower()` 和 `upper()` 边界之间半开区间内的迭代空间宽度。返回值：`upper() – lower()`。注意：返回类型取决于 `upper()` 和 `lower()` 的类型相减所得的类型。 |

<!-- ==== PAGE 443 ==== -->

| 成员 | 说明 |
| --- | --- |
| `template<typename OtherLowerT, typename OtherUpperT> bool contains(const bounds_t<OtherLowerT, OtherUpperT> &a_other) const` | 效果：确定 `a_other` 的区间是否完全包含在本对象的边界内。返回值：`(a_other.lower() >= lower() && a_other.upper() <= upper())` |
| `template<typename T> auto operator + (const T &offset) const` | 效果：创建新的 `bounds_t` 实例，下界和上界均加上 offset。返回值：`bounds(lower() + offset, upper()+offset)`。注意：由于加上 offset 的结果，返回的 `bounds_t` 的 `lower_type` 和 `upper_type` 可能会不同。 |
| `template<typename T> auto operator - (const T & offset) const` | 效果：创建新的 `bounds_t` 实例，下界和上界均减去 offset。返回值：`bounds(lower() - offset, upper()-offset)`。注意：由于减去 T 的结果，返回对象的 `lower_type` 和 `upper_type` 可能会不同。 |
| `bool operator == (const bounds_t &a_other) const` | 效果：与同类型的 `bounds_t` 对象进行相等比较。返回值：`(lower() == a_other.lower() && upper() == a_other.upper())` |
| `template<typename OtherLowerT, typename OtherUpperT> bool operator == (const bounds_t<OtherLowerT, OtherUpperT> &a_other) const` | 效果：与 `lower_type` 或 `upper_type` 不同的 `bounds_t` 对象进行相等比较。返回值：`(lower() == a_other.lower() && upper() == a_other.upper())` |
| `bool operator != (const bounds_t &) const` | 效果：与同类型的 `bounds_t` 对象进行不等比较。返回值：`(lower() != a_other.lower() || upper() != a_other.upper())` |
| `template<typename OtherLowerT, typename OtherUpperT> bool operator != (const bounds_t<OtherLowerT, OtherUpperT> &a_other) const` | 效果：与 `lower_type` 或 `upper_type` 不同的 `bounds_t` 对象进行不等比较。返回值：`(lower() != a_other.lower() || upper() != a_other.upper())` |

| 友元函数 | 说明 |
| --- | --- |
| `std::ostream& operator << (std::ostream& a_output_stream, const bounds_t &a_bounds)` | 效果：将 `bounds_t` 的下界和上界值的字符串表示形式追加到 `a_output_stream`。返回值：返回对 `a_output_stream` 的引用，以支持链式调用。 |

#### 基于范围的循环支持（Range-based Loops Support）

<!-- ==== PAGE 444 ==== -->

`bounds_t` 提供返回迭代器的 `begin()` 和 `end()` 方法，以支持 C++11 基于范围的循环。当对多维容器的边界进行迭代时，这可以节省不少输入量并提高代码清晰度。

对比以下两种写法：

```cpp
auto ca = image_container.const_access();
auto b0 = bounds_d<0>(ca);
auto b1 = bounds_d<1>(ca);
for (auto y = b0.lower(); y < b0.upper(); ++y)
    for (auto x = b1.lower(); x < b1.upper(); ++x) {
          RGBAs pixel = ca[y][x];
            // …
    }
```

和：

```cpp
auto ca = image_container.const_access();
for (auto y: bounds_d<0>(ca))
    for (auto x: bounds_d<1>(ca)) {
          RGBAs pixel = ca[y][x];
            // …
    }
```

注意，迭代器只给出边界内的索引值，而不是对象值。它应像上面的示例一样用于对访问器（accessor）进行索引。

#### sdlt::bounds 模板函数

为创建 `bounds_t` 对象而提供的工厂函数。`#include <sdlt/bounds.h>`

**语法**

```cpp
template<typename LowerT, typename UpperT>
auto bounds(LowerT a_lower, UpperT a_upper)
```

**说明**

为了使 `bounds_t` 对象的创建更简洁，提供了工厂函数 `bounds`。它基本上可以根据传入的参数推导出 `LowerT` 和 `UpperT`。

| 模板参数 | 说明 |
| --- | --- |
| `typename LowerT = int` | 下界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |
| `typename UpperT = int` | 上界的类型。要求：类型为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

**返回值**

返回与传入工厂函数的 `a_lower` 和 `a_upper` 的类型相对应的、类型正确的 `bounds_t<LowerT, UpperT>`。

**示例：**

对比实例化 bounds 的两种方式：

```cpp
bounds_t<fixed<0>, aligned<16>> my_bounds1(0_fixed, aligned<16>(upper))
auto my_bounds2 = bounds_t<fixed<0>, aligned<16>>(0_fixed, aligned<16>(upper))
```

使用工厂函数：

```cpp
auto my_bounds = bounds(0_fixed, aligned<16>(upper))
```

<!-- ==== PAGE 445 ==== -->

#### n_bounds_t

描述 N 维容器上有效迭代空间的可变参数模板类。`#include <sdlt/n_bounds.h>`

**语法**

```cpp
template<typename... TypeListT>
class n_bounds_t
```

**说明**

`n_bounds_t` 将 `n_container` 或其访问器上的有效迭代空间表示为每个维度的 `bounds_t` 序列。每个维度的 `bounds_t` 可以由不同类型表示。这种灵活性使得同一个接口既可以用于声明维度在编译时完全已知（使用 `fixed<int NumberT>`）的 `n_bounds_t`，也可以用于仅在运行时才知道（使用 `int`）的 `n_bounds_t`，或者仅在运行时才知道但保证是对齐（`aligned<int Alignment>`）的倍数的 `n_bounds_t`。有关详细信息，请参阅「Number Representation（数值表示）」一节。

创建 `n_container` 时，其 `n_bounds_t` 每个维度的包含式下界总是从 `fixed<0>` 开始，排他式上界与维度的 extent 匹配。访问器可以平移（translate）到不同的索引空间，也可以将其迭代空间限制为子区域，这将改变这些访问器提供的 `n_bounds_t`。

下表提供有关 `n_bounds_t` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的边界应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：列表中的类型为 `bounds_t<LowerT, UpperT>`。 |

下表提供有关 `n_bounds_t` 成员类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef implementation-defined lower_type` | 由方法 `lower()` 返回的 `n_index_t<…>` 的类型。 |
| `typedef implementation-defined upper_type` | 由方法 `upper()` 返回的 `n_index_t<…>` 的类型。 |

下表提供有关 `n_bounds_t` 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int rank;` | 维度数量。 |
| `static constexpr int row_dimension = rank-1;` | 被视为行的最后一个维度的索引。 |

<!-- ==== PAGE 446 ==== -->

| 成员 | 说明 |
| --- | --- |
| `n_bounds_t()` | 要求：`TypeListT` 中的每个 `bounds_t` 都可默认构造。效果：构造 `n_bounds_t`，使用 `TypeListT` 中每个 `bounds_t` 的默认值作为维度大小。一般而言，只有当每个 `bounds_t` 的 `LowerT` 和 `UpperT` 都是 `fixed<NumberT>` 时才会被正确初始化。 |
| `n_bounds_t(const n_bounds_t &a_other)` | 效果：构造 `n_bounds_t`，从 `a_other` 复制每个维度的边界。 |
| `template<int DimensionT> auto get() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：确定 `DimensionT` 的边界。返回值：以 `DimensionT` 在 0 基 `TypeListT` 中的位置所声明的类型，返回指定 `DimensionT` 的 `bounds_t`。 |
| `lower_type lower()` | 效果：构建表示所有维度包含式下界的 `n_index<…>`。返回值：`n_index[get<0>().lower()][get<1>().lower()][get<…>().lower()][get<row_dimension>().lower()]` |
| `upper_type upper()` | 效果：构建表示所有维度排他式上界的 `n_index<…>`。返回值：`n_index[get<0>().upper()][get<1>().upper()][get<…>().upper()][get<row_dimension>().upper()]` |
| `template<typename... OtherTypeListT> bool contains(n_bounds_t<OtherTypeListT...> &a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：确定传入的 `n_bounds_t` 的每个维度是否完全包含在本对象每个维度的边界内。返回值：`get<0>().contains(a_other.get<0>()) && get<1>().contains(a_other.get<1>()) && get<…>().contains(a_other.get<…>()) && get<row_dimension>().contains(a_other.get<row_dimension>())` |
| `template<class... OtherTypeListT> bool operator == (const n_bounds_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的边界是否相等。仅比较数值，不比较各维度的类型。返回值：若所有维度数值相等则返回 `true`，否则返回 `false`。 |

<!-- ==== PAGE 447 ==== -->

| 成员 | 说明 |
| --- | --- |
| `template<class... OtherTypeListT> bool operator == (const n_bounds_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的边界是否相等。仅比较数值，不比较各维度的类型。返回值：若所有维度数值相等则返回 `true`，否则返回 `false`。 |
| `template<class... OtherTypeListT> bool operator != (const n_bounds_t<OtherTypeListT...> a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：比较每个维度的边界是否不相等。仅比较数值，不比较各维度的类型。返回值：若任一维度数值不同则返回 `true`，否则返回 `false`。 |
| `template<class ...OtherTypeListT> auto operator+ (const n_index_t<OtherTypeListT...> a_offset) const` | 要求：`a_other` 的秩与本实例相同。效果：构造一个 `n_bounds_t`，其每个维度的类型和边界值由各维度的边界加上 `a_offset` 中该维度的偏移量确定。返回值：`n_bounds[get<0>() + a_offset.get<0>()][get<1>() + a_offset.get<1>()][get<…>() + a_offset.get<…>()][get<row_dimension>() + a_offset.get<row_dimension>()]` |
| `template<int DimensionT> auto rightmost_dimensions() const` | 要求：`DimensionT >= 0` 且 `DimensionT <= rank`。效果：通过从本实例复制最右侧的 `DimensionT` 个值，构造一个较低秩的 `n_bounds_t`。返回值：`n_bounds[get<rank – DimensionT>()][get<rank + 1 – DimensionT>()][get<…>()][get<row_dimension>()]` |
| `template<class... OtherTypeListT> auto overlay_rightmost(const n_bounds_t<OtherTypeListT...> & a_other) const` | 要求：`a_other` 的秩 <= 本实例的秩。效果：构造 `n_bounds_t` 的副本，其中最右侧维度的值从 `a_other` 复制，即有效地将 `a_other` 覆盖在本实例的最右侧维度上。返回值：`n_bounds[get<0>()][get<1>()][get<…>()][get<rank-a_other::rank>()][a_other.get<0>()][a_other.get<…>()][a_other.get<a_other::row_dimension>()]` |

下表提供有关 `n_bounds_t` 友元函数的信息。

| 友元函数 | 说明 |
| --- | --- |
| `std::ostream& operator << (std::ostream& output_stream, const n_bounds_t & a_bounds_list)` | 效果：将 `a_bounds_list` 值的字符串表示形式追加到 `a_output_stream`。返回值：返回对 `a_output_stream` 的引用，以支持链式调用。 |

<!-- ==== PAGE 448 ==== -->

#### n_bounds_generator

简化 `n_bounds_t` 对象的创建。`#include <sdlt/n_bounds.h>`

**语法**

```cpp
template<typename... TypeListT>
class n_bounds_generator;

namespace {
    // Instance of generator object
    n_bounds_generator<> n_bounds;
}
```

**说明**

生成器对象提供递归构造的 `operator []` 重载，可接受 `bounds_t<LowerT, UpperT>` 值，从而一次一个维度地构建 `n_bounds_t<…>` 实例。其主要目的是支持与 C 多维数组定义类似的用法语法：

对比创建两个 `n_bounds_t` 实例：

```cpp
n_bounds_t<bounds_t<fixed<540>, fixed<1080>>,
           bounds_t<fixed<960>, fixed<1920>>> bounds1(bounds_t<540_fixed,1080_fixed>(),
        bounds_t<960_fixed, 1920_fixed>));
n_bounds_t<bounds_t<int, int>,
           bounds_t<int, int>> bounds2(bounds_t<int, int>(540,960),
        bounds_t<int, int>(960, 1920));
```

以及使用生成器对象和工厂函数创建等效实例：

```cpp
auto bounds1 = n_bounds[bounds(540_fixed, 1080_fixed)]
                       [bounds(960_fixed, 1920_fixed)];
auto bounds2 = n_bounds[bounds(540, 1080)]
                       [bounds(960, 1920)];
```

<!-- ==== PAGE 449 ==== -->

或者，也可以使用带 `n_index_t` 和 `n_extent_t` 生成器对象的 `operator()`：

```cpp
auto bounds1 = n_bounds(n_index[540_fixed][960_fixed],
                         n_extent[540_fixed][960_fixed]);
auto bounds2 = n_bounds(n_index[540][960],
                        n_extent[540][960]);
```

#### Class Hierarchy（类层次结构）

预期 `n_bounds_generator<…>` 不会直接用作数据成员或参数，而只使用其派生的 `n_bounds_t<...>`。生成器对象 `n_bounds` 可在任何期望 `n_bounds_t<…>` 的位置被自动向下转型。

下表提供 `n_bounds_generator` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的边界应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：列表中的类型为 `bounds_t<LowerT, UpperT>`。 |

下表提供有关 `n_bounds_generator` 中除继承自 `n_bounds_t` 之外所定义的成员类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef n_bounds_t<TypeListT...> value_type` | 任何链式 `[]` 运算符调用所产生的值的类型。 |

下表提供有关 `n_bounds_generator` 中除继承自 `n_bounds_t` 之外所定义的成员的信息。

| 成员 | 说明 |
| --- | --- |
| `n_bounds_generator()` | 要求：`TypeListT` 为空。效果：构造未指定任何边界的生成器。 |
| `n_bounds_generator(const n_bounds_generator &a_other)` | 效果：构造生成器，从 `a_other` 复制任何边界值。 |
| `template<typename LowerT, typename UpperT> auto operator [] (const bounds_t<LowerT, UpperT> & a_bounds) const` | 效果：构建带额外最右侧基于 `bounds_t<LowerT, UpperT>` 维度的 `n_bounds_generator<…>`。返回值：`n_bounds_generator<TypeListT..., bounds_t<LowerT, UpperT>>` |
| `template<class... IndexTypeListT, class... ExtentTypeListT> auto operator () (const n_index_t<IndexTypeListT...> & a_indices, const n_extent_t<ExtentTypeListT...> & a_extents) const` | 要求：`a_indices` 的秩与 `a_extents` 的秩相同，且 `TypeListT` 为空。效果：构建 `n_bounds_generator<…>`，其中 n 个下界由 `a_indices` 指定，n 个上界通过将 `a_extents` 加到 `a_indices` 计算得出。返回值：`n_bounds[bounds(a_indices.get<0>(), a_indices.get<0>() + a_extents.get<0>())][bounds(a_indices.get<1>(), a_indices.get<1>() + a_extents.get<1>())][bounds(a_indices.get<…>(), a_indices.get<…>() + a_extents.get<…>())][bounds(a_indices.get<row_dimension>(), a_indices.get<row_dimension>() + a_extents.get<row_dimension>())]` |

<!-- ==== PAGE 450 ==== -->

| 成员 | 说明 |
| --- | --- |
| `template<class... IndexTypeListT, class... ExtentTypeListT> auto operator () (const n_index_t<IndexTypeListT...> & a_indices, const n_extent_t<ExtentTypeListT...> & a_extents) const` | 要求：`a_indices` 的秩与 `a_extents` 的秩相同，且 `TypeListT` 为空。效果：构建 `n_bounds_generator<…>`，其中 n 个下界由 `a_indices` 指定，n 个上界通过将 `a_extents` 加到 `a_indices` 计算得出。返回值：`n_bounds[bounds(a_indices.get<0>(), a_indices.get<0>() + a_extents.get<0>())][bounds(a_indices.get<1>(), a_indices.get<1>() + a_extents.get<1>())][bounds(a_indices.get<…>(), a_indices.get<…>() + a_extents.get<…>())][bounds(a_indices.get<row_dimension>(), a_indices.get<row_dimension>() + a_extents.get<row_dimension>())]` |
| `value_type value() const` | 返回值：具有由生成器聚合的多维边界的正确类型和值的 `n_bounds_t<…>`。 |

#### bounds_d 模板函数

提供一种一致的方式来确定多维对象某个维度的边界。`#include <sdlt/n_extent.h>`

**语法**

```cpp
template<int DimensionT, typename ObjT>
auto bounds_d(const ObjT &a_obj)
```

**说明**

一致地确定多维对象某个维度的边界的方法。当只需要单个维度的 extent 时，可以避免提取完整的 `n_bounds_t<…>`。

| 模板参数 | 说明 |
| --- | --- |
| `int DimensionT` | 从最左侧维度开始的 0 基索引，指示要查询哪个 n 维度的边界。要求：`DimensionT >= 0` 且 `DimensionT < ObjT::rank`。 |
| `typename ObjT` | 要从中检索 extent 的 n 维对象的类型。要求：`ObjT` 为以下之一：`n_container<…>`、`n_bounds_t<…>`、`n_bounds_generator<…>`、`n_container<…>::accessor`。 |

<!-- ==== PAGE 451 ==== -->

| 模板参数 | 说明 |
| --- | --- |
| `typename ObjT` | 要从中检索 extent 的 n 维对象的类型。要求：`ObjT` 为以下之一：`n_container<…>::const_accessor`，或任何分段（sectioned）或平移（translated）的访问器。 |

**返回值**

返回与所请求的 `a_obj` 的 `DimensionT` 对应的、类型正确的 `bounds_t<LowerT, UpperT>`。

**示例：**

```cpp
template <typename VolumeT>
void foo(const VolumeT & a_volume)
{
    auto bounds_z = bounds_d<0>(volume);
    auto bounds_y = bounds_d<1>(volume);
    auto bounds_x = bounds_d<2>(volume);
    for(auto z : bounds_z)
        for(auto y : bounds_y)
            for(auto x : bounds_x) {
                // …
            }
}
```

### Accessors（访问器）

本节提供与 SIMD 数据布局模板（SDLT）的访问器（accessor）相关的信息。

#### soa1d_container::accessor 与 aos1d_container::accessor

轻量级对象，提供对 `soa1d_container` 或 `aos1d_container` 内部元素进行高效数组下标 `[]` 读取或写入访问。`#include <sdlt/soa1d_container.h>` 和 `#include <sdlt/aos1d_container.h>`

**语法**

```cpp
template <typename OffsetT> soa1d_container::accessor;
template <typename OffsetT> aos1d_container::accessor;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `typename OffsetT` | 将应用于每次 `operator[]` 调用的偏移量类型，由传入 `soa1d_container::access(offset)` / `aos1d_container::access(offset)`（用于构造访问器）的偏移量类型决定。 |

**说明**

accessor 提供 `[]` 运算符，返回表示容器内 Element 的代理对象（proxy object），该代理可以导出或导入 Primitive 的数据。可以使用偏移量重新访问，以创建新的 accessor，当访问其 `[0]` 位置时，实际访问的是与嵌入偏移量对应的索引。它很轻量，旨在按值传入函数或 lambda 闭包。使用 accessor 代替指针来访问逻辑数组数据。

<!-- ==== PAGE 452 ==== -->

| 成员 | 说明 |
| --- | --- |
| `accessor();` | 可默认构造（Default Constructible）。 |
| `accessor(const accessor &);` | 可复制构造（Copy Constructible）。 |
| `accessor & operator = (const accessor &);` | 可复制赋值（Copy Assignable）。 |
| `const int & get_size_d1() const;` | 返回值：容器中的元素数量。 |
| `auto operator [] (int index_d1) const` | 返回值：表示容器中 `index_d1` 处元素的代理 Element。 |
| `template<typename IndexT_D1> auto operator [] (const IndexT_D1 index_d1);` | 条件：`IndexT_D1` 是 SDLT 定义或生成的 Index 类型之一。返回值：表示容器中 `index_d1` 处元素的代理 Element。 |
| `auto reaccess(const int offset) const;` | 返回值：带基于整数的嵌入式索引偏移量的 accessor。 |
| `template<int IndexAlignmentT> auto reaccess(aligned_offset<IndexAlignmentT> offset) const;` | 返回值：带基于 `aligned_offset<IndexAlignmentT>` 的嵌入式索引偏移量的 accessor。 |
| `template<int fixed_offsetT> auto reaccess(fixed_offset<fixed_offsetT>) const;` | 返回值：带基于 `fixed_offset<OffsetT>` 的嵌入式索引偏移量的 accessor。 |

#### soa1d_container::const_accessor 与 aos1d_container::const_accessor

轻量级对象，提供对 `soa1d_container` 或 `aos1d_container` 内部元素进行高效数组下标 `[]` 读取访问。`#include <sdlt/soa1d_container.h>` 和 `#include <sdlt/aos1d_container.h>`

**语法**

```cpp
template <typename OffsetT> soa1d_container::const_accessor;
template <typename OffsetT> aos1d_container::const_accessor;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `typename OffsetT` | 将应用于每次 `operator[]` 调用的嵌入式偏移量类型。 |

**说明**

const_accessor 提供 `[]` 运算符，返回表示容器内 const Element 的代理对象，该代理可以导出 Primitive 的数据。可以使用偏移量重新访问，以创建新的 const_accessor，当访问其 `[0]` 位置时，实际访问的是与嵌入式偏移量对应的索引。它很轻量，旨在按值传入函数或 lambda 闭包。使用 const_accessor 代替 const 指针来访问逻辑数组数据。

<!-- ==== PAGE 453 ==== -->

| 成员 | 说明 |
| --- | --- |
| `const_accessor();` | 可默认构造。 |
| `const_accessor(const const_accessor &);` | 可复制构造。 |
| `const_accessor & operator = (const const_accessor &);` | 可复制赋值。 |
| `const int & get_size_d1() const;` | 返回值：容器中的元素数量。 |
| `auto operator [] (int index_d1) const` | 返回值：表示容器中 `index_d1` 处元素的代理 ConstElement。 |
| `template<typename IndexT_D1> auto operator [] (const IndexT_D1 index_d1);` | 条件：`IndexT_D1` 是 SDLT 定义或生成的 Index 类型之一。返回值：表示容器中 `index_d1` 处元素的代理 ConstElement。 |
| `auto reaccess(const int offset) const;` | 返回值：带基于整数的嵌入式索引偏移量的 const_accessor。 |
| `template<int IndexAlignmentT> auto reaccess(aligned_offset<IndexAlignmentT> offset) const;` | 返回值：带基于 `aligned_offset<IndexAlignmentT>` 的嵌入式索引偏移量的 const_accessor。 |
| `template<int fixed_offsetT> auto reaccess(fixed_offset<fixed_offsetT>) const;` | 返回值：带基于 `fixed_offset<OffsetT>` 的嵌入式索引偏移量的 const_accessor。 |

#### Accessor Concept（访问器概念）

通过 `n_container::access()` 和 `n_container::const_access()` 获得的 Accessor 和 const_accessor 对象提供对 `n_container` 内部单元进行读取或写入的访问。

**语法**

以下方法返回满足访问器概念要求的对象。

```cpp
auto n_container::access();
auto n_container::const_access();
auto accessor_concept::section(n_bounds_t<…>);
auto accessor_concept::translated_to(n_index_t<…>);
auto accessor_concept::translated_to_zero();
```

**说明**

访问器对象提供对 n 维容器单个单元的读/写访问。传递给一系列数组下标运算符调用的索引值将产生一个代理概念（proxy concept），它可以导入或导出容器中相应单元的基本类型数据。

```cpp
auto image = make_n_container<MyStruct, layout::soa>(n_extent[128][256]);
auto acc = image.access();
MyStruct in_value(100.0f, 200.0f, 300.0f);
```

<!-- ==== PAGE 454 ==== -->

```cpp
acc[64][128] = in_value;
MyStruct out_value = acc[64][128];
assert(out_value == in_value);
```

访问器还知道其有效迭代空间，可以使用模板函数 `bounds_d<int DimensionT>(accessor)` 查询。

```cpp
assert(bounds_d<0>(acc) == bounds(0_fixed,128));
assert(bounds_d<1>(acc) == bounds(0_fixed,256));
```

如果访问器嵌入了平移（translation），则其索引空间可能非零，`bounds_d` 将反映任何此类平移。

```cpp
auto shifted_acc = acc.translated_to(n_index[1000][2000]);
assert(bounds_d<0>(shifted_acc) == bounds(1000,1128));
assert(bounds_d<1>(shifted_acc) == bounds(2000,2256));
```

这在让较小尺寸的容器参与更大索引空间一部分的计算时很有用，可简化编程，因为可以使用相同的索引变量，而访问器负责应用必要的平移。访问器可以表示原始 extent 上的子区域（subsection），`bounds_d` 将标识该访问器的有效迭代空间。

```cpp
auto subsection_acc = a.section(n_bounds[bounds(64,96)][bounds(128,160)]);
assert(bounds_d<0>(subsection_acc) == bounds(64, 96));
assert(bounds_d<1>(subsection_acc) == bounds(128, 160);
```

让子区域平移回迭代空间从 0 开始也可能很有用。为提高效率，提供了 `translated_to_zero()` 方法，用于创建平移回零的访问器。

```cpp
auto zb_sub_acc = a.section( n_bounds[bounds(64, 96)][bounds(128, 160)] ).translated_to_zero();
assert(bounds_d<0>(zb_sub_acc) == bounds(0, 32));
assert(bounds_d<1>(zb_sub_acc) == bounds(0, 32));
```

如果应用于访问器的数组下标调用次数少于其秩，则结果是较低秩的另一个访问器。这对于获取适合传给期望较低秩访问器的代码的访问器很有用。例如，通过数组下标仅指定一个索引，从 4 维容器获取 3 维访问器。其效果是将该维度的索引值嵌入访问器内部。当最后一个维度被切片（sliced）时，结果是容器内单元的代理对象，对应于切片访问器内部嵌入的索引值。

```cpp
auto image4d = make_n_container<MyStruct, layout::soa>(n_extent[10][20][128][256]);
MyStruct in_value(100.0f, 200.0f, 300.0f);
auto acc4d = image4d.access();
auto acc3d = acc4d[5];
auto acc2d = acc3d[10];
auto acc1d = acc2d[64];
acc1d[128] = in_value;
MyStruct out_value = acc4d[5][10][64][128];
assert(out_value == in_value);
```

下表提供有关访问器概念要求的信息。

| 伪签名（Pseudo-Signature） | 说明 |
| --- | --- |
| `typedef PrimitiveT primitive_type;` | 容器单元内的数据类型。 |
| `static constexpr int rank;` | 访问器的自由维度（free dimension）数量。 |

<!-- ==== PAGE 455 ==== -->

| 伪签名 | 说明 |
| --- | --- |
| `accessor_concept(const accessor_concept &a_other)` | 效果：构造另一个类型完全相同的访问器的副本。 |
| `template<typename IndexT> element_concept operator[] (const IndexT a_index) const` | 要求：`rank == 1` 且 `IndexT` 为以下之一：`int`、`aligned<AlignmentT>`、`fixed<NumberT>`、`linear_index` 或 `simd_index<LaneCountT>`。效果：当只剩 1 个自由维度时，`operator[]` 将构造 element_concept，它是容器内单元的代理。如果此访问器是通过 `const_access()` 获得的，则代理将提供对单元数据的只读接口。返回值：容器内单元的代理对象，对应于 `a_index` 标识的位置以及其它维度任何嵌入的索引值。 |
| `template<typename IndexT> accessor_concept operator[] (const IndexT a_index) const` | 要求：`rank > 1` 且 `IndexT` 为以下之一：`int`、`aligned<AlignmentT>`、`fixed<NumberT>`、`linear_index` 或 `simd_index<LaneCountT>`。效果：当剩余 2 个或更多自由维度时，`operator[]` 将构造另一个较低秩的 accessor_concept，将 `a_index` 嵌入其中，从而有效地固定该维度的索引值，用于通过返回的 accessor_concept 进行的任何访问。返回值：较低秩的 accessor_concept（自由维度少一个）。 |
| `template<int DimensionT> auto bounds_d() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：使用 `DimensionT` 作为从最左侧维度开始的 0 基索引，确定自由维度的边界。返回值：`DimensionT` 的 bounds_t。 |
| `auto bounds_dXX() const`，其中 XX 为 0-19 | 要求：`XX >= 0` 且 `XX < rank` 且 `XX < 20`。效果：非模板方法，使用 XX 作为从最左侧维度开始的 0 基索引，确定自由维度的边界。返回值：XX 维度的 bounds_t。 |
| `template<int DimensionT> auto extent_d() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：使用 `DimensionT` 作为从最左侧维度开始的 0 基索引，确定自由维度的 extent。返回值：`DimensionT` 的 extent。 |
| `auto extent_dXX() const`，其中 XX 为 0-19 | 要求：`XX >= 0` 且 `XX < rank` 且 `XX < 20`。效果：非模板方法，使用 XX 作为从最左侧维度开始的 0 基索引，确定自由维度的 extent。返回值：XX 维度的 extent。 |

<!-- ==== PAGE 456 ==== -->

| 伪签名 | 说明 |
| --- | --- |
| `template<typename ...IndexListT> accessor_concept translated_to(n_index_t<IndexListT...> a_n_index) const` | 要求：`a_n_index` 与访问器具有相同的秩。效果：构造带嵌入式平移的 accessor_concept，使得访问 `a_n_index` 将对应回当前的下界。一种简单的理解方式是：当前迭代空间被平移至 `a_n_index` 空间。返回值：extent 相同、但下界从提供的 `a_n_index` 开始的 accessor_concept。 |
| `template<typename ...IndexListT> accessor_concept translated_to_zero() const` | 效果：构造带嵌入式平移的 accessor_concept，使得对所有维度访问 `[0]` 索引将对应回当前的下界。一种简单的理解方式是：当前迭代空间对所有自由维度被平移至 `[0]`。返回值：extent 相同、但下界从 `[0]…[0]` 开始的 accessor_concept。 |
| `template<typename ...BoundsTypeListT> auto section(const n_bounds_t<BoundsTypeListT...> &a_n_bounds) const` | 要求：`a_n_bounds` 与访问器具有相同的秩，且 `a_n_bounds` 被访问器当前的边界所包含。效果：使用提供的 `a_n_bounds` 表示其有效迭代空间来构造 accessor_concept。由于 `a_n_bounds` 必须包含在现有边界内，实际上我们是在容器的某个区域上创建访问器。一种简单的理解方式是：当前边界被限制为 `a_n_bounds`。注意：对返回值链接调用 `translated_to_zero()` 可能很有用。返回值：边界设置为所提供 `a_n_bounds` 的 accessor_concept。 |

#### Proxy Objects（代理对象）

访问器无法返回对 Primitive 的引用，因为其内存布局是抽象的。相反，返回一个代理（Proxy）对象。该代理支持向容器导入数据或从容器导出数据。代理对象的实际类型是实现细节，但它们都支持相同的公共接口，我们将对此进行说明。

每个 accessor 的 `[index]` 运算符返回一个 Proxy 对象。

<!-- ==== PAGE 457 ==== -->

每个 const_accessor 的 `[index]` 运算符返回一个 ConstProxy 对象。

代理对象提供数据成员接口（Data Member Interface）：对于它们所代表的 value_type 的每个数据成员，都定义了一个成员访问方法，返回仅代表该数据成员的新 Proxy 或 ConstProxy。用户可以深入复杂的数据结构，获得代表其确切需要的数据成员的 Proxy，而不必导入和导出整个 Primitive 值。

如果底层 value_type 支持以下运算符，代理对象还会重载这些运算符：`==, !=, <, >, <=, >=, +, -, *, /, %, &&, ||, &, |, ^, ~, *, +, -, !, +=, -=, *=, /=, %=, >>=, <<=, &=, |=, ^=, ++, --`

#### Proxy（代理）

Proxy 对象提供对容器中某个元素的特定 Primitive、Primitive 数据成员或 Primitive 内嵌套数据成员的访问。

**说明**

accessor `[index]` 或 Proxy 对象的数据成员接口返回 Proxy 对象。该 Proxy 对象表示容器中某个元素的 Primitive、Primitive 数据成员或 Primitive 内的嵌套数据成员。Proxy 对象具有以下特性：

- 可以从 Proxy 导出或导入 value_type。
- 转换运算符用于导出 value_type。
- 或者，可以将 Proxy 传给函数 `unproxy` 以导出 value_type。
- 赋值运算符 `=` 用于将 value_type 导入 Proxy。
- 如果底层 value_type 支持以下运算符，则重载这些运算符：`==, !=, <, >, <=, >=, +, -, *, /, %, &&, ||, &, |, ^, ~, *, +, -, !, +=, -=, *=, /=, %=, >>=, <<=, &=, |=, ^=, ++, --`
- 调用运算符时会发生以下情况：
  - 导出 value_type
  - 将运算符应用于导出的值
  - 如果运算符是赋值，则将结果导入回 Member，并返回代理
  - 否则返回结果
- 数据成员接口（Data Member Interface）。
  - 对于 value_type 的每个数据成员
    - 定义了一个成员访问方法，返回仅代表该成员的 Member 代理。

| 成员类型 | 说明 |
| --- | --- |
| `typedef implementation-defined value_type` | Proxy 所表示的数据的类型。 |

| 成员 | 说明 |
| --- | --- |
| `operator value_type const () const;` | 返回值：导出 Proxy 值的副本。注意：常量返回值可防止对结构体进行右值（rvalue）赋值，对期望可修改引用的代码提供一定保护。 |
| `const value_type & operator = (const value_type &a_value);` | 将 `a_value` 导入容器中 Proxy 所表示的位置。返回值：返回传入的同一个常量 value_type。注意：此行为不同于返回 `*this` 的传统赋值运算符。选择这种方式是为了实现赋值运算符的高效链式调用，而不是返回需要导出刚导入值的 Proxy。 |

<!-- ==== PAGE 458 ==== -->

| 成员 | 说明 |
| --- | --- |
| `Proxy & operator = (const Proxy &other);` | 从另一个 Proxy 导出值并导入。返回值：返回对此 Proxy 对象的引用。 |
| `auto name_of_values_data_member_1() const;` | 返回值：表示 value_type 第 1 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 1 个数据成员的名称。 |
| `auto name_of_values_data_member_2() const;` | 返回值：表示 value_type 第 2 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 2 个数据成员的名称。 |
| `auto name_of_values_data_member_...() const;` | 返回值：表示 value_type 第 … 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 … 个数据成员的名称。 |
| `auto name_of_values_data_member_N() const;` | 返回值：表示 value_type 第 N 个数据成员的 Proxy 实例。注意：实际方法名是 value_type 第 N 个数据成员的名称。 |

#### ConstProxy（常量代理）

ConstProxy 对象提供对容器中某个元素的特定常量 Primitive、常量 Primitive 数据成员或 Primitive 内嵌套常量数据成员的访问。

**说明**

const_accessor `[index]` 或 ConstProxy 对象的数据成员接口返回 ConstProxy 对象。该 ConstProxy 对象表示容器中某个元素的常量 Primitive、常量 Primitive 数据成员或 Primitive 内的嵌套常量数据成员。ConstProxy 对象具有以下特性：

- 可以从 ConstProxy 导出或导入 value_type。
- 转换运算符用于导出 value_type。
- 或者，可以将 ConstProxy 传给函数 `unproxy` 以导出 value_type。
- 如果底层 value_type 支持以下运算符，则重载这些运算符：`==, !=, <, >, <=, >=, +, -, *, /, %, &&, ||, &, |, ^, ~, *, +, -, !`
- 调用运算符时会发生以下情况：
  - 导出 value_type
  - 将运算符应用于导出的值
  - 返回结果
- 数据成员接口（Data Member Interface）。

<!-- ==== PAGE 459 ==== -->

- 对于 value_type 的每个数据成员
  - 定义了一个成员访问方法，返回仅代表该成员的 Member ConstProxy。

| 成员类型 | 说明 |
| --- | --- |
| `typedef implementation-defined value_type` | ConstProxy 所表示的数据的类型。 |

| 成员 | 说明 |
| --- | --- |
| `operator value_type const () const;` | 返回值：导出 ConstProxy 值的副本。注意：常量返回值可防止对结构体进行右值赋值，对期望可修改引用的代码提供一定保护。 |
| `auto name_of_values_data_member_1() const;` | 返回值：表示 value_type 第 1 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 1 个数据成员的名称。 |
| `auto name_of_values_data_member_2() const;` | 返回值：表示 value_type 第 2 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 2 个数据成员的名称。 |
| `auto name_of_values_data_member_...() const;` | 返回值：表示 value_type 第 … 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 … 个数据成员的名称。 |
| `auto name_of_values_data_member_N() const;` | 返回值：表示 value_type 第 N 个数据成员的 ConstProxy 实例。注意：实际方法名是 value_type 第 N 个数据成员的名称。 |

### Number Representation（数值表示）

指定容器的 extent、内部位置或边界时，数值可以用三种不同的方式表示：fixed（固定）、aligned（对齐）和 int。fixed 最精确，int 最不精确。建议尽可能使用精确的指定方式。编译器获得的信息越多，越有可能进行更好的优化。

#### Fixed（固定值）

表示在编译时指定数值的数值常量。

```cpp
template <int NumberT> class fixed;
```

如果应用于 SIMD 循环内索引值的偏移量在编译时已知，编译器就可以利用该信息。例如，为保持对齐访问，如果访问底层数据布局时的边界是固定的且已知对齐。当多个访问发生在彼此附近时，编译器将有机会检测哪些访问发生在相同的缓存行中，并可能避免重复预取同一缓存行。此外，如果迭代空间的起点在编译时已知，且是 SIMD 通道数（lane count）的倍数，编译器可以跳过生成剥离循环（peel loop）。只要可能，应优先使用 fixed 值，而不是 aligned 值或任意整数值。

<!-- ==== PAGE 460 ==== -->

虽然 `std::integral_constant<int>` 提供相同的功能，但该库定义了自有类型，以提供重载运算符，并避免与其它代码与 `std::integral_constant<int>` 的交互发生冲突。

下表提供有关 fixed 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `int NumberT` | fixed 将表示的数值。 |

下表提供有关 fixed 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int value = NumberT` | 编译时已知的数值。 |
| `constexpr operator value_type() const` | 返回值：该数值。 |
| `constexpr value_type operator()() const;` | 返回值：该数值。 |

为类型 `sdlt::fixed<>` 定义了常量表达式算术运算符 `+`、`-`（一元和二元）、`*` 和 `/`，并将在编译时求值。

后缀 `_fixed` 是 C++11 用户自定义字面量（user-defined literal）。例如，`1080_fixed` 等价于 `fixed<1080>`。请比较下面两个示例的可读性。

```cpp
foo3d(fixed<1080>(), fixed<1920>());
```

与

```cpp
foo3d(1080_fixed, 1920_fixed);
```

注意：本说明不适用于 SYCL。`sdlt::fixed<NumberT>` 类型取代了 SDLT v1 中已弃用的 `sdlt::fixed_offset<OffsetT>` 类型。强烈建议使用 `sdlt::fixed<NumberT>`。不过，在此版本中提供了模板别名，将 `sdlt::fixed_offset<OffsetT>` 映射到 `sdlt::fixed<NumberT>`。

#### Aligned（对齐值）

表示在编译时已知为某个 IndexAlignment 的倍数的整数值。

```cpp
template <int IndexAlignmentT> class aligned;
```

如果您能告诉编译器，您知道某个整数将是已知值的倍数，那么当与 SIMD 循环内的循环索引结合时，编译器就可以利用该信息，在访问底层数据布局时保持对齐访问。

在内部，整数值转换为块计数（block count），其中：

```
block_count = value/IndexAlignmentT;
```

重载的数学运算随后可以根据需要使用该对齐的块计数。`value()` 表示为 `AlignmentT*block_count`，使编译器能够证明 `value()` 是 `AlignmentT` 的倍数，从而可以利用对齐优化。

下表提供有关 aligned 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `int IndexAlignmentT` | 用户声明该数字是其中倍数的对齐值。`IndexAlignmentT` 必须是 2 的幂。 |

<!-- ==== PAGE 461 ==== -->

下表提供有关 aligned 中定义为成员的类型的信息。

| 成员类型 | 说明 |
| --- | --- |
| `typedef int value_type` | 数值的类型。 |
| `typedef int block_type` | block_count 的类型。 |

下表提供有关 aligned 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static const int index_alignment` | `IndexAlignmentT` 的值。 |
| `aligned()` | 构造空（未初始化）对象。 |
| `explicit aligned(value_type)` | 构造时计算 `block_count = a_value / IndexAlignmentT`。 |
| `aligned(const aligned& a_other)` | 构造时从 `a_other` 复制 block_count。`a_other` 必须具有相同的 `IndexAlignmentT`。 |
| `template<int OtherAlignment> explicit aligned(const aligned& other)` | 构造时通过避免计算 `other.value()` 来优化 block_count 的计算。必须满足 `a_other` 的 `IndexAlignmentT < IndexAlignmentT` 且 `other.value()` 是 `IndexAlignmentT` 的倍数。 |
| `template<int OtherAlignment> aligned(const aligned& other)` | 构造时用乘法代替除法计算 block_count。必须满足 `a_other` 的 `IndexAlignmentT > IndexAlignmentT`。 |
| `static aligned from_block_count(block_type block_count)` | 直接使用提供的 block_count 创建 aligned 实例，避免任何数学运算。 |
| `value_type value() const` | 计算 aligned 所表示的值。返回值：`aligned_block_count()*IndexAlignmentT` |
| `operator value_type()` | 转换为 int。返回值：`value()` |
| `block_type aligned_block_count() const` | 转换为 int。返回值：块计数。 |

aligned 类型支持以下运算。

| 运算 | 说明 |
| --- | --- |
| `operator *(int)`，可交换（commutative） | 缩放值。返回值：`aligned<IndexAlignmentT>` |
| `operator *(fixed<V>)`，可交换 | 将 IndexAlignment 缩放 2^M，将值缩放 K。必须满足 `V = 2^M*K`（V 是 2 的幂的倍数）。返回值：`aligned<IndexAlignmentT*(2^M)>` |
| `operator *(aligned<OtherAl>)` | 将 IndexAlignment 缩放 OtherAl，将 block_count 缩放参数。返回值：`aligned<IndexAlignmentT*OtherAl>` |
| `int operator/(fixed<IndexAlignmentT>)` | 返回值：`aligned_block_count()` |
| `int operator/(fixed<-IndexAlignmentT>)` | 返回值：`-aligned_block_count()` |
| `int operator/(fixed<V>)` | 必须满足 `abs(V) > IndexAlignmentT && IndexAlignmentT%V == 0`。返回值：`aligned_block_count()/(V/IndexAlignmentT)` |
| `int operator/(fixed<V>)` | 必须满足 `abs(V) < IndexAlignmentT && V % IndexAlignmentT == 0`。返回值：`aligned_block_count()*(IndexAlignmentT/V)` |

<!-- ==== PAGE 462 ==== -->

| 运算 | 说明 |
| --- | --- |
| `aligned operator -()` | 返回值：取负值后的同类型 aligned。 |
| `aligned operator -(const aligned &) const` | 返回值：差值对应的同类型 aligned。 |
| `template<int OtherAl> aligned<?> operator -(const aligned<OtherAl>&) const` | 与其它对齐值的差。行为与返回的对齐类型取决于操作数对齐值之间的关系。返回值：按传入对齐值的较小者表示差值。 |
| `template<int V> aligned<?> operator -(const fixed<V> &) const` | 与固定值的差。行为与返回的对齐类型取决于 `aligned<>` 操作数的对齐值与 V 的值之间的关系。返回值：调整后的差值 aligned 值。 |
| `aligned operator +(const aligned &) const` | 返回值：和值对应的同类型 aligned。 |
| `template<int OtherAl> aligned<?> operator +(const aligned<OtherAl>&) const` | 与其它对齐值的和。行为与返回的对齐类型取决于操作数对齐值之间的关系。返回值：按传入对齐值的较小者表示和值。 |
| `template<int V> aligned<?> operator +(const fixed<V> &) const` | 与固定值的和。行为与返回的对齐类型取决于 `aligned<>` 操作数的对齐值与 V 的值之间的关系。返回值：调整后的和值 aligned 值。 |

<!-- ==== PAGE 463 ==== -->

| 运算 | 说明 |
| --- | --- |
| `template<int OtherAl> aligned operator +=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则递增 aligned 对象的值。返回值：带递增值的 aligned。 |
| `template<int OtherAl> aligned operator -=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则递减 aligned 对象的值。返回值：带递减值的同类型 aligned。 |
| `template<int OtherAl> aligned operator *=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则乘以 aligned 对象的值。返回值：带相乘结果的同类型 aligned。 |
| `template<int OtherAl> aligned operator /=(const aligned<OtherAl> &) const` | 如果 `IndexAlignmentT` 与 `OtherAl` 兼容，则除以 aligned 对象的值。返回值：带相除结果的同类型 aligned。 |

注意：本说明不适用于 SYCL。`sdlt::aligned<>` 类型取代了 SDLT v1 中已弃用的 `sdlt::aligned_offset<>` 类型。强烈建议使用 `sdlt::aligned<>`，不过在此版本中提供了模板别名，将 `sdlt::aligned_offset<>` 映射到 `sdlt::aligned<>`。

#### int

表示任意整数值。在支持 `fixed<>` 和 `aligned<>` 值的接口中，也可以使用普通的整数值。它在三者中提供的信息最少，因此对编译器优化的帮助也最少。

#### aligned_offset（对齐偏移）

表示基于整数的偏移量，其值是编译时指定的某个 IndexAlignment 的倍数。`#include <sdlt/aligned_offset.h>`

**语法**

```cpp
template<int IndexAlignmentT>
class aligned_offset;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `int IndexAlignmentT` | 用户声明偏移量所具有的索引对齐值。 |

**说明**

aligned_offset 是一个已弃用的功能。

如果我们能告诉编译器，我们知道某个偏移量将是已知值的倍数，那么当与 SIMD 循环内的循环索引结合时，编译器就可以利用该信息，在访问底层数据布局时保持对齐访问。

在内部，偏移量值转换为块计数。

```
Block Count = offsetValue/IndexAlignmentT;
```

<!-- ==== PAGE 464 ==== -->

索引随后可以根据需要使用该对齐的块计数。

| 成员 | 说明 |
| --- | --- |
| `static const int IndexAlignment = IndexAlignmentT;` | 偏移量是其倍数的对齐值。 |
| `explicit aligned_offset(const int offset)` | 基于偏移量构造实例。 |
| `static aligned_offset from_block_count(int aligned_block_count);` | 返回值：基于 aligned_block_count 的实例，其中偏移量值 = `IndexAlignment*aligned_block_count`。 |
| `int aligned_block_count() const;` | 返回值：表示偏移量值所需的 IndexAlignment 块的数量。 |
| `int value() const;` | 返回值：偏移量值。 |

#### fixed_offset（固定偏移）

表示基于整数的偏移量，其值在编译时指定。`#include <sdlt/fixed_offset.h>`

**语法**

```cpp
template <int OffsetT> fixed_offset;
```

**参数**

| 参数 | 说明 |
| --- | --- |
| `int OffsetT` | fixed_offset 将表示的值。 |

**说明**

fixed_offset 是一个已弃用的功能。

如果我们能在编译时告诉编译器某个偏移量，那么当与 SIMD 循环内的循环索引结合时，编译器就可以利用该信息，在访问底层数据布局时保持对齐访问（如果该偏移量是对齐的）。当多个访问发生在彼此附近时，编译器将有机会检测哪些访问发生在相同的缓存行中，并可能避免重复预取同一缓存行。只要可能，应优先使用 fixed_offset，而不是 aligned_offset 或基于整数的偏移量。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int value = OffsetT` | 编译时已知的偏移量值。 |

<!-- ==== PAGE 465 ==== -->

### Indexes（索引）

`soa1d_container` 和 `aos1d_container` 的访问器 `[]` 运算符可以接受基于整数的循环索引。但是，如果对该循环索引应用了任何修改，则其在传递给 `[]` 运算符之前被处理时，该索引是循环索引这一事实可能会被编译器丢失。

为避免这种情况，SDLT 提供了一些类来包装循环索引，这些类可捕获偏移量的多次加法或减法（请参阅「Offsets（偏移量）」一节）。生成的索引可以传给 `[]`，并保留原始循环索引，同时跟踪要应用于底层数据布局的、带偏移量的任何算术运算。

基于模板（stencil）的算法在数据访问期间通常需要应用偏移量。

对于常规线性循环，请使用 `linear_index` 包装循环索引。

#### linear_index（线性索引）

包装在迭代空间中线性迭代的基于整数的循环索引。`#include <sdlt/linear_index.h>`

**语法**

```cpp
class linear_index;
```

**说明**

在线性循环内部，将循环索引包装为 `linear_index`，以允许添加或减去偏移量。

| 成员 | 说明 |
| --- | --- |
| `explicit linear_index(int an_index);` | 从循环索引构造实例。 |
| `int value() const;` | 返回原始循环索引。 |

#### n_index_t

可变参数模板类 `n_index_t` 描述 N 维容器内的位置。具体而言，即维度数量以及每个维度的索引值。

**语法**

```cpp
template<typename... TypeListT>
class n_index_t
```

**说明**

`n_index_t` 将 n 维空间内的位置表示为每个维度的索引值序列。每个维度的索引可以由不同类型的值表示。这种灵活性使得同一个接口既可以用于声明索引在编译时完全已知（使用 `fixed<int NumberT>`）的 `n_index_t`，也可以用于仅在运行时才知道（使用 `int`）的 `n_index_t`，或者仅在运行时才知道但保证是对齐（`aligned<int Alignment>`）的倍数的 `n_index_t`。有关更多详细信息，请参阅「Number Representation（数值表示）」一节。

此类的对象可用于标识容器中的单元、描述 `n_bounds()` 的包含式下界、以及访问器 `translated_to()` 的 n 维位置。

下表提供有关 `n_index_t` 模板参数的信息。

| 模板参数 | 说明 |
| --- | --- |
| `typename... TypeListT` | 以逗号分隔的类型列表，其中提供的类型数量决定维度数量。列表中的每个类型标识相应维度的索引应如何表示。维度的顺序与 C++ 声明多维数组的下标顺序相同，从最左到最右。要求：类型必须为 `int`、`fixed<NumberT>` 或 `aligned<AlignmentT>`。 |

<!-- ==== PAGE 466 ==== -->

下表提供有关 `n_index_t` 成员的信息。

| 成员 | 说明 |
| --- | --- |
| `static constexpr int rank;` | 维度数量。 |
| `static constexpr int row_dimension = rank-1;` | 最后一个维度（行，row）的索引。 |
| `n_index_t()` | 默认构造函数。对 extent 类型使用默认值。要求：`TypeListT` 中的每个类型都可默认构造。效果：构造 `n_index_t`，使用 `TypeListT` 中每个类型的默认值作为维度大小。一般而言，只有当每个类型都是 `fixed<NumberT>` 时才会被正确初始化。 |
| `n_index_t(const n_extent_t &a_other)` | 复制构造函数。效果：构造 `n_index_t`，从 `a_other` 复制每个维度的索引值。 |
| `explicit n_index_t(const TypeListT & … a_values)` | 返回值：以原生类型返回最后一个 extent。效果：构造 `n_index_t`，使用作为参数传入的 `a_values` 列表中对应的值初始化每个维度。使用时，`a_values` 是一个以逗号分隔的值列表，其长度和类型由 `TypeListT` 定义。 |
| `template<int DimensionT> auto get() const` | 要求：`DimensionT >= 0` 且 `DimensionT < rank`。效果：确定 `DimensionT` 的索引值。返回值：以 `DimensionT` 在 0 基 `TypeListT` 中的位置所声明的类型，返回指定 `DimensionT` 的索引值。 |
| `n_index_t operator +() const` | 效果：确定每个维度索引的正一元值，实际上不执行任何操作。返回值：当前实例的副本。 |
| `auto operator -() const` | 效果：确定每个维度索引的负一元值。返回值：`n_index[-get<0>()][-get<1>()][-get<…>()][-get<row_dimension>()]` |
| `template<class... OtherTypeListT> auto operator +(const n_index_t<OtherTypeListT...> & a_other) const` | 要求：`a_other` 的秩与本实例相同。效果：构建 `n_index_t`，其值为每个维度的索引值与 `a_other` 对应值相加的结果。 |


