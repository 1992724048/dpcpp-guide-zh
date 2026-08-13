<!-- ==== PAGE 763 ==== -->

向量化（Vectorization）

例如：

```cpp
try {
  auto P = platform(gpu_selector{});
  auto RootDevices = P.get_devices();
  auto C = context(RootDevices);
  for (auto &D : RootDevices) {
    // Context has multiple root-devices, data can be shared across multi-card (requires 
// explicit copying)
    auto Q = queue(C, D);
    Q.submit([&](handler& cgh) {...});
  }
}
```

注意：不要忘记根据你的编程模型和算法来分配/同步内存。

## 多片（Multi-tile）多卡（Multi-card）示例

作为下一步，你可以探索以下两个多片和多卡编程示例：

- dgemm
- gpu2gpu

## 自动向量化（Automatic Vectorization）

自动向量化器（auto-vectorizer，也称为自动向量化器）是编译器的一个组件，它会自动使用 Intel® 流式 SIMD 扩展（Intel® SSE、Intel® SSE2、Intel® SSE3 和 Intel® SSE4）、补充流式 SIMD 扩展（SSSE3）指令集、Intel® 高级向量扩展（Intel® AVX、Intel® AVX2）指令集以及 Intel® 高级向量扩展 512（Intel® AVX-512）指令集中的 SIMD 指令。向量化器检测程序中可以并行执行的操作，并将顺序操作转换为并行操作；例如，向量化器将一次处理最多 16 个元素的顺序 SIMD 指令转换为并行操作（取决于数据类型）。

当编译器生成打包（packed）SIMD 指令来展开（unroll）循环时，就会发生自动向量化。由于打包指令一次可对多个数据元素进行操作，因此循环执行效率更高。此过程被称为自动向量化，只是为了强调编译器自身识别并优化合适的循环，而无需外部输入。不过需要注意的是，在某些情况下，代码中可能需要应用某些关键字或编译指令（pragma）才能发生自动向量化。

编译器支持多种自动向量化提示（hint），可帮助编译器生成有效的向量指令。自动向量化在 Intel® 64 架构上受支持。Intel® Advisor 是包含在 Intel® oneAPI 基础工具包（Base Toolkit）中的一个独立工具，它提供了向量化顾问（Vectorization Advisor）功能，可以分析编译器的优化报告，并就增强向量化提出建议。

注意：此选项在默认优化级别下同时为 Intel® 微处理器和非 Intel 微处理器启用向量化。向量化可能会调用库例程，这可能导致在 Intel® 微处理器上的性能提升优于非 Intel 微处理器。向量化还可能受到某些选项的影响，例如 /arch（Windows）、-m（Linux）或 [Q]x。

<!-- ==== PAGE 764 ==== -->

## 向量化编程指南（Vectorization Programming Guidelines）

在 Intel® oneAPI DPC++/C++ Compiler 中包含向量化器组件的目标是自动利用单指令多数据（single-instruction multiple-data，SIMD）处理。用户可以通过向编译器提供附加信息来提供帮助，例如使用自动向量化提示或编译指令（pragma）。

注意：此选项在默认优化级别下同时为 Intel® 微处理器和非 Intel 微处理器启用向量化。向量化可能会调用库例程，这可能导致在 Intel® 微处理器上的性能提升优于非 Intel 微处理器。向量化还可能受到某些选项的影响，例如 /arch（Windows）、-m（Linux）或 [Q]x。

### 最内层循环的向量化指南（Guidelines to Vectorize Innermost Loops）

遵循以下指南来向量化最内层循环体。

使用：

- 直线代码（straight-line code，单个基本块）。
- 仅向量数据（数组和赋值右侧的不变表达式）。数组引用可以出现在赋值左侧。
- 仅赋值语句。

避免：

- 函数调用（数学库调用除外）。
- 不可向量化的操作（要么因为循环无法向量化，要么因为某个操作需要通过多条指令进行模拟）。
- 在同一个循环中混合可向量化的类型（会导致资源利用率降低）。
- 依赖数据的循环退出条件（会导致向量化失败）。

要使代码可向量化，你需要修改循环。你只应进行能够启用向量化的更改，并避免这些常见更改：

- 循环展开（loop unrolling），编译器会自动执行此操作。
- 将循环体中含有多个语句的一个循环分解为多个单语句循环。

### 限制（Restrictions）

有一些限制需要考虑。向量化取决于两大因素：硬件和源代码风格。

| 因素 | 说明 |
| ---- | ---- |
| 硬件 | 编译器受底层硬件施加的限制约束。例如，Intel® 流式 SIMD 扩展（Intel® SSE）的向量内存操作仅限于跨步为 1（stride-1）的访问，并且偏好 16 字节对齐的内存引用。这意味着即使编译器在抽象层面将循环识别为可向量化，它仍可能不会针对某个特定的目标架构对循环进行向量化。 |
| 源代码风格 | 编写源代码的风格可能会抑制向量化。例如，除非指针与变量的关联在同一过程中建立，否则应避免使用指针。否则，编译器可能无法证明两个内存引用指向不同的位置。 |

许多阻碍编译器自动向量化的风格问题都出现在循环结构中。模糊性源于循环体内的关键字、运算符、数据引用、指针算术和内存操作的复杂性。

<!-- ==== PAGE 765 ==== -->

通过理解这些限制并知道如何解读诊断信息（diagnostic message），你可以修改程序以克服已知限制并实现有效的向量化。

### 编写可向量化代码的指南（Guidelines for Writing Vectorizable Code）

遵循以下指南编写可向量化代码：

- 使用简单的 for 循环。避免复杂的循环终止条件——循环上限必须在循环内保持不变（invariant）。对于嵌套循环中的最内层循环，你可以将上限迭代次数设置为外层循环索引的函数。
- 编写直线代码。避免诸如 switch、goto 或 return 语句之类的分支；避免大多数函数调用；以及避免无法作为掩码赋值（masked assignment）处理的 if 结构。
- 避免循环迭代之间的依赖，或者至少避免读后写（read-after-write）依赖。
- 尽量使用数组记号而不是指针。C 程序尤其对指针的使用几乎不加限制；别名的（aliased）指针可能导致意外的依赖。没有帮助的情况下，编译器通常无法判断对包含指针的代码进行向量化是否安全。
- 在可行的情况下，直接在数组下标中使用循环索引，而不是递增单独的计数器作为数组地址。
- 高效访问内存：
  - 内层循环优先使用单位跨步（unit stride）。
  - 尽量减少间接寻址（indirect addressing）。
  - 将数据对齐到 16 字节边界（针对 Intel® SSE 指令）。
  - 仔细选择合适的数据布局。大多数多媒体扩展指令集对对齐相当敏感。

例如，Intel® SSE 的数据移动指令对内存中 16 字节边界对齐的数据操作效率要高得多。因此，向量化编译器能否成功还取决于它选择合适数据布局的能力，该数据布局与代码重构（如循环剥离（loop peeling））相结合，可使整个程序中的内存访问保持对齐。

- 使用对齐的数据结构：数据结构对齐（data structure alignment）是指任何数据对象相对于其他对象的调整。
  可以使用声明 __declspec(align)。
  注意：请谨慎使用此提示。在使用 Intel® SSE 时，错误使用对齐数据移动会导致异常。
- 使用结构数组（structure of arrays，SoA）而不是数组结构（array of structures，AoS）：数组是最常见的数据结构类型，它包含可以通过序号索引访问的连续数据项集合。你可以将此数据组织为数组结构（AoS）或结构数组（SoA）。虽然 AoS 组织非常适合封装，但它可能妨碍向量处理的使用。为了使所得代码的向量化更有效，你还可以选择合适的数据结构。

### 动态对齐优化（Dynamic Alignment Optimizations）

动态对齐优化可以提高向量化代码的性能，尤其是对于长循环次数（trip count）的循环。禁用此类优化可能会降低性能，但它可能改善结果的逐位可重现性，将数据位置从可能的不一致来源中排除。

要启用或禁用动态数据对齐优化，请指定选项 /Qopt-dynamic-align[-]（Windows）或 -q[no-]opt-dynamic-align（Linux）。

<!-- ==== PAGE 766 ==== -->

## 使用对齐的数据结构（Use Aligned Data Structures）

数据结构对齐（data structure alignment）是任何数据对象相对于其他对象的调整。Intel® oneAPI DPC++/C++ Compiler 可能会将单个变量对齐到特定的起始地址以加快内存访问。在某些不支持硬件对齐的目标处理器上，未对齐的内存访问可能会导致巨大的性能损失。

对齐是内存地址的一种属性，表示为地址数值对 2 的幂取模。除了地址之外，单个数据项还有大小。如果数据项的地址与其大小对齐，则称该数据项为自然对齐（naturally aligned）；否则，称其为未对齐（misaligned）。例如，如果用于标识 8 字节浮点数据项的地址与 8 对齐，则该数据项是自然对齐的。

数据结构是在计算机中存储数据以便高效使用的一种方式。通常，精心选择的数据结构可以使用更高效的算法。设计良好的数据结构可以以尽可能少的资源（执行时间和内存空间）执行各种关键操作。示例：

```cpp
struct MyData{ 
   short   Data1; 
   short   Data2; 
   short   Data3; 
};
```

在上面的示例数据结构中，如果 short 类型存储在内存的两个字节中，则数据结构的每个成员都对齐到两字节边界。Data1 将位于偏移量 0，Data2 位于偏移量 2，Data3 位于偏移量 4。该结构的大小为六个字节。结构每个成员的类型通常有必需的对齐，这意味着除非你另有要求，否则它对齐到预定边界。在编译器做出了次优对齐决策的情况下，你可以使用声明 __declspec(align(base,offset))（其中 0 <= offset < base 且 base 为 2 的幂）将数据结构分配到距某个基址的偏移处。

考虑一个例子：应用程序的大部分执行时间花费在以下形式的循环中：

```cpp
double a[N], b[N]; 
  ... 
for (i = 0; i < N; i++){ a[i+1] = b[i] * 3; }
```

如果两个数组的第一个元素都对齐在 16 字节边界上，那么向量化后必须使用对 b 元素的未对齐加载或对 a 元素的未对齐存储。

在这种情况下，剥离（peeling）一次迭代没有帮助，但你可以强制实现如下所示的对齐。这种对齐在向量化后会产生两种对齐的访问模式（假设 double 大小为 8 字节）：

```cpp
__declspec(align(16, 8))  double a[N]; 
__declspec(align(16, 0))  double b[N]; 
/* or simply "align(16)"  */
```

如果使用指针变量，编译器通常无法在编译时确定访问模式的对齐。考虑下面这个简单的 fill() 函数：

```cpp
void fill(char *x) { 
  int i; 
  for (i = 0; i < 1024; i++){ x[i] = 1; } 
}
```

<!-- ==== PAGE 767 ==== -->

