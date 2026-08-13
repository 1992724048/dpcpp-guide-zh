<!-- ==== PAGE 595 ==== -->

编译指令（Pragmas）

```cpp
   std::cout << "__INTEL_LLVM_COMPILER: " << __INTEL_LLVM_COMPILER << std::endl;
   std::cout << "__VERSION__: " << __VERSION__ << std::endl;
#endif
```

使用 Intel® oneAPI Toolkit Gold 版本（附带 Intel DPC++ Compiler 2021.1.2 补丁版本）的示例输出：

Linux

```
SYCL_LANGUAGE_VERSION: 202001
__INTEL_LLVM_COMPILER: 202110
__VERSION__: Intel(R) Clang Based C++, gcc 4.2.1 mode
```

Windows

```
SYCL_LANGUAGE_VERSION: 202001
__INTEL_LLVM_COMPILER: 202110
__VERSION__: Intel(R) Clang Based C++, clang 12.0.0
```

## Intel® C++ 编译器的预定义宏

以下示例使用 `#if !defined(SYCL_LANGUAGE_VERSION) && defined (__INTEL_LLVM_COMPILER)` 定义一个专用于 Intel® C++ 编译器的代码块：

```cpp
#if !defined(SYCL_LANGUAGE_VERSION) && defined (__INTEL_LLVM_COMPILER)
   // code specific for Intel C++ Compiler below
   // ... ...
   // example only
   std::cout << "__INTEL_LLVM_COMPILER: " << __INTEL_LLVM_COMPILER << std::endl;
   std::cout << "__VERSION__: " << __VERSION__ << std::endl;
#endif
```

使用 Intel® oneAPI Toolkit Gold 版本（附带 Intel C++ Compiler 2021.1.2 补丁版本）的示例输出：

Linux

```
__INTEL_LLVM_COMPILER: 202110
__VERSION__: Intel(R) Clang Based C++, gcc 4.2.1 mode
```

Windows

```
__INTEL_LLVM_COMPILER: 202110
__VERSION__: Intel(R) Clang Based C++, clang 12.0.0
```

# 编译指令（Pragmas）

编译指令（pragma）是向编译器提供特定情况下使用指示的指令。例如，您可以使用 `novector` 编译指令指定循环绝不应被向量化。`#pragma` 关键字是 C++ 语言的标准部分，但各个 pragma 因机器或操作系统而异，并因编译器而异。

某些编译指令提供与编译器选项相同的功能。编译指令会覆盖由编译器选项指定的行为。

<!-- ==== PAGE 596 ==== -->

某些编译指令同时适用于 Intel® 和非 Intel 微处理器，但它们在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。请参阅各个编译指令名称下的详细说明。

Intel® oneAPI DPC++/C++ 编译器编译指令的详细信息在以下主题中说明：

- **Intel 专用编译指令** — 关于 Intel 为配合 Intel oneAPI DPC++/C++ 编译器而开发或修改的编译指令的信息
- **受支持的 OpenMP 编译指令** — 关于受支持的 OpenMP* 编译指令的信息
- **与其他编译器兼容的编译指令** — 关于外部来源开发的、Intel oneAPI DPC++/C++ 编译器出于兼容性原因而支持的编译指令的信息

## 使用编译指令（Use Pragmas）

使用以下语法将编译指令输入 C++ 源代码：

```cpp
#pragma <pragma name>
```

## Intel 专用编译指令参考（Intel-Specific Pragma Reference）

对 Intel® oneAPI DPC++/C++ 编译器专用的编译指令列于下表。

除另有说明外，大多数 Intel 专用编译指令仅支持主机（host）代码。

某些编译指令同时适用于 Intel® 微处理器和非 Intel 微处理器，但在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。

| 编译指令 | 说明 |
| --- | --- |
| `block_loop`/`noblock_loop` | 为紧随其后的嵌套循环启用或禁用循环分块（loop blocking）。`block_loop` 为嵌套循环启用循环分块。`noblock_loop` 为嵌套循环禁用循环分块。 |
| `distribute_point` | 指示编译器优先在指定位置进行循环分布（loop distribution）。 |
| `inline`/`noinline`/`forceinline` | 指定语句中所有调用的内联。还介绍了 `forceinline` 和 `noinline` 编译指令。 |
| `ivdep` | 指示编译器忽略假定的向量依赖。 |
| `loop_count` | 指定 for 循环的迭代次数。 |
| `nofusion` | 阻止循环与相邻循环融合（fusing）。 |
| `novector` | 指定某个特定循环绝不应被向量化。 |
| `omp target variant dispatch` | 如果指定设备可用，则条件调用过程卸载变体（offload variant）；否则在主机上执行该过程。注意：此编译指令已弃用，编译器已移除对其的支持。`omp dispatch` 是建议的替代指令；有关更多信息，请参阅受支持的 OpenMP* 编译指令。 |
| `ompx prefetch data` | 发出预取（prefetch）请求，以预加载指定数组段（array sections）中的数据。 |
| `prefetch`/`noprefetch` | 邀请编译器发出或禁用从内存预取数据的请求。此编译指令仅适用于 Intel® Advanced Vector Extensions 512（Intel® AVX-512）。 |
| `unroll`/`nounroll` | 告诉编译器展开（unroll）或不展开循环。 |
| `unroll_and_jam`/`nounroll_and_jam` | 启用或禁用循环展开与合并（unrolling and jamming）。这些编译指令只能应用于迭代式 for 循环。 |
| `vector` | 告诉编译器应根据参数关键字对循环进行向量化。 |

<!-- ==== PAGE 597 ==== -->

## block_loop/noblock_loop

为紧随其后的嵌套循环启用或禁用循环分块。`block_loop` 为嵌套循环启用循环分块。`noblock_loop` 为嵌套循环禁用循环分块。

### 语法

