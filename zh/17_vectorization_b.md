<!-- ==== PAGE 781 ==== -->
## 用户指定或 SIMD 向量化（User-Mandated or SIMD Vectorization）

用户指定或 SIMD 向量化（user-mandated or SIMD vectorization）对自动向量化（automatic vectorization）起补充作用，正如 OpenMP 并行化（parallelization）对自动并行化的补充一样。下图说明了这种关系。用户指定向量化是作为单指令多数据（single-instruction-multiple-data，SIMD）功能实现的，因此称为 SIMD 向量化。

注意：
SIMD 向量化功能同时适用于 Intel® 微处理器和非 Intel 微处理器。向量化可能会调用库例程，与在非 Intel 微处理器上相比，在 Intel® 微处理器上可能获得额外的性能提升。

下图说明了在生成利用向量硬件能力的向量代码时，SIMD 向量化在你可采用的各种方法中所处的位置。使用 SIMD 向量化编写的程序与使用自动向量化提示（auto-vectorization hints）编写的程序非常相似。你可以使用 SIMD 向量化来最大限度减少为获得向量化代码而可能需要的代码改动数量。

SIMD 向量化使用 `#pragma omp simd` 编译指令来实现循环向量化。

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