如果没有更多信息，编译器无法对上述循环访问的内存区域的对齐做任何假设。此时，编译器可能决定使用未对齐的数据移动指令对该循环进行向量化，或者生成如下所示的运行时对齐优化：

```cpp
peel = x & 0x0f; 
if (peel != 0) {
  peel = 16 - peel; 
  /* runtime peeling loop */
  for (i = 0; i < peel; i++) { x[i] = 1; } 
} 
/* aligned access */ 
for (i = peel; i < 1024; i++) { x[i] = 1; }
```

运行时优化提供了获得对齐访问模式的一种普遍有效的方法，代价是代码大小和测试开销略有增加。如果传入的访问模式已对齐在 16 字节边界上，你可以使用函数中的提示 __builtin_assume_aligned 将此信息传递给编译器，从而避免此开销。

例如，假设地址为 n2 的内存块对齐在 16 字节边界上，你可以引入一个优化。你可以使用 __builtin_assume (n2%16==0)。

注意：错误使用对齐数据移动会导致 Intel® SSE 异常。

## 使用结构数组（SoA）还是数组结构（AoS）

最常见和最广为人知的数据结构是数组，它包含可以通过序号索引访问的连续数据项集合。此数据可以组织为数组结构（AoS）或结构数组（SoA）。虽然 AoS 组织非常适合封装，但对于向量处理来说效果很差。

你可以选择合适的数据结构，使所得代码的向量化更有效。为了说明这一点，比较用于存储一组三维点的 r、g、b 分量的传统数组结构（AoS）布局与用于存储该组点的备选结构数组（SoA）布局。

例如，AoS 布局中带有数据的点结构：

```cpp
struct Point{ 
   float r; 
   float g; 
   float b; 
}
```

<!-- ==== PAGE 768 ==== -->

例如，SoA 布局中带有数据的点结构：

```cpp
struct Points{ 
   float* x; 
   float* y; 
   float* z; 
}
```

使用 AoS 布局时，一个在移动到下一个点之前访问 RGB 点所有分量的循环表现出良好的引用局部性（locality of reference）。这是因为获取的缓存行中的所有元素都被使用了。AoS 布局的缺点是，此类循环中的每个单独内存引用都表现出非单位跨步（non-unit stride），这通常会对向量性能产生不利影响。此外，只访问所有点单个分量的循环表现出较差的引用局部性，因为获取的缓存行中的许多元素仍未被使用。

使用 SoA 布局时，单位跨步的内存引用更有利于有效的向量化，并且在三个数据流中的每一个内部仍然表现出良好的引用局部性。因此，使用 SoA 布局的应用程序在使用向量化编译器编译时，其性能可能优于基于 AoS 布局的应用程序。这种性能差异在早期实现阶段可能并不明显。

在开始向量化之前，请尝试一些简单的规则：

- 使你的数据结构对向量友好。
- 确保内层循环索引对应于数据中最外层（最后一个）数组索引（行主序（row-major order））。
- 使用结构数组（SoA）而不是数组结构（AoS）。

例如，在处理三维坐标时，为每个分量使用三个单独的数组（SoA），而不是使用一个包含三分量结构的数组（AoS）。为避免最终会阻止向量化的循环之间的依赖，请为每个分量使用三个单独的数组（SoA），而不是一个三分量结构的数组（AoS）。

使用 AoS 布局时，每次迭代通过计算 XYZ 产生一个结果，但它最多只能使用 SSE 单元的 75%，因为第四个分量未被使用。有时编译器可能只使用一个分量（25%）。

使用 SoA 布局时，每次迭代通过计算 XXXX、YYYY 和 ZZZZ 产生四个结果，使用 SSE 单元的 100%。SoA 布局的一个缺点是代码长度很可能是原来的三倍。

如果你的原始数据布局是 AoS 格式，你可能要考虑在关键循环之前转换为 SoA：

- 使用提供所需精度的最小数据类型，以最大化潜在的 SIMD 宽度。（如果只需要 16 位，使用 short 而不是 int 可能会产生 8 路或 4 路 SIMD 并行度的差别。）
- 避免混合数据类型以尽量减少类型转换。
- 避免 SIMD 硬件不支持的操作。
- 使用处理器可用的所有指令集。为你的处理器类型使用适当的命令行选项，或选择适当的 IDE 选项（仅限 Windows）：

<!-- ==== PAGE 769 ==== -->

- 如果应用程序仅运行在 Intel® 处理器上，请使用 Project > Properties > C/C++ > Code Generation [Intel C++] > Intel Processor-Specific Optimization。
- 如果应用程序运行在兼容的非 Intel 处理器上，请使用 Project > Properties > C/C++ > Code Generation > Enable Enhanced Instruction Set。

- 向量化编译器通常有一些内置的效率启发式规则，用于决定向量化是否可能提高性能。Intel® oneAPI DPC++/C++ Compiler 会禁用对具有许多未对齐或非单位跨步数据访问模式的循环的向量化。如果实验表明向量化可以提高性能，你可以在循环前使用 #pragma vector always 提示来覆盖此行为。无论效率分析的结果如何（只要向量化是安全的），编译器都会对任何循环进行向量化。

### 另请参阅（See Also）

- __declspec(align)
- Vectorization and Loops（向量化与循环）
- Loop Constructs（循环结构）
- qopt-dynamic-align, Qopt-dynamic-align 编译器选项

## 使用自动向量化（Use Automatic Vectorization）

以下信息将指导你设置自动向量化器。

### 向量化加速（Vectorization Speedup）

向量化加速来自哪里？考虑以下示例代码，其中 a、b 和 c 是整数数组：

```cpp
for (i=0;i<=MAX;i++)
   c[i]=a[i]+b[i];
```

如果未启用向量化，并且你使用 O1、-no-vec（Linux）或 /Qvec-（Windows）选项进行编译，则编译器处理代码时 SIMD 寄存器中留有未使用的空间，即使每个寄存器可以容纳三个额外的整数。如果启用了向量化（使用 O2 或更高选项编译），编译器可以使用额外的寄存器在单条指令中执行四次加法。只要你在默认优化（O2）或更高级别下编译，编译器就会寻找向量化机会。

注意：此选项在默认优化级别下同时为 Intel® 微处理器和非 Intel 微处理器启用向量化。向量化可能会调用库例程，这可能导致在 Intel® 微处理器上的性能提升优于非 Intel 微处理器。向量化还可能受到某些选项的影响，例如 /arch（Windows）、-m（Linux）或 [Q]x。

#### Linux

要评估性能提升，请运行 guided_matmul_opt_report：

1. 在 $ONEAPI_ROOT 目录中引用（source）环境脚本，例如 setvars.sh。

<!-- ==== PAGE 770 ==== -->

2. 导航到 oneAPI-samples/DirectProgramming/C++/CompilerInfrastructure/guided_matmul_opt_report 目录。此应用程序使用以下循环将向量乘以矩阵：

```cpp
    for (i = 0; i < size1; i++) {
        b[i] = 0;
        for (j = 0;j < size2; j++) {
            b[i] += a[i][j] * x[j];
        }
    }
```

3. 构建并运行应用程序，首先不启用自动向量化。默认的 O2 优化会启用向量化，因此你需要使用单独的选项禁用它。

```bash
icx -qopt-report=3 -O2 -xAVX -no-vec Driver.c Multiply.c -o NoVectMult
./NoVectMult
```

4. 构建并运行应用程序，这次启用自动向量化。

```bash
icx -qopt-report=3 -O2 -xAVX -vec    Driver.c Multiply.c -o VectMult
./VectMult
```

#### Windows

要评估性能提升，请运行 guided_matmul_opt_report：

1. 在 $ONEAPI_ROOT 目录中引用（source）环境脚本，例如 setvars.sh。
2. 导航到 oneAPI-samples/DirectProgramming/C++/CompilerInfrastructure/guided_matmul_opt_report 目录。此应用程序使用以下循环将向量乘以矩阵：

```cpp
    for (i = 0; i < size1; i++) {
        b[i] = 0;
        for (j = 0;j < size2; j++) {
            b[i] += a[i][j] * x[j];
        }
    }
```

3. 构建并运行应用程序，首先不启用自动向量化。默认的 O2 优化会启用向量化，因此你需要使用单独的选项禁用它。

```bash
icx-cl /Qopt-report=3 /O2 /QxAVX /Qvec-  Driver.c Multiply.c -o NoVectMult
NoVectMult.exe
```

4. 构建并运行应用程序，这次启用自动向量化。

```bash
icx-cl icx-cl /Qopt-report=3 /O2 /QxAVX /Qvec  Driver.c Multiply.c -o VectMult  
VectMult.exe
```

当你比较两次运行的时间时，你可能会发现向量化版本运行得更快。非向量化版本的时间仅比使用 O1 选项编译获得的时间略快。

### 向量化的障碍（Obstacles to Vectorization）

以下问题并不总是阻止向量化，但经常导致编译器认为向量化不值得。

- 非连续内存访问：四个连续的整数或浮点值，或两个连续的 double，可以在单条 SSE 指令中直接从内存加载。但如果四个整数不相邻，则必须使用多条指令分别加载，这效率要低得多。

<!-- ==== PAGE 771 ==== -->

非连续内存访问最常见的例子是带非单位跨步或带间接寻址的循环，如下例所示。除非计算量远大于非连续内存访问的开销，否则编译器很少对这些循环进行向量化。

```cpp
// arrays accessed with stride 2 
for (int i=0; i<SIZE; i+=2)  b[i] += a[i] * x[i]; 
// inner loop accesses a with stride SIZE 
for (int j=0; j<SIZE; j++)  {
  for (int i=0; i<SIZE; I++)   b[i] += a[i][j] * x[j]; 
} 
// indirect addressing of x using index array
  for (int i=0; i<SIZE; i+=2)  b[i] += a[i] * x[index[i]];
```

向量化报告的典型消息是：vectorization possible but seems inefficient（可以向量化但似乎效率低下），不过间接寻址也可能产生以下报告：existence of vector dependence（存在向量依赖）。

- 数据依赖（data dependency）：向量化会改变循环内操作的顺序，因为每条 SIMD 指令同时操作多个数据元素。只有在此顺序的改变不会改变计算结果的情况下，才能进行向量化。
  - 最简单的情况是写入（存储到）的数据元素不出现在单个循环的任何其他迭代中。在这种情况下，原始循环的所有迭代彼此独立，可以按任意顺序执行而不会改变结果。可以使用任何并行方法安全地执行该循环，包括向量化。
  - 当一个变量在一次迭代中写入并在后续迭代中读取时，存在读后写（read-after-write）依赖，也称为流依赖（flow dependency），例如：

```cpp
A[0]=0; 
for (j=1; j<MAX; j++)  A[j]=A[j-1]+1; 
          // this is equivalent to: 
   A[1]=A[0]+1;   
   A[2]=A[1]+1;   
   A[3]=A[2]+1; 
   A[4]=A[3]+1;
```