```cpp
#pragma block_loop [clause[,clause]...]
#pragma noblock_loop
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `clause` | 可以是以下任一形式：`factor (expr)`：`expr` 是表示指定循环分块因子（blocking factor）的正标量整数常量表达式。此子句可选。如果未提供 `factor` 子句，则分块因子将根据处理器类型和内存访问模式确定，并应用于 pragma 之后嵌套循环中的指定层级。一个 `block_loop` 编译指令中最多只能出现一个 `factor` 子句。`level (level_expr[, level_expr]...)`：`level_expr` 的形式为 `const1` 或 `const1:const2`，其中 `const1` 是表示第 m 层循环的正整数常量 m<= 8，紧随其后的循环为第 1 层。`const2` 是表示第 n 层循环的正整数常量 n<= 8，其中 n > m。`const1:const2` 表示从第 const1 层到第 const2 层的嵌套循环。 |

子句可以按任意顺序指定。如果不指定任何子句，编译器将选择最佳分块因子应用于紧随其后的嵌套循环的所有层级。

### 说明

`block_loop` 编译指令让您可以对嵌套循环内的特定循环的优化施加更大的控制。

通过一种称为循环分块（loop blocking）的技术，`block_loop` 编译指令将大型计数循环拆分为较小的迭代组。执行这些较小的组可以提高缓存空间的使用效率并增强性能。

<!-- ==== PAGE 598 ==== -->

如果没有 level 和 factor 子句，分块因子将根据处理器类型和内存访问模式确定，并应用于此编译指令之后的嵌套循环中的所有层级。

您可以使用 `noblock_loop` 编译指令，通过禁用嵌套循环的循环分块来调优性能。

在处理 `block_loop` 编译指令期间，循环携带依赖（loop-carried dependence）将被忽略。

`block_loop` 编译指令仅在主机（host）代码中受支持。

```cpp
#pragma  block_loop factor(256) level(1)    /* applies blocking factor 256 to               */
#pragma  block_loop factor(512) level(2)    /* the top level loop in the following          
                                               nested loop and blocking factor 512 to       
                                               the 2nd level (1st nested) loop              */
#pragma  block_loop factor(256) level(2) 
#pragma  block_loop factor(512) level(1)     /* levels can be specified in any order        */
#pragma  block_loop factor(256) level(1:2)   /* adjacent loops can be specified as a range  */
#pragma  block_loop factor(256)              /* the blocking factor applies to all levels   
                                                of loop nest                                */
#pragma  block_loop               /* the blocking factor will be determined based on 
                                     processor type and memory access patterns and will 
                                     be applied to all the levels in the nested loop 
                                     following the directive                                */
#pragma  noblock_loop             /* None of the levels in the nested loop following this 
                                     directive will have a blocking factor applied          */
```
 
考虑以下示例：

```cpp
#pragma block_loop factor(256) level(1:2)
for (j = 1 ; j<n ; j++){ 
  f  = 0 ; 
  for (i =1 ;i<n  i++){
    f  =  f +   a[i]  *  b  [i] ;
  }
  c [j]  = c[j]  + f ; 
}
```

上述代码经过循环分块后产生以下结果：

```cpp
for ( jj=1 ; jj<n/256+1 ; jj+){
  for ( ii = 1 ; ii<n/256+1 ;ii++){ 
    for ( j = (jj-1)*256+1 ;  min(jj*256, n) ;j++){ 
      f = 0 ; 
      for ( i = (ii-1)*256+1 ;i<min(ii*256,n) ;i++){
        f = f + a[i] * b [i]; 
      } 
      c[j]  = c[j] + f ; 
    } 
  } 
}
```

<!-- ==== PAGE 599 ==== -->

## distribute_point

指示编译器优先在指定位置进行循环分布。

### 语法

```cpp
#pragma distribute_point
```

### 参数

无

### 说明

`distribute_point` 编译指令用于建议编译器将大循环拆分为较小的循环；在由于寄存器使用过多而导致向量化等优化无法进行的情况下，这尤其有用。

以下规则适用于此编译指令：

- 当编译指令放置在循环内部时，编译器会在该点分布循环。所有循环携带依赖均被忽略。
- 当位于循环内部时，编译指令不能放置在 if 语句内。
- 当编译指令放置在循环外部时，编译器根据内部启发式算法分布循环。编译器确定分布循环的位置并观察数据依赖。如果编译指令放置在循环内部，编译器支持该编译指令的多个实例。

`distribute_point` 编译指令仅在主机（host）代码中受支持。

### 示例

在循环外部使用 `distribute_point` 编译指令：

```c
#define NUM 1024 
void loop_distribution_pragma1(
       double a[NUM], double b[NUM], double c[NUM],
       double x[NUM], double y[NUM], double z[NUM] ) {
  int i;
  // Before distribution or splitting the loop
  #pragma distribute_point
  for (i=0; i< NUM; i++) {
    a[i] = a[i] + i;
    b[i] = b[i] + i;
    c[i] = c[i] + i;
    x[i] = x[i] + i;
    y[i] = y[i] + i;
    z[i] = z[i] + i;
  } 
}
```

在循环内部使用 `distribute_point` 编译指令：

```c
#define NUM 1024 
void loop_distribution_pragma2(
       double a[NUM], double b[NUM], double c[NUM],
       double x[NUM], double y[NUM], double z[NUM] ) {
  int i;
  // After distribution or splitting the loop.
  for (i=0; i< NUM; i++) {
    a[i] = a[i] +i;
    b[i] = b[i] +i;
    c[i] = c[i] +i;
    #pragma distribute_point
    x[i] = x[i] +i;
    y[i] = y[i] +i;
    z[i] = z[i] +i;
  } 
}
```

<!-- ==== PAGE 600 ==== -->

在循环内部和外部同时使用 `distribute_point` 编译指令：
```c
void dist1(int a[], int b[], int c[], int d[]) {
  #pragma distribute_point 
    // Compiler will automatically decide where to 
    // distribute. Data dependency is observed.
  for (int i=1; i<1000; i++) {
    b[i] = a[i] + 1;
    c[i] = a[i] + b[i];
    d[i] = c[i] + 1;
  } 
}
 
void dist2(int a[], int b[], int c[], int d[]) {
  for (int i=1; i<1000; i++) {
    b[i] = a[i] + 1;
    #pragma distribute_point 
      // Distribution will start here, 
      // ignoring all loop-carried dependency.
      c[i] = a[i] + b[i];
      d[i] = c[i] + 1;
  } 
}
```

## inline、noinline、forceinline

指定语句中所有调用的内联。还介绍了 `forceinline` 和 `noinline` 编译指令。

### 语法

```cpp
#pragma inline [recursive]
#pragma forceinline [recursive]
#pragma noinline
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `recursive` | 表示该编译指令适用于这些调用所调用的所有调用，沿调用链递归向下。 |

### 说明

`inline`、`forceinline` 和 `noinline` 是语句特定的内联编译指令。每个编译指令都可以放在 C/C++ 语句之前，然后应用于语句中的所有调用以及嵌套在该语句中的语句中的所有调用。

`forceinline` 编译指令表示只要编译器有能力，就应内联相关调用。

<!-- ==== PAGE 601 ==== -->

`inline` 编译指令是向编译器发出的提示，表示用户希望内联相关调用，但如果编译器的启发式算法确定内联过于激进，可能过度减慢源代码的编译速度、生成过大的可执行文件或降低性能，则期望编译器不进行内联。

`noinline` 编译指令表示不应内联相关调用。

这些语句特定的编译指令优先于相应的函数特定编译指令。

`inline`、`forceinline` 和 `noinline` 编译指令仅在主机（host）代码中受支持。

### 示例

使用 `forceinline recursive` 编译指令：

```c
#include <stdio.h> 
static void fun(float a[100][100], float b[100][100]) {
  inti , j;
  for (i = 0; i < 100; i++) {
    for (j = 0; j < 100; j++) {
      a[i][j] = 2 * i;
      b[i][j] = 4 * j;
    }
  } 
} 
static void sun(float a[100][100], float b[100][100]) {
  int i, j;
  for (i = 0; i < 100; i++) {
    for (j = 0; j < 100; j++) {
      a[i][j] = 2 * i;
      b[i][j] = 4 * j;
    }
    fun(a, b);
  } 
} 
static float a[100][100]; 
static float b[100][100]; 
extern int main() {
  int i, j;
  for (i = 0; i < 100; i++) {
    for (j = 0; j < 100; j++) {
      a[i][j] = i + j;
      b[i][j] = i - j;
    }
  }
  for (i = 0; i < 99; i++) {
    fun(a, b); 
#pragma forceinline recursive
    for (j = 0; j < 99; j++) {
      sun(a, b);
    }
  }
  fprintf(stderr, "%d %d\n", a[99][9], b[99][99]); 
}
```

<!-- ==== PAGE 602 ==== -->

`forceinline recursive` 编译指令既适用于调用 `sun(a,b)`，也适用于 `sun(a,b)` 内部调用的调用 `fun(a,b)`。

## ivdep

指示编译器忽略假定的向量依赖。

### 语法

```cpp
#pragma ivdep
```

### 参数

无

### 说明

`ivdep` 编译指令指示编译器忽略假定的向量依赖。为了确保代码正确，编译器将假定依赖视为已证实依赖，这会阻止向量化。此编译指令覆盖该决定。仅当您知道假定循环依赖可以安全忽略时，才使用此编译指令。

`ivdep` 编译指令仅在主机（host）代码中受支持。

除了 `ivdep` 编译指令之外，`vector` 编译指令也可用于覆盖向量化器的效率启发式算法。

注意：阻止向量化的已证实依赖不会被忽略，只有假定依赖会被忽略。

### 示例

此示例中的循环在没有 `ivdep` 编译指令的情况下不会向量化，因为 k 的值未知；如果 k < 0，向量化将是非法的：

```cpp
void ignore_vec_dep(int *a, int k, int c, int m) {
#pragma ivdep
for (int i = 0; i < m; i++)
  a[i] = a[i + k] * c; 
}
```

该编译指令仅绑定当前函数中包含的 for 循环。这包括当前函数调用的子函数中包含的 for 循环：

```cpp
#pragma ivdep 
for (i=1; i<n; i++) {
  e[ix[2][i]] = e[ix[2][i]]+1.0;
  e[ix[3][i]] = e[ix[3][i]]+2.0; 
}
```

另请参阅

- 用于向量化的函数注解与 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）
- `novector` 编译指令
- `vector` 编译指令

<!-- ==== PAGE 603 ==== -->

## loop_count

指定 for 循环的迭代次数。

### 语法

```cpp
#pragma loop_count(n)
#pragma loop_count=n
```

或

```cpp
#pragma loop_count(n1[, n2]...)
#pragma loop_count=n1[, n2]...
```

或

```cpp
#pragma loop_count min(n),max(n),avg(n)
#pragma loop_count min=n, max=n, avg=n
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `(n)` 或 `=n` | 非负整数值。编译器将尝试按 n 中指定的次数迭代下一个循环；但是，不保证迭代次数。 |
| `(n1[,n2]...)` 或 `= n1[,n2]...` | 非负整数值。编译器将尝试按 n1 或 n2，或某个其他未指定次数迭代下一个循环。此行为允许编译器在尝试展开循环时具有一些灵活性。不保证迭代次数。 |
| `min(n)`、`max(n)`、`avg(n)` 或 `min=n`、`max=n`、`avg=n` | 非负整数值。以任意顺序指定一个或多个，不重复。编译器确保下一个循环按指定的最大、最小或平均次数（n1）迭代。对于 min 和 max，指定的迭代次数是有保证的。 |

### 说明

`loop_count` 编译指令指定 for 循环的最小、最大或平均迭代次数。此外，还可以指定常用值列表，帮助编译器生成多个版本并执行完全展开。

您可以为单个循环指定多个编译指令；但是，不要重复该编译指令。

`loop_count` 编译指令仅在主机（host）代码中受支持。

### 示例

使用 `loop_count` 编译指令使循环最少迭代三次、最多迭代十次、平均迭代五次：

```c
#include <stdio.h> 
int i; 
int mysum(int start, int end, int a) {
  int iret=0; 
  #pragma loop_count min(3), max(10), avg(5)
    for (i=start;i<=end;i++)
    iret += a;
    return iret; 
} 
int main() {
  int t;
  t = mysum(1, 10, 3);
  printf("t1=%d\r\n",t);
  t = mysum(2, 6, 2);
  printf("t2=%d\r\n",t);
  t = mysum(5, 12, 1);
  printf("t3=%d\r\n",t); 
}
```

<!-- ==== PAGE 604 ==== -->

## nofusion

阻止循环与相邻循环融合。

### 语法

```cpp
#pragma nofusion
```

### 参数

无

### 说明

`nofusion` 编译指令允许您逐个循环地微调程序。此编译指令应紧放在不应融合的循环之前。

`nofusion` 编译指令仅在主机（host）代码中受支持。

### 示例

```c
#define SIZE 1024
int sub () {
int B[SIZE], A[SIZE];        
  int i, j, k=0;
  for(j=0; j<SIZE; j++)
    A[j] = A[j] + B[j];
#pragma nofusion
  for (i=0; i<SIZE; i++)
    k += A[i] + 1;
  return k;
}
```

## novector

指定某个特定循环绝不应被向量化。

### 语法

```cpp
#pragma novector
```

### 参数

无

<!-- ==== PAGE 605 ==== -->

### 说明

`novector` 编译指令指定某个特定循环绝不应被向量化，即使向量化是合法的。当需要避免循环向量化（向量化导致性能下降而不是提升）时，可以在源代码中使用 `novector` 编译指令来禁用循环的向量化。此行为与 `vector always` 编译指令形成对比。

`novector` 编译指令仅在主机（host）代码中受支持。

### 示例

使用 `novector` 编译指令：

```cpp
void foo(int lb, int ub) {
  #pragma novector
  for(j=lb; j<ub; j++) { a[j]=a[j]+b[j]; } 
}
```

当循环次数（trip count，即 ub - lb）太低以至于向量化不划算时，您可以使用 `novector` 编译指令告诉编译器不要向量化，即使该循环被视为可向量化。

另请参阅

- 用于向量化的函数注解与 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）
- `vector` 编译指令

## omp target variant dispatch

如果指定设备可用，则条件调用过程卸载变体（offload variant）；否则在主机上执行该过程。

### 语法

```cpp
#pragma omp target variant dispatch {device(integer-expression) | nowait |
subdevice([integer-constant ,] integer-expression [ : integer-expression [ : integer-
expression] ] ) | use_device_pointer (ptr-list)}
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `device` | 告诉编译器仅当设备 n 可用时才调用变体。 |
| `subdevice` | 告诉编译器仅当指定 tile 或计算片（compute slices）可用时才调用变体。 |
| `nowait` | 告诉编译器对过程的调用可以异步进行。如果未指定 `nowait`，调用将同步进行。 |
| `use_device_ptr` | 告诉编译器在调用变体过程时使用相应的设备指针而不是主机指针。 |