j 的值被传播到所有 A[j]。这不能安全地向量化：如果前两次迭代由一条 SIMD 指令同时执行，则第二次迭代会在第一次迭代计算出 A[1] 的值之前使用该值。

  - 当一个变量在一次迭代中读取并在后续迭代中写入时，这是写后读（write-after-read）依赖，也称为反依赖（anti-dependency），例如：

```cpp
for (j=1; j<MAX; j++)  A[j-1]=A[j]+1; 
          // this is equivalent to: 
   A[0]=A[1]+1;
   A[1]=A[2]+1;
   A[2]=A[3]+1;
   A[3]=A[4]+1;
```

这种写后读依赖对于一般的并行执行是不安全的，因为带写入的迭代可能在带读取的迭代之前执行。j 值较高的迭代不可能在 j 值较低的迭代完成之前完成，因此向量化是安全的（它给出的结果与非向量化代码相同）。

<!-- ==== PAGE 772 ==== -->

以下示例可能不安全，因为向量化可能导致 A 的某些元素在第二条 SIMD 指令使用之前被第一条 SIMD 指令覆盖。

```cpp
for (j=1; j<MAX; j++)  {
  A[j-1]=A[j]+1;
} 
   // this is equivalent to: 
   A[0]=A[1]+1;   
   A[1]=A[2]+1;   
   A[2]=A[3]+1;
   A[3]=A[4]+1;
```

  - 读后读（read-after-read）情况实际上不是依赖，也不会阻止向量化或并行执行。如果一个变量未被写入，则读取多少次都无关紧要。
  - 写后写（write-after-write）或输出依赖（output dependency），即同一个变量在多个迭代中被写入，通常对于并行执行（包括向量化）是不安全的。
  - 一个包含上述所有依赖类型的重要例外是：

```cpp
sum=0; 
for (j=1; j<MAX; j++)  sum = sum + A[j]*B[j]
```

虽然 sum 在每次迭代中既被读取又被写入，但编译器能识别此类归约（reduction）惯用法，并能够安全地对它们进行向量化。第一个示例中的循环是归约的另一个例子，其中循环不变数组元素代替了标量。

这些循环迭代之间的依赖类型有时被称为循环携带依赖（loop-carried dependencies）。

以上示例是已证实的依赖。即使只存在潜在依赖，编译器也不能安全地对循环进行向量化。例如：

```cpp
for (i = 0; i < size; i++) { c[i] = a[i] * b[i]; }
```

在上面的示例中，编译器需要确定对于某个迭代 i，c[i] 是否可能与不同迭代的 a[i] 或 b[i] 引用同一内存位置。此类内存位置有时被称为别名（aliased）。例如，如果 a[i] 指向与 c[i-1] 相同的内存位置，则存在读后写依赖。如果编译器无法排除这种可能性，它就不会对该循环进行向量化，除非你向编译器提供提示。

### 帮助编译器向量化（Help the Compiler Vectorize）

有时编译器没有足够的信息来决定对循环进行向量化。有几种方法可以向编译器提供附加信息：

- 编译指令（pragma）：
  - #pragma ivdep：可用于告诉编译器可以安全地忽略任何潜在的数据依赖。（编译器不会忽略已证实的依赖）。在存在依赖的情况下使用此编译指令可能导致错误结果。

  有些情况下，编译器无法通过静态依赖分析判断向量化是否安全。考虑以下循环：

```cpp
void copy(char *cp_a, char *cp_b, int n) {
  for (int i = 0; i < n; i++) { cp_a[i] = cp_b[i]; } 
}
```

<!-- ==== PAGE 773 ==== -->

  在没有更多信息的情况下，向量化编译器必须保守地假设指针变量 cp_a 和 cp_b 访问的内存区域可能（部分）重叠，这可能导致潜在的数据依赖，从而禁止将此循环直接转换为 SIMD 指令。此时，编译器可能决定保持循环串行，或生成运行时重叠测试，其中真分支中的循环可以转换为 SIMD 指令：

```cpp
if (cp_a + n < cp_b || cp_b + n < cp_a) 
          /* vector loop */ 
  for (int i = 0; i < n; i++) cp_a[i] = cp_b [I]; 
  else 
          /* serial loop */ 
  for (int i = 0; i < n; i++) cp_a[i] = cp_b[i];
```

  运行时数据依赖测试提供了一种在 C 或 C++ 代码中利用隐式并行的方法，代价是代码大小和测试开销略有增加。如果函数 copy 仅以特定方式使用，你可以帮助编译器：

  - 如果该函数主要用于 n 值较小或用于重叠内存区域的情况，你可以通过在循环前插入 #pragma novector 提示来阻止向量化以及相应的运行时开销。
  - 相反，如果保证循环操作非重叠内存区域，你可以通过在循环前添加 #pragma ivdep 提示将此信息提供给编译器。这会告诉编译器，可以忽略保守假设的、阻止向量化的数据依赖，从而在没有运行时数据依赖测试的情况下对循环进行向量化。

```cpp
#pragma ivdep 
void copy(char *cp_a, char *cp_b, int n) {
  for (int i = 0; i < n; i++) { cp_a[i] = cp_b[i]; } 
}
```

注意：你还可以使用 restrict 关键字。

  - #pragma loop count (n)：给出循环的典型循环次数（trip count）。这有助于编译器判断向量化是否值得，或者是否应该为循环生成备选代码路径。
  - #pragma vector always：要求编译器对循环进行向量化。
  - #pragma vector align：断言以下循环中的数据是对齐的（对于 Intel® SSE 指令集，对齐到 16 字节边界）。
  - #pragma novector：要求编译器不对某个特定循环进行向量化。
- 关键字：restrict 关键字用于断言指针引用的内存未被别名引用。该关键字需要使用 [Q]std=c99 编译器选项。上面 #pragma ivdep 下的示例也可以使用 restrict 关键字处理。

你可以像下面所示，在 cp_a 和 cp_b 的声明中使用 restrict 关键字，以告知编译器每个指针变量对某个内存区域提供独占访问。参数列表中的 restrict 限定符让编译器知道指针指向的内存没有其他别名。使用它的指针提供了在指针所在作用域内访问内存的唯一手段。即使没有 restrict 关键字代码也能被向量化，如果使用了 restrict 关键字，编译器会在运行时检查别名。

```cpp
void copy(char * __restrict cp_a, char * __restrict cp_b, int n) { 
  for (int i = 0; i < n; i++) cp_a[i] = cp_b[i]; 
}
```

当独占访问属性适用于代码中许多循环的指针变量时，此方法最适用，因为它避免了逐个标注每个可向量化循环。循环特定的 #pragma ivdep 提示和指针变量特定的 restrict 提示都必须谨慎使用，因为错误使用可能会改变原始程序预期的语义。

<!-- ==== PAGE 774 ==== -->

另一个例子是以下循环，由于指针 a、b 和 c 之间可能存在别名问题，它也可能无法被向量化：

```cpp
void add(float *a, float *b, float *c) {
  for (int i=0; i<SIZE; i++) { c[i] += a[i] + b[i]; } 
}
```

如果将 restrict 关键字添加到参数中，编译器会假设你不会用任何其他指针访问相关内存，并正确地对代码进行向量化：

```cpp
// let the compiler know, the pointers are safe with restrict 
void add(float * __restrict a, float * __restrict b, float * __restrict c) {
  for (int i=0; i<SIZE; i++) { c[i] += a[i] + b[i]; } 
}
```

使用 restrict 的缺点是并非所有编译器都支持此关键字，因此你的源代码可能会失去可移植性。

- 选项/开关：你可以使用选项启用不同级别的优化来实现自动向量化：
  - 过程间优化（interprocedural optimization，IPO）：使用 [Q]ipo 选项跨源文件启用 IPO。你向编译器提供有关循环的附加信息（循环次数、对齐或数据依赖）。启用 IPO 还可能允许内联函数调用。
  - 高级优化（high-level optimizations，HLO）：使用 O3 选项启用 HLO。这会启用额外的循环优化，使编译器更容易对转换后的循环进行向量化。

### 另请参阅（See Also）

- qopt-report, Qopt-report 编译器选项

## 向量化与循环（Vectorization and Loops）

本主题提供了有关自动向量化器与循环之间交互的更多信息。

另请参阅《向量化编程指南》（Programming Guidelines for Vectorization）。

在极少数情况下，成功的循环并行化（自动或通过 OpenMP 编译指令）可能会以非直观的方式影响编译器对不可向量化循环报告的消息。

### 可向量化循环的类型（Types of Vectorized Loops）

对于整数循环，128 位 Intel® 流式 SIMD 扩展（Intel® SSE）和 Intel® 高级向量扩展（Intel® AVX）为 32 位、16 位和 8 位整数数据类型的大多数算术和逻辑运算符提供 SIMD 指令，对 64 位整数数据类型的支持有限。

如果保留了整数环绕（wrap-around）算术的最终精度，则可以进行向量化。例如，如果最终存储的值是 16 位整数，则 32 位右移运算符不会在 16 位模式下被向量化。另外请注意，由于 Intel® SSE 和 Intel® AVX 指令集并非完全正交（例如，不支持对字节操作数的移位），因此并非所有整数运算都能真正向量化。

对于操作 32 位单精度和 64 位双精度浮点数的循环，Intel® SSE 为以下算术运算符提供 SIMD 指令：

- 加法（+）
- 减法（-）
- 乘法（*）
- 除法（/）

此外，Intel® SSE 为二元 MIN 和 MAX 运算符以及一元 SQRT 运算符提供 SIMD 指令。其他几种数学运算符（如三角函数 SIN、COS 和 TAN）的 SIMD 版本在随编译器提供的向量数学运行时库中以软件方式支持。

要可向量化，循环必须满足：

<!-- ==== PAGE 775 ==== -->

- 可计数（countable）：循环次数（trip count）必须在运行时进入循环时已知，尽管不必在编译时已知（也就是说，循环次数可以是变量，但该变量在循环期间必须保持不变）。这意味着循环的退出不能依赖于数据。
- 单入口和单出口（single entry and single exit）：正如说明循环必须可计数所暗示的那样。
- 包含直线代码：SIMD 指令对原始循环多次迭代中的数据元素执行相同操作，因此不同迭代不可能有不同的控制流；也就是说，它们不能分支。由此可知，不允许使用 switch 语句。但是，如果 if 语句可以实现为掩码赋值（通常是这种情况），则允许使用 if 语句。对所有数据元素执行计算，但仅对掩码求值为真的那些元素存储结果。
- 嵌套的最内层循环：唯一的例外是，如果原始外层循环由于某些先前的优化阶段（例如展开、循环折叠或循环交换）而转换为内层循环，或者原始最外层循环由于循环物化（loop materialization）而转换为最内层循环。
- 无函数调用：即使是 print 语句也足以阻止循环被向量化。向量化报告消息通常是：non-standard loop is not a vectorization candidate（非标准循环不是向量化候选）。两个主要的例外是内建数学函数和可以内联的函数。