如果同时指定 `device` 和 `subdevice`，则仅当设备 n 上指定的 tile 或计算片可用时才调用变体。否则，在主机上调用该过程的基础版本。

<!-- ==== PAGE 606 ==== -->

### 说明

注意：此编译指令已弃用，编译器已移除对其的支持。`omp dispatch` 是建议的替代指令；有关更多信息，请参阅受支持的 OpenMP* 编译指令。

`omp target variant dispatch` 编译指令使编译器围绕编译指令之后的相关过程调用发出条件分派代码。如果指定设备可用，则调用变体版本。

与 `omp target variant dispatch` 编译指令关联的过程的名称必须已出现在调用作用域规范部分中的 `omp declare variant` 编译指令中。变体过程的接口必须在出现 `omp target variant dispatch` 的基础过程中可访问。

## ompx prefetch data

发出预取（prefetch）请求，以预加载指定数组段（array sections）中的数据。

### 语法

```cpp
#pragma ompx prefetch data( [prefetch-hint-modifier:] arrsect [, arrsect] ) [if
(condition)]
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `arrsect` | 连续的数组段，其中连续意味着步长（stride）未指定或为常量 1，如 OpenMP 5.1 中所定义。 |
| `prefetch-hint-modifier` | 可选的、实现定义的、介于 0 到 7（含）之间的正整数常量字面量。未指定时，假定为 0。可能的值：0：无操作；1：执行 L1 非缓存和 L3 非缓存内存加载；2：执行 L1 非缓存和 L3 缓存内存加载；3：执行 L1 缓存和 L3 非缓存内存加载；4：执行 L1 缓存和 L3 缓存内存加载；5：执行 L1 流式加载和 L3 非缓存内存加载；6：执行 L1 流式加载和 L3 缓存加载；7：执行 L1 和 L3 缓存内存加载，并使 L1 缓存失效。 |
| `if` | 预取的可选条件。与 OpenMP 5.1 中为 parallel 构造指定的现有 if 子句相同。 |

<!-- ==== PAGE 607 ==== -->

### 说明

`ompx prefetch data` 编译指令发出预取请求，以预加载数组段中指定的数据。如果指定了 `if` 子句，则仅当条件为真时才执行预取。

`ompx prefetch data` 编译指令仅支持 Intel® Iris® Xe MAX GPU。

### 示例

使用 `ompx prefetch data` 编译指令：

```c
int   x[1024];
float y[1024];
float z[1024];
...
for (m = 0; m < 1024; m++) {
  // 4: Prefetch to L1 cache and L3 cache
  #pragma ompx prefetch data(4: y[m+16], z[m+16]) if(m%16==0 && (m+16) < 1024)
  x[m] = y[m] + z[m];
}
...
```

## prefetch/noprefetch

邀请编译器发出或禁用从内存预取数据的请求。此编译指令仅适用于 Intel® Advanced Vector Extensions 512（Intel® AVX-512）。

### 语法

```cpp
#pragma prefetch
#pragma prefetch *:hint[:distance]
#pragma prefetch [var1 [: hint1 [: distance1]] [, var2 [: hint2 [: distance2]]]...]
#pragma noprefetch [var1 [, var2]...]
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `var` | 可选的内存引用（要预取的数据）。 |
| `hint` | 可选的提示，用于告知编译器预取的类型。可能的值：1：用于将被复用的整数数据；2：用于将从 L2 缓存复用的整数和浮点数据；3：用于将从 L3 缓存复用的数据；4：用于不会被复用的数据。要使用此参数，还必须指定 `var`。 |
| `distance` | 可选的整数参数，值大于 0。它表示在相应的加载或存储指令之前，提前多少个循环迭代发出预取。要使用此参数，还必须指定 `var` 和 `hint`。 |

<!-- ==== PAGE 608 ==== -->

### 说明

`prefetch` 编译指令提示编译器为某些内存引用生成数据预取。这些提示会影响编译器使用的启发式算法。预取数据可以最大限度地减少内存延迟的影响。

如果您指定不带参数的 `prefetch` 编译指令，则在紧随其后的循环中访问的所有数组都会被预取。

如果循环包含表达式 `A(j)`，在循环前放置 `#pragma prefetch A` 会指示编译器在循环内为 `A(j + d)` 插入预取。此处，d 是提前预取数据的迭代数，由编译器确定。

如果您指定 `#pragma prefetch *`，则 hint 和 distance 会预取循环中的所有数组访问。

要使用这些编译指令，必须启用 O2 或更高优化选项。

`noprefetch` 编译指令提示编译器不为某些内存引用生成数据预取。这会影响编译器使用的启发式算法。

`prefetch` 和 `noprefetch` 编译指令仅在主机（host）代码中受支持。

### 示例

使用 `prefetch` 编译指令：

```cpp
#pragma prefetch htab_p:1:30 
#pragma prefetch htab_p:0:6
// Issue vprefetch1 for htab_p with a distance of 30 vectorized iterations ahead
// Issue vprefetch0 for htab_p with a distance of 6 vectorized iterations ahead
// If pragmas are not present, compiler chooses both distance values 
for (j=0; j<2*N; j++) { htab_p[i*m1 + j] = -1; }
```

一起使用 `noprefetch` 和 `prefetch` 编译指令：

```cpp
#pragma noprefetch b
#pragma prefetch a 
for(i=0; i<m; i++) { a[i]=b[i]+1; }
```

一起使用 `noprefetch` 和 `prefetch` 编译指令：

```cpp
for (i=i0; i!=i1; i+=is) {
 
float sum = b[i]; 
int ip = srow[i]; 
int c = col[ip];
#pragma noprefetch col 
#pragma prefetch value:1:80 
#pragma prefetch x:1:40
for(; ip<srow[i+1]; c=col[++ip])
  sum -= value[ip] * x[c];
  y[i] = sum; 
}
```

## unroll/nounroll

告诉编译器展开（unroll）或不展开循环。

### 语法

```cpp
#pragma unroll
#pragma unroll(n)
#pragma nounroll
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `n` | 展开因子（unrolling factor），表示展开循环的次数。 |

<!-- ==== PAGE 609 ==== -->

### 说明

`unroll` 编译指令告诉编译器展开循环。对于它影响的每个 for 循环，该编译指令必须位于 for 语句之前。

如果指定了 n，优化器将展开循环 n 次。如果省略 n，优化器将分配展开循环的次数。

当启用 O2 或更高优化选项时，支持此编译指令。`unroll` 编译指令会覆盖命令行中循环展开的任何设置。

该编译指令可以应用于最内层循环或外层循环。

当展开循环会增加寄存器压力和代码大小时，可能有必要阻止循环展开。在这种情况下，请使用 `nounroll` 编译指令。`nounroll` 编译指令指示编译器不要展开指定循环。

`unroll` 和 `nounroll` 编译指令在主机（host）和设备（device）代码中均受支持。

目标设备支持：CPU 和 GPU。

### 示例

使用 `unroll` 编译指令进行最内层循环展开：

```cpp
void unroll(int a[], int b[], int c[], int d[]) {
  #pragma unroll(4)
  for (int i = 1; i < 100; i++) {
    b[i] = a[i] + 1;
    d[i] = c[i] + 1;
  } 
}
```

使用 `unroll` 编译指令进行外层循环展开：

```cpp
int m = 0; 
int dir[4]= {1,2,3,4}; 
int data[10]; 
#pragma unroll (4)  // outer loop unrolling
  for (int i = 0; i < 4; i++) {
     for (int j = dir[i]; data[j]==N ; j+=dir[i])
        m++;
  }
```

当您在第一个 for 循环之前放置 `unroll` 编译指令时，它会使编译器完全展开外层循环。如果在内层 for 循环之前以及外层 for 循环之前都放置 `unroll` 编译指令，编译器将同时遵循两个 `unroll` 编译指令。

<!-- ==== PAGE 610 ==== -->

## unroll_and_jam/nounroll_and_jam

启用或禁用循环展开与合并（unrolling and jamming）。这些编译指令只能应用于迭代式 for 循环。

### 语法

```cpp
#pragma unroll_and_jam
#pragma unroll_and_jam (n)
#pragma nounroll_and_jam
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `n` | 展开因子，表示展开循环的次数；必须是 0 到 255 之间的整数常量。 |

### 说明

`unroll_and_jam` 编译指令部分展开嵌套中比最内层循环更高层的一个或多个循环，并将生成的循环重新融合/合并（fuses/jams）在一起。此变换允许循环中更多的复用。

此编译指令对最内层循环无效。确保紧随其后的循环在编译器发起的交换（interchange）完成后不是最内层循环。

指定此编译指令是向编译器发出的提示，表明展开与合并序列是合法且有利可图的。编译器尽可能启用此变换。

对于它影响的每个 for 循环，`unroll_and_jam` 编译指令必须位于 for 语句之前。如果指定了 n，优化器将展开循环 n 次。如果省略 n 或 n 超出允许范围，优化器将分配展开循环的次数。编译器通过比较 n 和循环计数来生成正确的代码。

仅当设置了 O3 编译器选项时才支持此编译指令。`unroll_and_jam` 编译指令会覆盖命令行中循环展开的任何设置。

当展开循环会增加寄存器压力和代码大小时，可能有必要阻止嵌套循环或不完美嵌套循环的展开。在这种情况下，请使用 `nounroll_and_jam` 编译指令。`nounroll_and_jam` 编译指令提示编译器不要展开指定循环。

`unroll_and_jam` 和 `nounroll_and_jam` 编译指令仅在主机（host）代码中受支持。

### 示例

使用 `unroll_and_jam` 编译指令：

```c
int a[10][10]; 
int b[10][10]; 
int c[10][10]; 
int d[10][10]; 
void unroll(int n) {
    int i,j,k;
    #pragma unroll_and_jam (6)
    for (i = 1; i < n; i++) {
       #pragma unroll_and_jam (6)
       for (j = 1; j < n; j++) {
          for (k = 1; k < n; k++){
            a[i][j] += b[i][k]*c[k][j];
            }
       }
    } 
}
```

<!-- ==== PAGE 611 ==== -->

## vector

告诉编译器应根据参数关键字对循环进行向量化。

### 语法

```cpp
#pragma vector {always[assert]|aligned|unaligned|dynamic_align|nodynamic_align|
temporal|nontemporal|[no]vecremainder|vectorlength(n1[, n2]...)}
```

### 参数

| 参数 | 说明 |
| --- | --- |
| `always [assert]` | 指示编译器在决定是否向量化时覆盖任何效率启发式算法，并对非单位步长或非常不对齐的内存访问进行向量化。它控制程序中后续循环的向量化。它可选地接受关键字 `assert`。如果指定 `assert`，则在无法向量化循环时，编译器将生成诊断消息。 |
| `aligned` | 指示编译器在向量化时对所有数组引用使用对齐的数据移动指令是安全的。 |
| `unaligned` | 指示编译器在向量化时对所有数组引用使用不对齐的数据移动指令。 |
| `dynamic_align` | 指示编译器对循环执行动态对齐优化。 |
| `nodynamic_align` | 禁用循环的动态对齐优化。 |
| `temporal` | 指示编译器在所有受支持架构的系统中使用时间性（temporal，即非流式）存储，除非另有指定。 |
| `nontemporal` | 指示编译器在所有受支持架构的系统中使用非时间性（non-temporal，即流式）存储，除非另有指定。指定此关键字时，还必须插入所需的任何屏障（fence），以确保线程内或跨线程的正确内存顺序。一种典型的方法是在编译器可能插入流式存储指令的循环（如初始化循环）之后立即插入 `_mm_sfence` 内建函数（intrinsic）调用。 |
| `vecremainder` | 指示编译器在原始循环被向量化时对余数循环（remainder loop）进行向量化。 |
| `novecremainder` | 指示编译器在原始循环被向量化时不向量化余数循环。 |
| `vectorlength (n1[, n2]...)` | 告知向量化器在生成主向量循环时使用哪个向量长度/因子。 |

<!-- ==== PAGE 612 ==== -->

### 说明

`vector` 编译指令表示应根据指定的参数关键字对循环进行向量化。

编译器不会将 `vector` 编译指令应用于嵌套循环；每个嵌套循环都需要一个前置编译指令语句。将编译指令放在循环控制语句之前。

### 使用 always 关键字

当使用 `always` 参数关键字时，编译指令将忽略后续循环的编译器效率启发式算法。当添加 `assert` 时，如果循环因任何原因无法向量化，编译器将生成诊断消息。

### 使用 aligned/unaligned 关键字

当此编译指令与 `aligned`/`unaligned` 参数关键字一起使用时，表示应对所有数组引用使用对齐/不对齐的数据移动指令对循环进行向量化。只指定一个参数关键字：`aligned` 或 `unaligned`。