允许使用内建数学函数（intrinsic math function），因为编译器运行时库包含这些函数的向量化版本。请参阅下面的这些函数列表；其中大多数同时存在 float 和 double 版本：

- acos
- acosh
- asin
- asinh
- atan
- atan2
- atanh
- cbrt
- ceil
- cos
- cosh
- erf
- erfc
- erfinv
- exp
- exp2
- fabs
- floor
- fmax
- fmin
- log
- log2
- log10
- pow
- round
- sin
- sinh
- sqrt
- tan
- tanh
- trunc

<!-- ==== PAGE 776 ==== -->

### 循环体中的语句（Statements in the Loop Body）

可向量化的操作对于浮点数据和整数数据是不同的。

#### 整数数组操作（Integer Array Operations）

循环体内的语句可以包含 char、unsigned char、short、unsigned short、int 和 unsigned int。还支持对 sqrt 和 fabs 等函数的调用。算术运算仅限于加法、减法、按位 AND、OR 和 XOR 运算符、除法（通过运行时库调用）、乘法、min 和 max。你可以混合数据类型，但这可能会以降低效率为代价。可以混合数据类型的一些示例运算符是乘法、移位或一元运算符。

#### 其他操作（Other Operations）

除上述浮点和整数操作外，不允许其他语句。特别是要注意，特殊的 __m64__m128 和 __m256 数据类型不可向量化。循环体不能包含任何函数调用。不允许使用 Intel® SSE 内建函数（例如 _mm_add_ps）或 Intel® AVX 内建函数（例如 _mm256_add_ps）。

### 产品与性能信息（Product and Performance Information）

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

修订通知 #20201201

### 另请参阅（See Also）

- Programming Guidelines for Vectorization（向量化编程指南）
- qopt-report-phase, Qopt-report-phase 编译器选项
- x, Qx 编译器选项

### 循环结构（Loop Constructs）

循环可以使用常用的 for 和 while 结构构成。

循环必须具有单入口和单出口才能被向量化。以下示例显示了可以向量化和不可以向量化的循环结构。不可向量化结构的示例显示了一个循环，由于存在提前退出循环的固有可能性而无法向量化。

可向量化的结构：

```cpp
void vec(float a[], float b[], float c[]) {
  int i = 0;
  while (i < 100) { 
// The if branch is inside body of loop.
    a[i] = b[i] * c[i];
    if (a[i] < 0.0)
        a[i] = 0.0;
        i++;
  } 
}
```

不可向量化的结构：

```cpp
void no_vec(float a[], float b[], float c[]) {
  int i = 0;
  while (i < 100) {
    if (a[i] < 50) 
// The next statement is a second exit 
// that allows an early exit from the loop.
      break;
    ++i;
  } 
}
```

<!-- ==== PAGE 777 ==== -->

### 循环退出条件（Loop Exit Conditions）

循环退出条件决定循环执行的迭代次数。例如，循环的固定索引决定迭代次数。循环迭代必须是可计数的，并且迭代次数必须表示为以下之一：

- 常量。
- 循环不变表达式。
- 最外层循环索引的线性函数。

如果循环的退出依赖于计算，则循环不可计数。以下示例显示了可计数和不可计数的循环结构。不可计数的循环示例演示了一种由于依赖循环变体计数值而导致不可计数的循环结构。

可计数循环，示例一：

```cpp
void cnt1(float a[], float b[], float c[],
          int n, int lb) { 
// Exit condition specified by "N-1b+1"
  int cnt=n, i=0;
  while (cnt >= lb) { 
// lb is not affected within loop.
    a[i] = b[i] * c[i];
    cnt--;
    i++;
  } 
}
```

可计数循环，示例二：

```cpp
void vec(float a[], float b[], float c[]) {
  int i = 0;
  while (i < 100) { 
// The if branch is inside body of loop.
    a[i] = b[i] * c[i];
    if (a[i] < 0.0)
        a[i] = 0.0;
        i++;
  } 
}
```

不可计数循环：

```cpp
void no_cnt(float a[], float b[], float c[]) {
  int i=0; 
// Iterations dependent on a[i].
  while (a[i]>0.0) {
    a[i] = b[i] * c[i];
    i++;
  } 
}
```

<!-- ==== PAGE 778 ==== -->

### 条带挖掘与清理（Strip-Mining and Cleanup）

条带挖掘（strip-mining），也称为循环分段（loop sectioning），是一种循环变换技术，用于启用循环的 SIMD 编码，也是提高内存性能的一种手段。通过将大循环分割成较小的段或条带（strip），此技术以两种方式变换循环结构：

- 如果数据在算法的不同遍历中可重用，则增加数据缓存中的时间和空间局部性。
- 将循环的迭代次数减少一个因子，该因子等于每个向量的长度，或每次 SIMD 操作执行的操作数。对于 Intel® 流式 SIMD 扩展（Intel® SSE），向量或条带长度减少四倍：每次 Intel® SSE 单精度浮点 SIMD 操作处理四个浮点数据项。

此技术最初为向量化器引入，由代码生成组成，其中每个向量操作都在小于或等于给定向量机器上最大向量长度的尺寸下完成。

编译器会自动对你的循环进行条带挖掘并生成清理循环（cleanup loop）。例如，假设编译器在向量化之前尝试对循环进行条带挖掘。向量化之后，编译器可能通过重构循环来处理条带挖掘和循环清理。

向量化之前：

```cpp
i=0; 
while(i<n) {
  // Original loop code 
  a[i]=b[i]+c[i];
  ++i; 
}
```

向量化之后：

```cpp
// The vectorizer generates the following two loops 
i=0; 
while(i<(n-n%4)) {
  // Vector strip-mined loop
  // Subscript [i:i+3] denotes SIMD execution
  a[i:i+3]=b[i:i+3]+c[i:i+3];
  i=i+4; 
} 
while(i<n) {
  // Scalar clean-up loop
  a[i]=b[i]+c[i];
  ++i; 
}
```

### 循环分块（Loop Blocking）

可以将循环分块视为在两个或更多维度上的条带挖掘。循环分块是内存性能优化的有用技术。循环分块的主要目的是尽可能消除缓存未命中。此技术将内存域转换为更小的块，而不是顺序遍历整个内存域。每个块都应该足够小，以便给定计算的所有数据都能放入缓存，从而最大限度地提高数据重用。

考虑以下示例，循环分块允许将数组 A 和 B 分成更小的矩形块，使得两个被分块的（A 和 B）块的总组合大小小于缓存大小，从而可以提高数据重用。

分块后的变换循环示例演示了对 add 函数（来自原始循环示例）进行循环分块。为了从此优化中受益，你可能必须增加缓存大小。

<!-- ==== PAGE 779 ==== -->

原始循环：

```cpp
#include <time.h> 
#include <stdio.h> 
#define MAX 7000 
void add(int a[][MAX], int b[][MAX]); 
int main() { 
int i, j; 
int A[MAX][MAX]; 
int B[MAX][MAX]; 
time_t start, elaspe; 
int sec; 
//Initialize array 
for(i=0;i<MAX;i++) {
  for(j=0;j<MAX; j++) {
    A[i][j]=j;
    B[i][j]=j;
  }
}
 start= time(NULL);
 add(A, B);
 elaspe=time(NULL);
 sec = elaspe - start;
 printf("Time %d",sec); //List time taken to complete add function 
} 
void add(int a[][MAX], int b[][MAX]) {
 int i, j;
 for(i=0;i<MAX;i++) {
  for(j=0; j<MAX;j++) {
     a[i][j] = a[i][j] + b[j][i]; //Adds two matrices
    }
  } 
}
```

分块后的变换循环：

```cpp
#include <stdio.h> 
#include <time.h> 
#define MAX 7000 
void add(int a[][MAX], int b[][MAX]); 
int main() { 
  #define BS 8  //Block size is selected as the loop-blocking factor. 
  int i, j; 
  int A[MAX][MAX]; 
  int B[MAX][MAX]; 
  time_t start, elapse; 
  int sec; 
//initialize array 
for(i=0;i<MAX;i++) {
  for(j=0;j<MAX;j++) {
    A[i][j]=j;
    B[i][j]=j;
  }
```

<!-- ==== PAGE 780 ==== -->

```cpp
} 
start= time(NULL);
add(A, B); 
elapse=time(NULL); 
sec = elapse - start; 
printf("Time %d",sec); //Display time taken to complete loopBlocking function 
} 
void add(int a[][MAX], int b[][MAX]) { 
  int i, j, ii, jj; 
  for(i=0;i<MAX;i+=BS) {
   for(j=0; j<MAX;j+=BS) {
     for(ii=i; ii<i+BS; ii++) {   //outer loop
       for(jj=j;jj<j+BS; jj++) {  //Array B experiences one cache miss
                                  //for every iteration of outer loop
         a[ii][jj] = a[ii][jj] + b[jj][ii]; //Add the two arrays
        }
      }
    }
  } 
}
```

### 矩阵乘法的循环交换与下标（Loop Interchange and Subscripts with Matrix Multiply）

循环交换（loop interchange）通常用于改善内存访问模式。矩阵乘法通常按典型矩阵乘法示例所示编写。

使用 B(K,J) 不是跨步为 1 的引用，因此不会被有效向量化。

如果交换循环，所有引用都会变成跨步为 1，如跨步为 1 的矩阵乘法示例所示。

典型矩阵乘法：

```cpp
void matmul_slow(float *a[], float *b[], float *c[]) {
  int N = 100;
  for (int i = 0; i < N; i++)
    for (int j = 0; j < N; j++)
      for (int k = 0; k < N; k++)
        c[i][j] = c[i][j] + a[i][k] * b[k][j]; 
}
```

跨步为 1 的矩阵乘法：

```cpp
void matmul_fast(float *a[], float *b[], float *c[]) {
  int N = 100;
  for (int i = 0; i < N; i++)
    for (int k = 0; k < N; k++)
      for (int j = 0; j < N; j++)
        c[i][j] = c[i][j] + a[i][k] * b[k][j]; 
}
```

交换并不总是可能的，因为依赖关系可能导致不同的结果。

## 显式向量编程（Explicit Vector Programming）

本节包含有关显式向量编程的信息。

<!-- ==== PAGE 781 ==== -->

### 用户强制或 SIMD 向量化（User-Mandated or SIMD Vectorization）

用户强制（user-mandated）或 SIMD 向量化补充了自动向量化，就像 OpenMP 并行化补充自动并行化一样。下图说明了这种关系。用户强制向量化作为单指令多数据（single-instruction-multiple-data，SIMD）特性实现，称为 SIMD 向量化。

注意：SIMD 向量化特性对 Intel® 微处理器和非 Intel 微处理器均可用。向量化可能会调用库例程，这可能导致在 Intel® 微处理器上的性能提升优于非 Intel 微处理器。