警告：如果将 `aligned` 指定为参数，则必须确保使用此编译指令可以向量化该循环。否则，编译器将生成不正确的代码。

### 使用 dynamic_align 和 nodynamic_align 关键字

动态对齐是编译器可以执行的优化，用于改善循环内内存引用的对齐。它涉及将向量循环中的迭代剥离到一个标量循环（该循环也可能被向量化）中，放在向量循环之前，以便向量循环与特定内存引用对齐。指定 `dynamic_align` 允许执行该优化，但编译器仍将使用效率启发式算法来确定是否将该优化应用于循环。指定 `nodynamic_align` 禁用该优化。默认情况下，编译器不执行该优化。

### 使用 nontemporal 和 temporal 关键字

`nontemporal` 和 `temporal` 参数关键字用于控制在基于 Intel® 64 架构的系统中如何执行"将寄存器内容存储到存储（storage）"（流式与非流式）。

默认情况下，编译器自动确定是否应为每个变量使用流式存储。

在某些处理器上，对于大量数据，流式存储可能比非流式存储带来显著的性能提升。但是，误用流式存储会显著降低性能。

### 使用 [no]vecremainder 关键字

当此编译指令与 `vecremainder` 参数关键字一起使用时，编译器对主循环和余数循环都进行向量化。

当此编译指令与 `novecremainder` 参数关键字一起使用时，编译器对主循环进行向量化，但不向量化余数循环。

### 使用 vectorlength 关键字

n 是 2 的整数次幂；该值必须是 2、4、6、8、16、32 或 64。如果指定多个值，向量化器将基于成本模型决策选择其中一个指定的向量长度。

<!-- ==== PAGE 613 ==== -->

注意：使用 `vector` 编译指令时应小心。只有在程序员绝对确定向量化将提高性能时，才应覆盖编译器的效率启发式算法。此外，指示编译器对所有数组引用使用对齐的数据移动指令，如果某些访问模式实际上不对齐，将导致运行时异常。

### 示例

使用 `vector aligned` 编译指令的示例

在以下示例中，使用 `aligned` 参数关键字请求使用对齐指令对循环进行向量化。

请注意，数组的声明方式使编译器无法证明这是安全的向量化。

```cpp
void vec_aligned(float *a, int m, int c) {
  int i;
  // Alignment unknown but compiler will still generate aligned load/store instructions
  #pragma vector aligned
  for (i = 0; i < m; i++)
    a[i] = a[i] * c; 
}
```

使用 `vector always` 编译指令的示例

```cpp
void vec_always(int *a, int *b, int m) {
  #pragma vector always
  for(int i = 0; i <= m; i++)
    a[32*i] = b[99*i]; 
}
```

使用 `vector nontemporal` 编译指令的示例

```c
float a[1000]; 
void foo(int N){
  int i;
  #pragma vector nontemporal
  for (i = 0; i < N; i++) {
    a[i] = 1;
  } 
}
```

以下示例显示了生成的汇编代码。对于较大的 N，在具有流式 SIMD 扩展（SSE）支持的处理器系统上，与非流式实现相比，会带来显著的性能提升。

```asm
  .B1.2: 
movntps XMMWORD PTR _a[eax], xmm0 
movntps XMMWORD PTR _a[eax+16], xmm0 
add eax, 32 
cmp eax, ebx
jl .B1.2
```

另请参阅

- 用于向量化的函数注解与 SIMD 指令（Function Annotations and the SIMD Directive for Vectorization）

<!-- ==== PAGE 614 ==== -->

## 受支持的 OpenMP* 编译指令（Supported OpenMP* Pragmas）

这是 Intel® oneAPI DPC++/C++ 编译器支持的 OpenMP* 编译指令的摘要。有关 OpenMP API 的详细信息，请参阅 OpenMP 应用程序接口 5.1 版规范，该规范可从 OpenMP 网站获取。

本主题包含受支持 OpenMP 编译指令的按字母顺序列表，其后是受支持 OpenMP 编译指令的分类。

### 受支持 OpenMP* 编译指令的按字母顺序列表

Intel oneAPI DPC++/C++ 编译器目前支持 OpenMP* 5.0 版本 TR4，以及部分 OpenMP 5.1 版编译指令。受支持的编译指令列于下方。有关这些编译指令的更多信息，请参阅 OpenMP* 5.1 版规范。

Intel 专用子句（如有）会在受影响的编译指令说明中注明。

| 编译指令 | 说明 |
| --- | --- |
| `omp allocate` | 指定用于对象分配和释放的内存分配器。 |
| `omp atomic` | 指定必须以原子方式执行的计算。 |
| `omp barrier` | 指定代码中的一个点，在该点上每个线程必须等待团队（team）中的所有线程到达。 |
| `omp cancel` | 请求取消指定类型的最内层包围区域，并使遇到的（encountering）任务继续执行到被取消构造的末尾。 |
| `omp cancellation point` | 定义一个点，在该点上隐式或显式任务检查是否已为指定类型的最内层包围区域请求取消。此构造不在线程或任务之间实现同步。 |
| `omp critical` | 指定一次只能由一个线程访问的代码块。 |
| `omp declare reduction` | 声明用户定义的归约（UDR）函数（归约标识符），可用作归约子句中的归约运算符。 |
| `omp declare simd` | 创建函数的版本，该版本可以使用单指令多数据（SIMD）指令在单次调用中处理来自 SIMD 循环的多个参数。 |
| `omp declare target` | 指定创建或映射到设备上的函数和变量。 |
| `omp declare variant` | 标识基础过程的变体，并指定使用此变体的上下文。 |
| `omp dispatch` | 确定是否针对给定过程调用过程变体。 |
| `omp distribute` | 指定应将一个或多个循环的迭代分配到联盟（league）中所有线程团队的初始线程之间。 |
| `omp distribute parallel for` | 指定一个可以由属于多个团队的多个线程并行执行的循环。 |
| `omp distribute parallel for simd` | 指定一个将由属于多个团队的多个线程并行执行的循环。它将使用 SIMD 指令并发执行。 |
| `omp distribute simd` | 指定一个将在 teams 区域的初始线程之间分布的循环。它将使用 SIMD 指令并发执行。 |
| `omp flush` | 标识线程的临时内存视图与内存变得一致的点。 |
| `omp for` | 指定工作共享循环。循环的迭代由团队中的线程并行执行。 |
| `omp for simd` | 指定循环的迭代将分布在团队的线程之间。每个线程执行的迭代也可以使用 SIMD 指令并发执行。 |
| `omp interop` | 标识外部运行时上下文，并标识该上下文的运行时特征，从而支持与其互操作。 |
| `omp loop` | 指定关联循环的迭代可以按任意顺序或并发执行。 |
| `omp masked` | 指定由当前团队的部分线程执行的结构化块。 |
| `omp master`（已弃用；请参阅 `omp masked`） | 指定必须仅由团队的初始线程（primary thread）执行一次的代码块。 |

<!-- ==== PAGE 615 ==== -->

| 编译指令 | 说明 |
| --- | --- |
| `omp ordered` | 指定团队中的线程必须按循环迭代的自然顺序执行的代码块，或者作为独立指令，指定 doacross 循环嵌套中的跨迭代依赖。 |

以下子句作为 OpenMP* 规范的 Intel 专用扩展提供：

- `ompx_monotonic`：指定一个代码块，其中关联 SIMD 循环的每次迭代上新列表项的值等于进入关联循环前原始列表项的值，加上在当前迭代之前发生条件更新的迭代次数乘以线性步长（linear-step）。与关联循环的按顺序最后迭代对应的值被赋给原始列表项。与 `simd` 子句一起使用。
- `ompx_overlap`：指定一个代码块，在 SIMD 循环中，对于重叠的 inx 值必须标量执行，对于不同的 inx 值并行执行。与 `simd` 子句一起使用。

| 编译指令 | 说明 |
| --- | --- |
| `omp parallel` | 指定结构化块应由一组线程（线程团队）并行运行。 |
| `omp parallel for` | 提供一种简写方式来指定仅包含 FOR 构造的并行区域。 |
| `omp parallel for simd` | 指定包含一个 `for simd` 构造且没有其他语句的并行构造。 |
| `omp parallel sections` | 指定仅包含 `sections` 构造的并行构造。 |

<!-- ==== PAGE 616 ==== -->

| 编译指令 | 说明 |
| --- | --- |
| `omp requires` | 列出实现必须支持的功能，以便程序正确编译和运行。 |
| `omp scan` | 指定扫描（scan）计算，该计算更新包围的 SIMD 循环嵌套中每次迭代的每个列表项。 |
| `omp scope` | 定义由团队中所有线程执行的结构化块，但可以在其中指定其他 OpenMP* 操作。 |
| `omp sections` | 定义将分布在团队线程之间的一组结构化块。 |
| `omp simd` | 将循环转换为将使用 SIMD 指令并发执行的循环。 |

以下子句作为 OpenMP* 规范的 Intel 专用扩展提供：

- `ompx_assert`：指定如果循环因任何原因未被向量化，编译器将生成错误消息。

| 编译指令 | 说明 |
| --- | --- |
| `omp single` | 指定代码块仅由团队中的一个线程执行。 |
| `omp target` | 创建设备数据环境并在该设备上执行构造。 |
| `omp target data` | 在区域范围内将变量映射到设备数据环境。 |
| `omp target enter data` | 指定将变量映射到设备数据环境。 |
| `omp target exit data` | 指定从设备数据环境取消映射变量。 |
| `omp target parallel` | 创建设备数据环境并在该设备上执行并行区域。 |
| `omp target parallel for` | 提供一种简写方式来指定包含 `omp target parallel for` 构造且两者之间没有其他语句的 target 构造。 |
| `omp target parallel for simd` | 指定包含 `omp target parallel for simd` 构造且两者之间没有其他语句的 target 构造。 |
| `omp target parallel loop` | 提供一种简写方式来指定仅包含 `parallel loop` 构造的 target 区域。 |
| `omp target simd` | 指定包含 `omp simd` 构造且两者之间没有其他语句的 target 构造。 |
| `omp target teams` | 创建设备数据环境并在同一设备上执行构造。它还创建线程团队联盟，每个团队的初始线程执行结构化块。 |
| `omp target teams distribute` | 创建设备数据环境，然后在该设备上执行构造。它还指定循环迭代将分布在由 `teams` 构造创建的联盟中所有线程团队的初始线程之间。 |
| `omp target teams distribute parallel for` | 创建设备数据环境，然后在该设备上执行构造。它还指定一个可以由属于由 `teams` 构造创建的多个团队的多个线程并行执行的循环。 |

<!-- ==== PAGE 617 ==== -->

| 编译指令 | 说明 |
| --- | --- |
| `omp target teams distribute parallel for simd` | 创建设备数据环境，然后在该设备上执行构造。它还指定一个可以由属于由 `teams` 构造创建的多个团队的多个线程并行执行的循环。循环将分布在各个团队之间，并使用 SIMD 指令并发执行。 |
| `omp target teams distribute simd` | 创建设备数据环境，然后在该设备上执行构造。它还指定循环迭代将分布在由 `teams` 构造创建的联盟中所有线程团队的初始线程之间。它将使用 SIMD 指令并发执行。 |
| `omp target teams loop` | 提供一种简写方式来指定仅包含 `teams loop` 构造的 target 区域。 |
| `omp target update` | 使设备数据环境中的列表项与其对应的原始列表项一致。 |
| `omp task` | 指定可以延迟执行的代码块。 |
| `omp taskgroup` | 使程序等待所有封闭的和后代任务的完成。 |
| `omp taskloop` | 指定应使用 OpenMP 任务执行一个或多个关联 for 循环的迭代。 |
| `omp taskloop simd` | 指定一个可以使用 SIMD 指令并发执行的循环，并且这些迭代也将使用 OpenMP* 任务并行执行。 |
| `omp taskwait` | 指定等待自当前任务开始以来生成的子任务完成。 |
| `omp taskyield` | 指定当前任务可以在此时挂起，以利于执行不同的任务。 |
| `omp teams` | 在 target 区域内创建线程团队联盟，以在每个团队的初始线程中执行结构化块。 |
| `omp teams distribute` | 创建线程团队联盟，并指定循环迭代将分布在联盟中所有线程团队的初始线程之间。 |
| `omp teams distribute parallel for` | 创建线程团队联盟，并指定关联循环可以由属于多个团队的多个线程并行执行。 |
| `omp teams distribute parallel for simd` | 创建线程团队联盟，并指定关联循环可以由属于多个团队的多个线程使用 SIMD 指令并行并发执行。 |
| `omp teams distribute simd` | 创建线程团队联盟，并指定关联循环将分布在团队的初始线程之间，并使用 SIMD 指令并发执行。 |
| `omp teams loop` | 提供一种简写方式来指定仅包含 `loop` 构造的 `teams` 构造。 |
| `omp threadprivate` | 指定一组全局可见变量，这些变量将被分配为每个线程私有。 |

<!-- ==== PAGE 618 ==== -->

### 受支持 OpenMP* 编译指令的分类

以下表格显示了受支持 OpenMP 编译指令的分类。

#### 并行性（Parallelism）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp parallel` | 使用此编译指令组成线程团队并并行执行这些线程。 |

#### 任务（Tasking）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp task` | 使用这些编译指令延迟执行。 |
| `omp taskloop` |  |