下图说明了在你可以用来生成利用向量硬件能力的向量代码的各种方法中，SIMD 向量化所处的位置。使用 SIMD 向量化编写的程序与使用自动向量化提示编写的程序非常相似。你可以使用 SIMD 向量化来最大限度地减少为获得向量化代码而可能需要进行代码更改的次数。

SIMD 向量化使用 #pragma omp simd 编译指令来实现循环向量化。
<!-- ==== PAGE 782 ==== -->

考虑一个 C++ 示例，其中函数 `add_floats()` 使用了过多的未知指针，导致编译器的自动运行时独立性检查优化无法生效。你可以通过 `#pragma ivdep` 自动向量化提示给出数据依赖断言，让编译器决定是否应对该循环应用自动向量化优化。或者，你现在可以通过使用 `#pragma omp simd` 来强制对该循环进行向量化。

使用 `#pragma omp simd` 与自动向量化提示之间的区别在于：使用 `#pragma omp simd` 时，如果编译器无法对循环进行向量化，会生成警告。而使用自动向量化提示时，即使你使用了 `#pragma vector always` 提示，实际的向量化仍由编译器自行决定。

`#pragma omp simd` 带有可选子句（clause），用于指导编译器如何继续进行向量化。请适当使用这些子句，以便编译器获得足够的信息来生成正确的向量代码。有关这些子句的更多信息，请参阅 `#pragma omp simd` 说明。

### 附加语义（Additional Semantics）

使用 `omp simd` 编译指令时请注意以下几点。

- 一个变量可能属于以下类别中的零个或一个：private（私有）、linear（线性）或 reduction（归约）。
- 在向量循环内，如果表达式是 private、linear、reduction 类型的变量，或者其子表达式被求值为向量值，则该表达式被求值为向量值。否则，它被求值为标量值（即把相同的值广播到所有迭代）。标量值并不一定意味着循环不变（loop invariant），尽管这是标量值最常见的用法模式。
- 不能将向量值赋给标量左值（scalar L-value）。这样做会出错。
- 不能在向量条件下对标量左值赋值。这样做会出错。
- 不支持 switch 语句。

注意：
对于某些可自动向量化的循环，你可能难以用 SIMD 编译指令来描述向量语义。一个例子是 C 语言中的 MIN/MAX 归约，因为该语言没有 MIN/MAX 运算符。

### 使用 #pragma omp declare simd 声明的限制（Restrictions on Using a #pragma omp declare simd Declaration）

向量化取决于两个主要因素：硬件和源代码的风格。使用 vector 声明时，不允许使用以下功能：

- 通过 OpenMP parallel/for/sections/task/target/teams 构造创建和汇合线程，以及显式线程 API 调用
- 锁、屏障（barrier）、原子构造（atomic construct）、临界区（critical section）
- 内联汇编代码、VM 和向量内建函数（例如 SVML intrinsics）
- 使用 setjmp、longjmp、SHE 和计算 GOTO（computed GOTO）
- 不允许异常处理（EH），所有向量函数均视为 noexcept
- switch 语句（在某些情况下可能支持并将其转换为 if 语句，但这种方式不可靠）
- exit()/abort() 调用。

在向量函数中通常允许非向量函数调用，但对这类函数的调用会逐通道（lane）串行化，因此可能性能较差。此外，对于 SIMD 使能函数，除通过其参数写入外，不允许有其他副作用。非向量函数调用可能违反此规则，因此在 SIMD 使能函数中执行此类调用时要小心。

形式参数必须为以下数据类型：

- （无）符号 8、16、32 或 64 位整数
- 32 或 64 位浮点数

<!-- ==== PAGE 783 ==== -->

- 64 或 128 位复数
- 指针（C++ 引用被视为指针数据类型）

### 另请参阅

- 函数注解与用于向量化的 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）
- SIMD 使能函数（SIMD-Enabled Functions）

## SIMD 使能函数（SIMD-Enabled Functions）

SIMD 使能函数（SIMD-enabled functions，以前称为元素函数（elemental functions））是一种表达数据并行（data parallel）算法的通用语言构造。SIMD 使能函数以常规 C/C++ 函数的形式编写，算法使用标量语法描述对单个元素的操作。该函数既可以作为常规 C/C++ 函数调用来操作单个元素，也可以在数据并行上下文中调用，以操作多个元素。

### SIMD 使能函数的工作原理（How SIMD-Enabled Functions Work）

当你编写 SIMD 使能函数时，编译器会生成你所请求的函数的短向量变体（short vector variant），该变体可以在一次调用中对多个参数执行函数的操作。通过利用 CPU 中的向量指令集架构（instruction set architecture，ISA），短向量变体执行多个操作的速度可能与常规实现执行单个操作的速度一样快。当在 SIMD 循环或另一个 SIMD 使能函数中调用 SIMD 使能函数时，编译器会用该函数可用的短向量变体中的最佳匹配来替换标量调用。

此外，当从 pragma omp 构造中调用时，编译器可以将 SIMD 使能函数的不同副本分配给不同的线程（或工作线程），使它们并发执行。这样，你的数据并行操作就在 CPU 上同时利用了多核可用的并行性和向量 ISA 可用的并行性来执行。换句话说，如果在并行循环（已向量化的自动并行循环）中调用短向量函数，你可以同时获得向量级和线程级并行性。

### 声明 SIMD 使能函数（Declare a SIMD-Enabled Function）

你需要在代码中使用以下适当的语法，编译器才能生成短向量函数：

**Linux**

使用 `__attribute__((vector (clauses)))` 声明：

```c
__attribute__((vector (clauses))) return_typesimd_enabled_function_name(parameters)
```

或者，你可以使用以下 OpenMP 编译指令，该指令需要 `[q or Q]openmp` 或 `[q or Q]openmp-simd` 编译器选项：

```c
#pragma omp declare simd clauses
```

**Windows**

vector 声明中的子句可用于通过覆盖默认值来获得更好的性能。SIMD 使能函数定义处的这些子句为该 SIMD 使能函数声明一个或多个短向量变体。一个函数上可以附加多个具有不同子句集的 vector 声明，以便为该 SIMD 使能函数声明多个可用的不同短向量变体。

子句定义如下：

| 子句 | 定义 |
| ---- | ---- |
| `processor(cpuid)` | 告诉编译器使用适合指定处理器的指令、调用方/被调用方接口和默认向量长度选择方案来生成向量变体。强烈建议使用此子句 |

<!-- ==== PAGE 784 ==== -->

| 子句 | 定义 |
| ---- | ---- |
| `processor(cpuid)`（续） | ，尤其是对于具有更宽向量寄存器支持的处理器（例如 `core_2nd_gen_avx` 及更新型号）。cpuid 取以下值之一：<br>- `core_4th_gen_avx_tsx`<br>- `core_4th_gen_avx`<br>- `core_3rd_gen_avx`<br>- `core_2nd_gen_avx`<br>- `core_aes_pclmulqdq`<br>- `core_i7_sse4_2`<br>- `atom`<br>- `core_2_duo_sse4_1`<br>- `core_2_duo_ssse3`<br>- `pentium_4_sse3`<br>- `pentium_m`<br>- `pentium_4`<br>- `haswell`<br>- `broadwell`<br>- `skylake`<br>- `skylake_avx512` |
| `vectorlength(n)` / `simdlen(n)`（用于 `omp declare simd`） | 其中 n 是向量长度，为 2 的幂，且不大于 32。simdlen 子句告诉编译器，调用点处的每次例程调用都应执行相当于 n 次标量函数执行的计算。省略时，编译器会根据例程的返回值、参数和/或 processor 子句自动选择向量长度。当从一个向量化上下文调用多个向量变体时（例如，从同一个向量循环调用两个不同的函数），建议显式使用相同的 simdlen 值以获得良好的性能。 |
| `linear(list_item[, list_item...])`，其中 list_item 为以下之一：<br>- `param[:step]`<br>- `val(param[:step])`<br>- `ref(param[:step])`<br>- `uval(param[:step])` | linear 子句告诉编译器，在串行执行中例程的每次连续调用时，param 的值都会递增 step，其中 param 是指定函数的形式参数或 C++ 关键字 this。linear 子句可用于标量（非数组且非结构化类型）、指针或 C++ 引用类型的参数。step 是编译时常量整数表达式，省略时默认为 1。<br>如果为某个特定参数指定了多个 step，则会发生编译时错误。<br>多个 linear 子句将合并为一个并集（union）。 |

<!-- ==== PAGE 785 ==== -->

| 子句 | 定义 |
| ---- | ---- |
| | 该子句每种变体的含义如下：<br>- `linear(param[:step])`：对于非 C++ 引用的参数：子句告诉编译器，在调用该例程的循环的每次迭代中，参数的值将递增 step。出于向后兼容（backward compatibility）的原因，该子句也可用于 C++ 引用，但不建议这样做。<br>- `linear(val(param[:step]))`：对于 C++ 引用的参数：子句告诉编译器，在调用该例程的循环的每次迭代中，参数所引用的值将递增 step。<br>- `linear(uval(param[:step]))`：对于 C++ 引用：含义与 `linear(val())` 相同。它与 `linear(val())` 的区别在于：如果是 `linear(val())`，则向例程的向量变体传递引用向量；而如果是 `linear(uval())`，则只传递一个引用（因此在性能方面使用 `linear(uval())` 更好）。<br>- `linear(ref(param[:step]))`：对于 C++ 引用：表示引用本身是线性的，即被引用的值（构成计算向量）按顺序排列，就像数组一样，元素之间的距离等于 step。 |
| `uniform(param [, param,]…)` | 其中 param 是指定函数的形式参数或 C++ 关键字 this。<br>uniform 子句告诉编译器，指定参数的值可以广播到所有迭代，以此作为性能优化。这通常有助于生成更有利的向量内存引用。认可 uniform 子句可能允许将广播操作提升到调用方循环之外。请仔细评估其对性能的影响。多个 uniform 子句合并为一个并集。 |

<!-- ==== PAGE 786 ==== -->

| 子句 | 定义 |
| ---- | ---- |
| `mask` / `nomask` | mask 和 nomask 子句告诉编译器仅生成例程的掩码（masked）或非掩码（unmasked）向量变体。省略时，将同时生成掩码和非掩码变体。当例程被条件调用时，使用掩码变体。 |
| `inbranch` / `notinbranch` | inbranch 和 notinbranch 子句与 `#pragma omp declare simd` 一起使用。inbranch 子句的作用与上面的 mask 子句相同，notinbranch 子句的作用与上面的 nomask 子句相同。 |

使用现有的 C/C++ 语法和相关内建函数（built-in functions）编写函数内部的代码。

### 向量函数规范的使用（Usage of Vector Function Specifications）