#### 工作共享（Worksharing）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp for` | 使用这些编译指令在团队线程之间共享工作。 |
| `omp loop` |  |
| `omp scope` |  |
| `omp sections` |  |
| `omp single` |  |

#### 同步（Synchronization）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp atomic` | 使用这些编译指令在线程之间同步。 |
| `omp barrier` |  |
| `omp critical` |  |
| `omp flush` |  |
| `omp masked` |  |
| `omp master`（已弃用，请参阅 `omp masked`） |  |
| `omp ordered` |  |
| `omp taskgroup` |  |
| `omp taskwait` |  |
| `omp taskyield` |  |

#### 数据环境（Data Environment）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp threadprivate` | 使用此编译指令影响数据环境。 |

#### 卸载目标控制（Offload Target Control）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp declare target` | 使用这些编译指令控制在一个或多个卸载目标（offload targets）上的执行。 |
| `omp declare variant` |  |
| `omp dispatch` |  |
| `omp distribute` |  |
| `omp interop` |  |
| `omp requires` |  |
| `omp target` |  |
| `omp target data` |  |
| `omp target enter data` |  |
| `omp target exit data` |  |
| `omp target update` |  |
| `omp teams` |  |

<!-- ==== PAGE 619 ==== -->

#### 向量化（Vectorization）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp scan` | 使用这些编译指令控制向量硬件上的执行。 |
| `omp simd` |  |
| `omp declare simd` |  |

#### 取消（Cancellation）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp cancel` | 使用这些编译指令取消最内层包围区域，或检查取消是否生效。 |
| `omp cancellation point` |  |

#### 用户定义归约（User-Defined Reduction）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp declare reduction` | 使用此编译指令定义可用作归约子句中归约运算符的归约标识符。 |

#### 内存空间分配（Memory Space Allocation）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp allocate` | 使用此声明性指令分配内存空间。 |

#### 组合与复合构造（Combined and Composites）

| OpenMP* 编译指令 | 说明 |
| --- | --- |
| `omp distribute parallel for` [1](#note1) | 使用这些编译指令作为多个连续编译指令的快捷方式。组合构造（Combined constructs）：这些是用于指定一个构造紧邻嵌套在另一个构造内部的快捷方式。这种构造在语义上与显式指定第一个构造包含第二个构造的一个实例且没有其他语句相同。复合构造（Composite construct）：这些构造由两个构造组成，但它们的语义与指定其中一个构造紧邻嵌套在另一个内部不同。这种构造要么添加了其组成构造中未包含的语义，要么一个构造嵌套在另一个内部不符合规定。 |
| `omp distribute parallel for simd` [1](#note1) |  |
| `omp distribute simd` [1](#note1) |  |
| `omp for simd` [1](#note1) |  |
| `omp parallel for` |  |
| `omp parallel for simd` |  |
| `omp parallel sections` |  |
| `omp target parallel` |  |
| `omp target parallel for` |  |
| `omp target parallel for simd` |  |
| `omp target parallel loop` |  |
| `omp target simd` |  |
| `omp target teams` |  |
| `omp target teams distribute` |  |
| `omp target teams distribute parallel for` |  |
| `omp target teams distribute parallel for simd` |  |
| `omp target teams distribute simd` |  |
| `omp target teams loop` |  |
| `omp taskloop simd` [1](#note1) |  |
| `omp teams distribute` |  |
| `omp teams distribute parallel for` |  |
| `omp teams distribute parallel for simd` |  |
| `omp teams distribute simd` |  |
| `omp teams loop` |  |

<a name="note1"></a>[1] 这是复合构造（composite construct）。

<!-- ==== PAGE 620 ==== -->

## 与其他编译器兼容的编译指令（Pragmas Compatible with Other Compilers）

Intel® oneAPI DPC++/C++ 编译器支持以下编译指令，以确保与其他编译器的兼容性。

### 与 Microsoft* 编译器兼容的编译指令（Pragmas Compatible with the Microsoft* Compiler）

以下编译指令与 Microsoft 编译器兼容。有关这些编译指令的更多信息，请访问 Microsoft Developer Network (http://msdn.microsoft.com)。

| 编译指令 | 说明 |
| --- | --- |
| `alloc_text` | 指定指定函数定义将驻留的代码节（code section）。 |
| `bss_seg` | 向编译器指示 .obj 文件中未初始化变量存储的段。 |
| `code_seg` | 指定函数将分配到的代码节。 |
| `comment` | 将注释记录放入目标文件或可执行文件。 |
| `component` | 控制从源文件中收集浏览信息或依赖信息。 |
| `const_seg` | 指定 .obj 文件中存储函数的段。 |
| `data_seg` | 指定初始化数据的默认节。 |
| `fenv_access` | 告知实现程序可以测试状态标志或在非默认控制模式下运行。 |
| `float_control` | 指定函数的浮点行为。 |
| `fp_contract` | 允许或禁止实现收缩（contract）表达式。 |
| `init_seg` | 指定包含转换单元（translation unit）的 C++ 初始化代码的节。 |
| `message` | 将指定的字符串字面量显示到标准输出设备（stdout）。 |
| `optimize` | 指定在编译指令下方或直到下一个 `optimize` 编译指令为止对函数执行的优化；实现该指令是为了部分支持 Microsoft 对同一编译指令的实现。 |
| `pointers_to_members` | 指定是否可以在其关联类定义之前声明指向类成员的指针，并用于控制指针大小和解释指针所需的代码。 |
| `pop_macro` | 将指定宏的值设置为栈顶的值。 |
| `push_macro` | 将指定宏的值保存在栈顶。 |
| `region`/`endregion` | 指定 Microsoft Visual Studio* 代码编辑器中通过大纲（outlining）功能展开和收缩的代码段。 |
| `section` | 在 .obj 文件中创建节。节一经定义，在编译的剩余时间内保持有效。 |
| `vtordisp` | `on` 参数启用隐藏 `vtordisp` 成员的生成，`off` 参数禁用它们。`push` 参数将当前 `vtordisp` 设置推送到内部编译器栈。`pop` 参数从编译器栈中移除顶部记录并恢复已移除的 `vtordisp` 值。 |
| `warning` | 允许选择性修改编译器警告消息的行为。 |

<!-- ==== PAGE 621 ==== -->

### 为 GCC 兼容编译器支持的编译指令（Pragmas Supported for GCC-Compatible Compilers）

以下编译指令与 GCC 兼容编译器兼容。有关这些编译指令的更多信息，请参阅该编译器的文档。

| 编译指令 | 说明 |
| --- | --- |
| `poison` | 标记要从程序中移除的标识符；编译"被污染（poisoned）"的标识符时会产生错误；也支持 `#pragma POISON`。这是与 GCC 兼容的编译指令。 |
| `options` | 设置结构中字段的对齐。 |