你可以为一个例程定义多个向量变体，每个变体反映例程的一种可能用法。遇到调用时，编译器会将向量变体与实际参数种类进行匹配，并选择最佳匹配。匹配按优先级进行。换句话说，如果实际参数是循环不变式，并且为相应的形式参数指定了 uniform 子句，则带有 uniform 子句的变体具有更高的优先级。线性规范按优先级从高到低的顺序为：`linear(uval())`、`linear()`、`linear(val())`、`linear(ref())`。请考虑以下示例循环中对同一例程的调用。

```cpp
// routine prototype
#pragma omp declare simd                           // universal but slowest definition matches 
the use in all three loops
#pragma omp declare simd linear(in1) linear(ref(in2)) uniform(mul) // matches the use in the 
first loop
#pragma omp declare simd linear(ref(in2))                            // matches the use in the 
second and the third loops
#pragma omp declare simd linear(ref(in2)) linear(mul)              // matches the use in the 
second loop
#pragma omp declare simd linear(val(in2:2))                          // matches the use in the 
third loop
extern int func(int* in1, int& in2, int mul);
int *a, *b, mul, *c;
int *ndx, nn;
...
// loop examples
   for (int i = 0; i < nn; i++) {
       c[i] = func(a + i, *(b + i), mul); // in the loop, the first parameter is changed 
linearly, 
                                          // the second reference is changed linearly too
                                          // the third parameter is not changed
   }
   for (int i = 0; i < nn; i++) {
       c[i] = func(&a[ndx[i]], b[i], i + 1); // the value of the first parameter is 
unpredictable,
                                             // the second reference is changed linearly
                                             // the third parameter is changed linearly
   }
   #pragma omp simd
   for (int i = 0; i < nn; i++) {
       int k = i * 2;  // during vectorization, private variables are transformed into arrays: k-
>k_vec[vector_length]
       c[i] = func(&a[ndx[i]], k, b[i]); // the value of the first parameter is unpredictable,
                                         // the second reference and value can be considered 
linear
```

<!-- ==== PAGE 787 ==== -->

```cpp
                                         // the third parameter has unpredictable value
                                         // (the #pragma simd linear(val(in2:2))) will be chosen 
from the two matching variants)
  }
```

### SIMD 使能函数与 C++（SIMD-Enabled Functions and C++）

在现代 C++ 中使用 SIMD 使能函数时应谨慎：C++ 对编译和执行环境有严格要求，这些要求可能与 SIMD 使能函数等语义丰富的语言扩展无法良好组合。C++ 中有三个关键方面与 SIMD 使能函数概念相互关联：异常处理（exception handling）、动态多态（dynamic polymorphism）和 C++ 类型系统。

#### SIMD 使能函数与异常处理（SIMD-Enabled Functions and Exception Handling）

目前 SIMD 上下文不支持异常：在 SIMD 循环和 SIMD 使能函数中不能抛出和/或捕获异常。因此，按 C++11 术语，所有 SIMD 使能函数都被视为 noexcept。这不仅影响函数的短向量变体，也影响其原始的标量例程。这一点在函数编译时强制执行：会检查函数是否有 throw 构造以及是否会抛出异常的函数调用。在编译 SIMD 使能函数调用时也会强制执行这一点。

#### SIMD 使能函数与动态多态（SIMD-Enabled Functions and Dynamic Polymorphism）

虚函数（virtual function）目前不支持向量规范（vector specifications）。

#### SIMD 使能函数与 C++ 类型系统（SIMD-Enabled Functions and the C++ Type System）

向量属性（vector attribute）是 C++11 意义上的属性，因此不属于 SIMD 使能函数的功能类型（functional type）的一部分。向量属性绑定到函数本身，即功能类型的一个实例。这具有以下含义：

- 以 SIMD 使能函数作为模板参数的模板实例化不会捕获向量属性，因此无法在像 `std::bind` 这样增加间接层的函数包装器模板中保留向量属性。这种间接层有时可能会被编译器优化掉，由此产生的直接调用将关联所有向量属性。
- 无法按向量属性对模板进行重载或特化。
- 无法编写功能特征（functional traits）来捕获向量属性以用于模板元编程（template metaprogramming）。

下面的示例描绘了可能出现此情况的多种场景：

```cpp
template <int f(int)>   // Function value template – captures exact function
                        // not a function type
int caller1(int x[100]) {
   int res = 0;
#pragma omp simd reduction(+:res)
   for (int i = 0; i < 100; i++) {
      res += f(x[i]);   // Exact function put here upon instantiation
   }
   return res;
}
template <typename F>  // Generic functional type template – captures 
                       // object type for functors or entire functional type 
                       // for functions. If vector attributes were part of 
                       // a functional type they might be captured and applied
                       // but currently they are not.
int caller2(F f, int x[100]) {
   int res = 0;
```

<!-- ==== PAGE 788 ==== -->

```cpp
#pragma omp simd reduction(+:res)
   for (int i = 0; i < 100; i++) {
      res += f(x[i]);  // Will call matching function f indirectly
                       // Will call matching f.operator() directly
   }
   return res;
}
template <typename RET, typename ARG>  // Type-decomposing template
                                       // captures argument and return types.
                                       // Vector attributes would be lost 
                                       // even if they were part of a 
                                       // functional type.
int caller3(RET (*f)(ARG), int x[100]) {
   int res = 0;
#pragma omp simd reduction(+:res)
   for (int i = 0; i < 100; i++) {
      res += f(x[i]);  // Will call matching function f indirectly
   }
   return res;
}
#pragma omp declare simd 
int function(int x); // SIMD-enabled function
int nv_function(int x);                 // Regular scalar function
struct functor {                        // Functor class with
#pragma omp declare simd                      // SIMD-enabled operator()
   int operator()(int x);
};
int arr[100];
int main() {
   int res;
#pragma noinline
   res = caller1<function>(arr); // This will be instantiated for 
                                 // function() and call short vector variant
#pragma noinline
   res += caller1<nv_function>(arr); // This will be separately instantiated 
                                     // for nv_function()
#pragma noinline
   res += caller2(function, arr); // This will be instantiated for
                                  // int(*)(int) type and will call scalar
                                  // function() indirectly
#pragma noinline
   res += caller2(nv_function, arr); // This will call the same
                                     // instantiation as above on nv_function
#pragma noinline
   res += caller2(functor(), arr); // This will be instantiated for
                                   // functor type and will call short vector
                                   // variant of functor::operator()
#pragma noinline
   res += caller3(function, arr); // This will be instantiated for
                                  // <int, int> types and will call scalar
                                  // function() indirectly
```

<!-- ==== PAGE 789 ==== -->

```cpp
#pragma noinline
   res += caller3(nv_function, arr); // This will call the same
                                     // instantiation as above on nv_function
   return res;
}
```

注意：如果对 caller1、caller2 和 caller3 的调用被内联，编译器就能够在所有情况下将间接调用替换为直接调用。在这种情况下，`caller2(function, arr)` 和 `caller3(function, arr)` 都会调用函数的短向量变体，这是 SIMD 循环中对 `function()` 的直接调用被匹配的短向量变体替换的通常结果。

### 在并行上下文中调用 SIMD 使能函数（Invoke a SIMD-Enabled Function with Parallel Context）

通常，调用 SIMD 使能函数时，凡是在形式参数中指定为标量参数的位置，都会提供数组。

注意：使用数组表示法（array notation）语法，以及从常规 for 循环调用 SIMD 使能函数，都会导致在每次迭代中调用短向量函数并利用向量并行性，但该调用是在串行循环中进行的，不会使用多个内核。

在常规 for 循环中使用数组表示法语法和 SIMD 使能函数，会导致在每次迭代中调用短向量函数并利用向量并行性，但该调用是在串行循环中进行的，不会使用多个内核。

### 限制（Limitations）

SIMD 使能函数内不允许使用以下语言构造：

- setjmp/longjump 调用
- 异常处理构造
- 除 atomic 和 simd 之外的任何 OpenMP 构造。更多详情请参阅 OpenMP 标准。

### 另请参阅

- 用户指定或 SIMD 向量化（User-mandated or SIMD Vectorization）
- 函数注解与用于向量化的 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）
- SIMD 使能函数指针（SIMD-Enabled Function Pointers）

## SIMD 使能函数指针（SIMD-Enabled Function Pointers）

SIMD 使能函数（以前称为元素函数）是一种表达数据并行算法的通用语言构造。SIMD 使能函数以常规 C/C++ 函数的形式编写，其中的算法使用标量语法描述对单个元素的操作。该函数既可以作为常规 C/C++ 函数调用来操作单个元素，也可以在数据并行上下文中调用，以操作多个元素。

在某些情况下，需要为 SIMD 使能函数提供指针，但如果不做特殊处理，函数的向量特性将会丢失：函数指针将指向标量函数，并且无法调用该标量函数已有的短向量变体。

为了支持对 SIMD 使能函数的向量变体进行间接调用，引入了 SIMD 使能函数指针。SIMD 使能函数指针是一种特殊的指针，与常规函数指针不兼容。它们引用一整套短向量变体以及标量函数。这种不兼容性带来了被不当滥用的风险，尤其是在 C++ 代码中。因此，向量函数指针支持默认是禁用的。

<!-- ==== PAGE 790 ==== -->

### SIMD 使能函数指针的工作原理（How SIMD-Enabled Function Pointers Work）

当你编写 SIMD 使能函数时，编译器会生成你所请求的函数的短向量变体，该变体可以在一次调用中对多个参数执行函数的操作。通过利用 CPU 中的向量指令集架构（ISA），短向量变体执行多个操作的速度可能与常规实现执行单个操作的速度一样快。当在 SIMD 循环或另一个 SIMD 使能函数中调用 SIMD 使能函数时，编译器会用该函数可用的短向量变体中的最佳匹配来替换标量调用。

间接 SIMD 使能函数调用也以类似方式处理，但可用变体集应与函数指针变量关联，而不是与目标函数关联，因为在间接调用时实际调用目标未知。这意味着，所有将由 SIMD 使能函数指针引用的 SIMD 使能函数，都应具有与为该指针声明的变体集相匹配的变体集。

### 声明 SIMD 使能函数指针变量（Declare a SIMD-Enabled Function Pointer Variable）

为了让编译器生成指向 SIMD 使能函数的指针，你需要在代码中给出指示。

**Linux**

使用 `__attribute__((vector (clauses)))` 属性，如下所示：

```c
__attribute__((vector (clauses))) return_type (*function_pointer_name) (parameters)
```

或者，你可以使用 OpenMP `#pragma omp declare simd`，该指令需要 `[q or Q]openmp` 或 `[q or Q]openmp-simd` 编译器选项。

**Windows**

使用 `__declspec(vector (clauses))` 属性，如下所示：

```c
__declspec(vector (clauses)) return_type (*function_pointer_name) (parameters)
```

这些子句在上一主题（SIMD 使能函数）中已有说明。

### 指针上向量函数属性的使用（Usage of Vector Function Attributes on Pointers）

你可以为一个 SIMD 使能函数指针关联多个向量属性，这些属性反映了通过该指针调用的目标函数可用的所有变体。这些属性通常反映函数指针在循环中的可能用法。遇到间接调用时，编译器会将函数指针上声明的向量变体与实际参数种类进行匹配，并选择最佳匹配。匹配方式与直接调用完全相同（参见上一主题：SIMD 使能函数）。请考虑以下向量函数指针声明和带间接调用的循环示例。

```cpp
// pointer declaration
#pragma omp declare simd                           // universal but slowest definition matches 
the use in all three loops
#pragma omp declare simd linear(in1) linear(ref(in2)) uniform(mul)   // matches the use in the 
first loop
#pragma omp declare simd linear(ref(in2))                            // matches the use in the 
second and the third loops
#pragma omp declare simd linear(ref(in2)) linear(mul)                // matches the use in the 
second loop
#pragma omp declare simd linear(val(in2:2))                          // matches the use in the 
third loop
int (*func)(int* in1, int& in2, int mul);
int *a, *b, mul, *c;
int *ndx, nn;
...
```

<!-- ==== PAGE 791 ==== -->

```cpp
// loop examples
   for (int i = 0; i < nn; i++) {
       c[i] = func(a + i, *(b + i), mul); // in the loop, the first parameter is changed 
linearly, 
                                          // the second reference is changed linearly too
                                          // the third parameter is not changed
   }
   for (int i = 0; i < nn; i++) {
       c[i] = func(&a[ndx[i]], b[i], i + 1); // the value of the first parameter is 
unpredictable,
                                             // the second reference is changed linearly
                                             // the third parameter is changed linearly
   }
   #pragma omp simd
   for (int i = 0; i < nn; i++) {
       int k = i * 2;  // during vectorization, private variables are transformed into arrays: k-
>k_vec[vector_length]
       c[i] = func(&a[ndx[i]], k, b[i]); // the value of the first parameter is unpredictable,
                                         // the second reference and value can be considered 
linear
                                         // the third parameter has unpredictable value
                                         // (the __declspec(vector(linear(val(in2:2)))) will be 
chosen from the two matching variants)
   }
```

在调用中使用之前，函数指针应被赋值为函数的地址或另一个函数指针。与函数指针一样，向量函数指针在赋值和初始化时也应兼容。兼容性规则如下所述。

### 向量函数指针兼容性（Vector Function Pointer Compatibility）

指针赋值兼容性定义如下：

1. 如果 SIMD 使能函数指针被赋值为函数的地址，则该函数应按常规 C/C++ 的意义与指针兼容，应为 SIMD 使能函数，并且为该函数声明的向量变体集应为为该指针声明的变体集的超集。这包括初始化以及将 SIMD 使能函数的地址作为参数传递。
2. 如果 SIMD 使能函数指针被赋值为另一个函数指针，则源指针应按一般 C/C++ 的意义与目标函数指针兼容，应为 SIMD 使能函数指针，并且为源指针声明的向量变体集应与为目标指针声明的变体集完全相同。这包括初始化以及将 SIMD 使能函数指针作为参数传递。
3. 如果常规（非 SIMD 使能）函数指针被赋值为 SIMD 使能函数的地址，则赋值的是标量函数的地址。不能通过该指针调用向量变体，也不能像规则 2 中讨论的那样，将该指针重新解释为 SIMD 使能函数指针或转换为 SIMD 使能函数指针。
4. 如果常规（非 SIMD 使能）函数指针被赋值为在 C/C++ 意义上匹配的 SIMD 使能函数指针，则会通过提取标量函数的地址来执行赋值右侧（RHS）的隐式动态转换，并赋值该地址。不能通过这些指针调用向量变体，也不能像规则 2 中讨论的那样，将该指针重新解释为 SIMD 使能函数指针或转换为 SIMD 使能函数指针。

<!-- ==== PAGE 792 ==== -->

注意：
SIMD 使能函数指针与常规函数指针是二进制不兼容的，处理方式也不同。混用它们可能会导致严重的不可预测结果。编译器会在 C/C++ 语言标准允许的范围内尽力检查兼容性，但在某些情况下它无法检查，例如将函数指针传递给未声明的函数或作为可变参数（variable argument）时。最好避免在这些上下文中使用 SIMD 使能函数指针。有关 C++ 类型系统的其他复杂情况，请参见下面的「SIMD 使能函数指针与 C++ 类型系统」一节。

SIMD 使能函数指针可以按上述规则 4 中描述的方式通过转换赋给标量函数指针，但 SIMD 使能函数指针不能指向标量函数指针。

```cpp
// pointer declarations
#pragma omp declare simd
int (*ptr1)(int*, int);
#pragma omp declare simd
int (*ptr1a)(int*, int);
#pragma omp declare simd
#pragma omp declare simd linear(a)
typedef int (*fptr_t2)(int* a, int b);
typedef int (*fptr_t3)(int*, int);
fptr_t2 ptr2, ptr2a;
fptr_t3 ptr3;
// function declarations
#pragma omp declare simd
int func1(int* x, int b);
#pragma omp declare simd
#pragma omp declare simd linear(x)
int func2(int* x, int b);
#pragma omp declare simd
#pragma omp declare simd linear(x)
int func3(float* x, int b);
//--------------------------------------
  // allowed assignments
  ptr1 = func1;  // same prototype and vector spec
  ptr2 = func2;  // same prototype and vector spec
  ptr1a = ptr1;  // same prototype and vector spec
  ptr1a = func2; // same prototype vector spec on function includes all vector spec on pointer
  ptr3 = func1; // scalar pointer with same prototype - use scalar func1
  ptr3 = func2; // scalar pointer with same prototype - use scalar func2
  ptr3 = ptr1;  // scalar pointer with same prototype - implicit conversion from vector to 
scalar pointer
  ptr3 = ptr2;  // scalar pointer with same prototype - implicit conversion from vector to 
scalar pointer
  // disallowed assignments
  ptr2 = func1; // vector spec on function does not have all specs on pointer
  ptr2 = func3; // prototype mismatch although vector spec matched
  ptr1 = func3; // prototype mismatch although vector spec matched
```

<!-- ==== PAGE 793 ==== -->

```cpp
  ptr3 = func3; // prototype mismatch
  ptr1 = ptr2;  // pointers should have the same vector spec
  ptr2 = ptr3;  // pointers should have the same vector spec
```

### 调用序列（Call Sequence）

与将控制转移给目标函数的常规函数调用不同，间接调用的调用目标取决于函数指针的动态内容。在循环中，向量化循环的不同迭代或执行调用的 SIMD 使能函数的不同通道上，调用目标可能不同。向量化后，这种间接调用可能涉及在单个 SIMD 块内对多个不同目标的多次调用。其工作方式如下：

1. 如果向量函数指针是 uniform 的（请参阅 OpenMP 规范），或者编译器可以确定它是 uniform 的，则不需要多次调用。编译器会对通过该指针可访问的匹配向量变体执行一次间接调用。
2. 如果向量函数指针在编译时无法确定是 uniform 的，SIMD 块中该指针的所有值仍可能相同。这会在运行时检查，并调用对匹配向量变体的一次间接调用。
3. 否则，共享相同函数指针值（调用目标）的通道会被掩码选入（masked-in），并在循环中为每个唯一的调用目标调用与匹配变体相对应的掩码向量变体。如果匹配的向量变体未提供掩码变体，且编译器无法证明函数指针是 uniform 的，则该匹配将被拒绝，编译器可能会将调用串行化，换句话说，生成多个标量调用。

```cpp
// pointer typedefs
#pragma omp declare simd
typedef int (*fptr_t1)(int*, int);
// function declarations
#pragma omp declare simd
int func1(int* x, int b);
// uses of vector function pointers
fptr_t1 *fptr_array;   // array of vector function pointers
void foo(int N, int *x, int y){
  fptr_t1 ptr1 = func1;
#pragma omp simd
  for (int i = 0; i < N; i++) {
    ptr1(x+i, y);  // ptr1 is uniform by OpenMP rule.
    fptr_t1 ptr1a = ptr1;
    ptr1a(x+i, y); // compiler can prove ptr1a is uniform.
    fptr_t1 ptr1b = fptr_array[i];
    ptr1b(x+i,y);  // ptr1b may or may not be uniform.
  }
}
```

### SIMD 使能函数指针与 C++ 类型系统（SIMD-Enabled Function Pointers and the C++ Type System）

在现代 C++ 中使用 SIMD 使能函数指针时请谨慎：C++ 对编译和执行环境有严格要求，这些要求可能与 SIMD 使能函数指针等语义丰富的语言扩展无法良好组合。SIMD 使能函数指针上的向量规范是 C++11 意义上的属性，因此它们不属于指针类型的一部分，即使它们使该指针与同一类型但没有该属性的另一个指针在二进制上不兼容。向量规范不绑定到指针类型，而是绑定到变量或函数参数（即指针类型的实例）本身。对于给定的函数指针，无论是否带有 SIMD 使能函数指针装饰，指针的类型都是相同的。这具有以下重要含义：

<!-- ==== PAGE 794 ==== -->

- 放在函数参数上的向量属性不会反映在 C++ 名称修饰（name mangling）中，因此仅在功能指针参数的向量属性上存在差异（或没有差异）的函数将具有相同的名称，并且会被 C++ 链接器同等对待。这可能导致将向量性（vectorness）不正确的参数（带或不带向量属性）传入函数。在某些情况下，编译器无法检测到这种情况，因此强烈建议为以 SIMD 使能函数指针为参数的函数使用不同的命名。
- 对函数指针的错误解释极其危险，因为它可能导致执行不需要的代码或非代码。为识别这些情况，如果向量函数指针被用作 C++ 函数参数，编译器会发出以下警告：Warning #3757: this use of a vector function type is not fully supported.（警告 #3757：对向量函数类型的这种使用未得到完全支持。）如果你确信不可能存在歧义——例如，接受向量函数指针的函数具有不同的名称，并且在所有使用之前已完全声明——你可以忽略此警告。否则，请确保不存在歧义。
- 以 SIMD 使能指针类型作为模板参数的模板实例化不会捕获向量属性。该模板将按匹配非 SIMD 使能指针类型的参数实例化。绑定到模板参数类型的所有变量、类成员和函数参数都将成为常规函数指针。将此类模板与 SIMD 使能函数指针一起用作模板函数参数、模板类方法参数或模板类成员赋值的 RHS，将导致动态转换为非 SIMD 使能函数指针并丢失向量性。
- 无法按功能指针的向量属性对模板进行重载或实现模板特化。
- 无法编写功能特征来捕获向量属性以用于模板元编程。

```cpp
// pointer typedefs and pointer declarations
typedef int
(*fptr_t)(int*, int);
#pragma omp declare simd
typedef int (*fptr_t1)(int*, int);
#pragma omp declare simd
#pragma omp declare simd linear(x)
typedef int (*fptr_t2)(int* a, int b);
fptr_t ptr
fptr_t1 ptr1
fptr_t2 ptr2
// function prototype that only differs in SIMD-enabled function decoration
// All these will have identical mangled names.
void foo(fptr_t);
void foo(fptr_t1);
void foo(fptr_t2);
// template instantiation
template <typename T>
void bar(T);
…
  bar(fptr);          // bar<fptr_t>
  bar(fptr1);         // bar<fptr_t>
  bar(fptr2);         // bar<fptr_t>
```

<!-- ==== PAGE 795 ==== -->

### 在并行上下文中间接调用 SIMD 使能函数（Indirect Invocation of a SIMD-Enabled Function with Parallel Context）

通常，直接或间接调用 SIMD 使能函数时，凡是在形式参数中指定为标量参数的位置，都会提供数组。

以下调用将通过让编译器发出特殊的向量指令来提供指令级并行性。

```cpp
#pragma omp declare simd
float (**vf_ptr)(float, float);
//operates on the whole extent of the arrays a, b, c
a[:] = vf_ptr[:] (b[:],c[:]);    
// use the full array notation construct to also specify n 
// as an extend and s as a stride
a[0:n:s] = vf_ptr[0:n:s] (b[0:n:s],c[0:n:s]); 
```

注意：使用数组表示法语法，以及从常规 for 循环调用 SIMD 使能函数，都会导致在每次迭代中调用短向量变体并利用向量并行性，但该调用是在串行循环中进行的，不会利用多个内核。

### 另请参阅

- 用户指定或 SIMD 向量化（User-mandated or SIMD Vectorization）
- 函数注解与用于向量化的 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）
- SIMD 使能函数（SIMD-Enabled functions）

## 函数注解与用于向量化的 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）

某些 C++ 语言特性可为代码向量化提供帮助。

注意：
SIMD 向量化功能同时适用于 Intel® 微处理器和非 Intel 微处理器。向量化可能会调用库例程，与在非 Intel 微处理器上相比，在 Intel® 微处理器上可能获得额外的性能提升。

`__declspec(align(n))` 声明让你能够克服硬件对齐限制。自动向量化提示解决由词法作用域、数据依赖和歧义消解引起的风格问题。SIMD 特性的编译指令让你能够强制对循环进行向量化。

你可以使用 `__declspec(vector)`/`__attribute__(vector)` 和 `__declspec(vector[clauses])`/`__attribute__(vector(clauses))` 声明来对用户定义的函数和循环进行向量化。对于 SIMD 用法，向量函数是从正在被向量化的循环中调用的。

你可以使用 `__declspec(vector_variant(clauses))` 和 `__attribute__(vector_variant(clauses))` 声明为函数提供用户定义的向量实现。

C/C++ 的数组表示法（Array Notations）映射操作扩展可定义为提供通用的数据并行语义，此时你不必表达实现策略。无论问题规模如何，你都可以编写相同的操作。实现通过组合 SIMD、循环和任务化（tasking）来使用该构造实现操作。借助这些语义，你可以选择更精细的编程方式，并在两个层面上表达一维操作。你可以同时使用任务构造和数组操作来强制实现偏好的并行执行和向量执行。

vector 声明的使用模型会为函数的 vectorlength 生成一小段数组代码并利用 SIMD 并行性。任务并行性的实现是在调用点完成的。

下表总结了有助于对代码进行向量化的语言特性：

<!-- ==== PAGE 796 ==== -->

| 语言特性 | 说明 |
| ---- | ---- |
| `__declspec(align(n))` | 指示编译器将变量对齐到 n 字节边界。变量的地址为 address mod n=0。 |
| `__declspec(align(n,off))` | 指示编译器将变量对齐到 n 字节边界，并在每个 n 字节边界内偏移 off。变量的地址为 address mod n=off。 |
| `__declspec(vector)`（Windows）<br>`__attribute__(vector)`（Linux） | 与调用点的映射（map）操作结合，提供数据并行语义。当在并行上下文中调用 vector 声明的多个实例时，它们之间的执行顺序是不确定的（不按顺序排列）。 |
| `__declspec(vector[clauses])`（Windows）<br>`__attribute__(vector(clauses))`（Linux） | 与调用点的映射操作结合，提供具有以下子句值的数据并行语义：<br>- linear 子句：`linear(param1:step1 [, param2:step2]…)`<br>- mask 子句：`[no]mask`<br>- processor 子句：`processor(cpuid)`<br>- uniform 子句：`uniform(param [, param,]…)`<br>- 向量长度子句：`vectorlength(n)`<br>当在并行上下文中调用 vector 声明的多个实例时，它们之间的执行顺序是不确定的。 |
| `__declspec(vector_variant(clauses))`（Windows）<br>`__attribute__(vector_variant(clauses))`（Linux） | 提供对用户定义的函数和循环进行向量化的能力。子句如下：<br>- implements 子句（必需）：`implements(function declarator) [, simd-clauses])`<br>- simd-clauses（可选）：vector 属性允许的一个或多个子句 |
| `__builtin_assume_aligned (a,n)` | 指示编译器假定数组 a 按 n 字节边界对齐；用于编译器无法获得对齐信息的情况。 |
| `__builtin_assume (cond)` | 指示编译器假定关键字出现处所表示的条件为真。这通常用于传递编译器可以利用的特性以生成更高效的代码，例如对齐信息。 |

下表总结了有助于对代码进行向量化的自动向量化提示：

| 提示 | 说明 |
| ---- | ---- |
| `#pragma ivdep` | 指示编译器忽略假定的向量依赖。 |
| `#pragma vector {aligned\|unaligned\|always\|temporal\|nontemporal}` | 指定如何对循环进行向量化，并指示应忽略效率启发式规则。 |

<!-- ==== PAGE 797 ==== -->

| 提示 | 说明 |
| ---- | ---- |
| | 将 assert 关键字与 `vector {always}` 编译指令一起使用，如果编译器效率启发式规则表明循环无法向量化，则生成错误级别的断言消息。 |
| | 使用 `#pragma ivdep!` 忽略假定的依赖。 |
| `#pragma novector` | 指定该循环绝不应被向量化。 |

注意：
某些编译指令在 Intel® 微处理器和非 Intel 微处理器上都可用，但在 Intel® 微处理器上可能会执行比非 Intel 微处理器上更多的额外优化。

下表总结了有助于对代码进行向量化的用户指定编译指令：

| 用户指定编译指令 | 说明 |
| ---- | ---- |
| `#pragma omp simd` | 将循环转换为将使用 SIMD 指令并发执行的循环。 |

### 另请参阅

- `__declspec(align)` 声明
- ivdep pragma
- vector pragma
- SIMD 使能函数
- 用户指定或 SIMD 向量化

## 显式 SIMD SYCL 扩展（Explicit SIMD SYCL Extension）

oneAPI 提供了显式 SIMD SYCL 扩展（Explicit SIMD SYCL extension，ESIMD），用于更底层的 Intel GPU 编程。

ESIMD 提供类似 Intel GPU 指令集架构（ISA）的 API，但它使你能够编写显式向量化的设备代码。这种显式使能让你对生成的代码有更多控制，并让你可以更少依赖编译器优化。

规范、小型 API 演示和可运行的代码示例均可在 GitHub 上获取。

注意：该扩展的某些部分正在积极开发中，`sycl::ext::intel::experimental::esimd` 包中的 API 可能会有变化。

ESIMD 内核（kernel）和函数始终要求子组（subgroup）大小为 1，这意味着编译器不会在子组内的 work item 之间提供向量化。相反，你必须在代码中显式表达向量化。下面是一个将两个数组的元素相加并将结果写入第三个数组的示例：

```cpp
float *A = malloc_shared<float>(Size, q);
float *B = malloc_shared<float>(Size, q);
float *C = malloc_shared<float>(Size, q);
for (unsigned i = 0; i != Size; i++) {
  A[i] = B[i] = i;
}
```

<!-- ==== PAGE 798 ==== -->

```cpp
q.parallel_for(Size / VL, [=](id<1> i)[[intel::sycl_explicit_simd]] {    
   auto offset = i * VL;
   // pointer arithmetic, so offset is in elements:
   simd<float, VL> va(A + offset);
   simd<float, VL> vb(B + offset);
   simd<float, VL> vc = va + vb;
   vc.copy_to(C + offset);
}).wait_and_throw();
```

在上面的示例中，传递给 parallel_for 的 lambda 函数标有一个特殊属性：`[[intel::sycl_explicit_simd]]`。该属性告诉编译器该内核基于 ESIMD，并且可以在其中使用 ESIMD API。这里使用了 simd 对象和 copy_to 函数。它们仅在 ESIMD 扩展中可用。

可在 GitHub 上找到完全可运行的代码示例。

### 编译并运行 ESIMD 代码（Compile and Run ESIMD Code）

使用 ESIMD 扩展的代码可以使用与标准 SYCL 相同的命令进行编译和运行：

使用开源 oneAPI DPC++ Compiler 编译：

```sh
clang++ -fsycl vadd_usm.cpp
```

使用 Intel® oneAPI 工具包编译：

```sh
icpx -fsycl vadd_usm.cpp
```

通过 oneAPI Level Zero（Level Zero）后端在 Intel 特定 GPU 设备上运行：

```sh
ONEAPI_DEVICE_SELECTOR=level_zero:gpu ./a.out
```

生成的可执行文件（`./a.out`）只能在 Intel GPU 硬件上运行，例如 Intel® UHD Graphics 600 或更高版本。SYCL 运行时（runtime）会自动识别 ESIMD 内核并分派其执行，因此无需额外设置。支持 Linux 和 Windows 平台，包括 OpenCL™ 和 Level Zero 后端。

常规 SYCL 内核和 ESIMD 内核可以共存于同一个翻译单元（translation unit）和应用程序中。

### SYCL 与 ESIMD 互操作性（SYCL and ESIMD Interoperability）

SYCL 内核可以使用特殊的 invoke_simd API 调用 ESIMD 函数。详细信息可在 invoke_simd API 规范中获取。示例和测试用例也可获取。

```cpp
#include <sycl/ext/intel/esimd.hpp>
#include <sycl/ext/oneapi/experimental/invoke_simd.hpp>
#include <sycl/sycl.hpp>
constexpr int N = 8;
namespace seoe = sycl::ext::oneapi::experimental::simd;
namespace esimd = sycl::ext::intel::simd;
// ESIMD function
[[intel::device_indirectly_callable]] SYCL_EXTERNAL seoe::simd<float, N> __regcall 
esimd_scale(seoe::simd<float, N> x, float n) SYCL_ESIMD_FUNCTION {
  return esimd::simd<float, N>(x) * n;
}
...
auto ndr = nd_range<1>{range<1>{global_size}, range<1>{N * num_sub_groups}};
q.parallel_for(ndr, sycl::nd_item<1> it) [[sycl::reqd_sub_group_size(N)]] {
```
