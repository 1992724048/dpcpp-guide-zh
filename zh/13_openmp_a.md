# OpenMP* 支持（分卷 1：OpenMP 概述、环境变量、运行时库）

优化与编程（Optimization and Programming）章节包含与代码优化和程序性能提升相关的功能信息。

<!-- ==== PAGE 666 ==== -->

Intel® oneAPI DPC++/C++ Compiler 支持符合 OpenMP C++ 应用程序接口（API）规范 5.0、OpenMP 5.1 版和 OpenMP 5.2 版规范的大部分内容，以及 OpenMP 6.0 TR12 版规范的部分内容的 OpenMP* C++ 编译指令（pragma）。

如需完整的 OpenMP 规范，请阅读 OpenMP 网站上提供的规范文档。本文档中对 OpenMP 语言特性的描述经常使用该规范中定义的术语。

OpenMP API 提供对称多处理（SMP），其主要特性如下：

- 免去您自行实现迭代空间划分、数据共享、线程创建、调度或同步等底层细节。
- 在所有受支持的 Intel 架构（包括采用 Intel® 超线程技术（Intel® HT Technology）的处理器）上，发挥共享内存多处理器和多核处理器系统所提供的性能优势。

编译器根据您在源程序中放置的 OpenMP 编译指令执行变换以生成多线程代码，从而可以简便地为现有软件添加线程化支持。编译器可编译并行程序，并支持行业标准的 OpenMP 编译指令。

编译器提供了 Intel® 特有的 OpenMP 规范扩展，包括运行时库例程和环境变量。编译器选项摘要见 OpenMP Options Quick Reference。

编译器支持许多 OpenMP 编译指令。更多信息，请参阅 Pragmas 章节。

## 使用 OpenMP 进行并行处理（Parallel Processing with OpenMP）

要使用 OpenMP API 编译，请在代码中添加编译指令。编译器处理该代码并在内部生成多线程版本，随后将其编译为可执行文件，其中的并行性由执行并行区域（parallel region）或并行结构（construct）的线程实现。

## 使用其他编译器（Using Other Compilers）

OpenMP 规范未定义多个实现之间的互操作性，因此其他编译器支持的 OpenMP 实现与 Intel® oneAPI DPC++/C++ Compiler 中的 OpenMP 支持可能无法互操作。即使您使用一个编译器编译并构建整个应用程序，也要注意不同的编译器可能不提供 OpenMP 源代码兼容性，使您无法使用另一种编译器编译和链接同一组应用程序源代码并获得预期的并行执行结果。

## 添加 OpenMP* 支持（Add OpenMP* Support）

要为应用程序添加 OpenMP* 支持，请执行以下操作：

1. 在源代码中添加适当的 OpenMP 编译指令。
2. 使用选项 -qopenmp（Linux*）或 /Qopenmp（Windows*）编译应用程序，以启用对 OpenMP 并行和循环变换编译指令的识别。
3. 对于具有大型局部或临时数组的应用程序，您可能需要增加运行时可用的栈空间。此外，您可能还需要通过使用 OMP_STACKSIZE 环境变量或设置相应的库例程来增加分配给各个线程的栈。

您还可以设置其他环境变量来控制多线程代码的执行。

<!-- ==== PAGE 667 ==== -->

## OpenMP 编译指令语法（OpenMP Pragma Syntax）

要为应用程序添加 OpenMP 支持，请先声明 OpenMP 头文件，然后在源代码中添加适当的 OpenMP 编译指令。

要在代码中声明 OpenMP 头文件，请添加以下内容：

```cpp
#include <omp.h>
```

OpenMP 编译指令使用特定的格式和语法。Intel Extension Routines to OpenMP 描述了添加到 Intel® oneAPI DPC++/C++ Compiler 中的 OpenMP 规范扩展。

要在源代码中使用编译指令，请使用以下语法：

```
<prefix> <pragma> [<clause>, ...] <newline>
```

其中：

- `<prefix>` - 所有 OpenMP 编译指令所必需。前缀必须为 `#pragma omp`。
- `<pragma>` - 有效的 OpenMP 编译指令，必须紧跟在前缀之后。
- `[<clause>]` - 可选。除非另有限制，子句（clause）可以按任意顺序排列并按需重复。
- `<newline>` - 编译指令语法的必需组成部分，位于该编译指令所包含的结构化块（structured block）之前。

如果省略 /Qopenmp（Windows）或 -qopenmp（Linux）选项，编译指令将被解释为注释。

以下示例演示了使用 OpenMP 编译指令并行化循环的一种方式：

```cpp
#include <omp.h> 
void simple_omp(int *a){
  int i;
  #pragma omp parallel for
  for (i=0; i<1024; i++)
    a[i] = i*2; 
}
```

## 编译应用程序（Compile the Application）

选项 -qopenmp（Linux）和 /Qopenmp（Windows）使并行化器能够根据源代码中的 OpenMP 编译指令生成多线程代码。该代码可以在单处理器、多处理器或多核处理器系统上并行执行。

/Qopenmp（Windows）或 -qopenmp（Linux）选项可与 -O0（Linux）和 /Od（Windows*）配合使用，也可与 O1、O2 和 O3 的任何优化级别配合使用。

使用与下列命令类似的命令编译应用程序：

Linux：

```
icpx -qopenmp source_file
```

Windows：

```
icx /Qopenmp source_file
```

例如，要编译前面的代码示例而不生成可执行文件，请使用 c 选项：

Linux：

```
icpx -qopenmp -c parallel.cpp
```

Windows：

```
icx /Qopenmp /c parallel.c
```

<!-- ==== PAGE 668 ==== -->

要构建具有目标设备卸载（offload）支持（自 OpenMP 4.0 引入）的应用程序，请使用编译器选项指定标记了 OpenMP "target" 编译指令的区域必须为其编译的目标设备。例如：

Linux：

```
icpx -qopenmp -fopenmp-targets=spir64 offload.cpp
```

Windows：

```
icx /Qopenmp /Qopenmp-targets=spir64 offload.c
```

更多信息，请参阅 #unique_612/unique_612_Connect_42_C_CPP_FOR_OPENMP。

## 配置 OpenMP 环境（Configure the OpenMP Environment）

在运行多线程代码之前，您可以使用 OpenMP 环境变量 OMP_NUM_THREADS 设置所需的线程数。

另请参阅

- c compiler option
- O compiler option
- OpenMP* Examples
- qopenmp, Qopenmp compiler option
- Supported Environment Variables

## 并行处理模型（Parallel Processing Model）

包含 OpenMP* 编译指令的程序以单个线程开始执行，该线程称为执行的初始线程。初始线程顺序执行，直到遇到第一个并行结构。

omp parallel 编译指令定义并行结构的范围。当初始线程遇到并行结构时，它会创建一个线程组（team），初始线程成为该组的主线程（primary thread）。并行结构所包含的所有程序语句由组内每个线程并行执行，包括从所包含语句内部调用的所有例程。

在结构内按词法包含的语句定义该结构的静态范围（static extent）。动态范围（dynamic extent）包括线程执行结构期间遇到的所有语句，包括所有被调用的例程。

当线程遇到并行结构所包含的结构化块的末尾时，该线程会等待组内所有线程到达。此时线程组解散，只有主线程继续执行并行结构之后的代码。组内其他线程进入等待状态，直到需要它们组成另一个线程组。您可以在单个程序中指定任意数量的并行结构。因此，线程组可以在程序执行期间多次创建和解散。

以下示例从高层角度说明了 OpenMP 结构的执行模型。代码中的注释解释了每个结构或节的构成。

```cpp
main() {                     // Begin serial execution.
  ...                        // Only the initial thread executes 
  #pragma omp parallel       // Begin a parallel construct and form a team.
  {
    #pragma omp sections     // Begin a worksharing construct.
    {
       #pragma omp section   // One unit of work.
       {...}
       #pragma omp section   // Another unit of work.
       {...}
    }                        // Wait until both units of work complete.
    ...                      // This code is executed by each team member.
    #pragma omp for nowait   // Begin a worksharing Construct
```

<!-- ==== PAGE 669 ==== -->

```cpp
    for(...) {               // Each iteration chunk is unit of work.
      ...                    // Work is distributed among the team members. 
    }                        // End of worksharing construct.
                             // nowait was specified so threads proceed.
    #pragma omp critical     // Begin a critical section.
    {...}                    // Only one thread executes at a time.
    ...                      // This code is executed by each team member.
    #pragma omp barrier      // Wait for all team members to arrive.
    ...                      // This code is executed by each team member. 
  }                          // End of Parallel Construct
                             // Disband team and continue serial execution.  
  ...                        // Possibly more parallel constructs. 
}                            // End serial execution.
```

## 使用孤立编译指令（Use Orphaned Pragmas）

在从并行结构内部调用的例程中，您也可以使用编译指令。不在并行结构静态范围内但处于其动态范围内的编译指令称为孤立编译指令（orphaned pragma）。孤立编译指令允许您仅对程序的顺序版本进行极小的修改，即可并行执行程序的某些部分。利用此功能，您可以在程序调用树的顶层编写并行结构，并使用指令控制任何被调用例程中的执行。例如：

```cpp
int main(void) {
  #pragma omp parallel {
     phase1();
  } 
} 
void phase1(void) {
  #pragma omp for // This is an orphaned pragma.
  for(i=0; i < n; i++) { some_work(i); } 
}
```

这是一个孤立的 omp for 循环编译指令，因为并行区域在例程 phase1 中并不按词法存在。

## 数据环境（Data Environment）

您可以使用结构支持的数据环境子句来控制 OpenMP 结构的数据环境。您还可以使用 threadprivate 编译指令将命名全局生存期对象私有化。

数据环境子句的完整列表请参阅 OpenMP 规范。一些常用的子句包括：

- default
- shared
- private
- firstprivate
- lastprivate
- reduction
- linear
- map

您可以使用若干编译指令子句来控制变量在指定这些子句的结构存在期间的数据作用域属性；但是，如果在编译指令上未指定数据作用域属性子句，则受该指令影响的变量的行为由默认作用域规则确定，这些规则在 OpenMP 规范中有详细说明。

<!-- ==== PAGE 670 ==== -->

## 确定要使用的线程数（Determine How Many Threads to Use）

对于工作负载取决于可能变化很大的应用程序输入的应用程序，应推迟决定要使用的线程数，直到运行时可以检查输入规模。影响线程数的工作负载输入参数示例包括矩阵大小、数据库大小、图像/视频大小和分辨率、树形结构的深度/宽度/分支密度，以及基于列表的结构的大小。类似地，对于设计在处理器数量可能差异很大的系统上运行的应用程序，应推迟选择要使用的线程数，直到应用程序运行时可以检查机器规模。

对于无法根据输入数据预测工作量的应用程序，请考虑使用校准步骤来了解工作负载和系统特性，以帮助选择合适的线程数。如果校准步骤代价高昂，可以通过将结果存储在文件系统等永久位置来使校准结果持久化。

避免同时使用超过系统处理单元数量的线程。这种情况会导致操作系统在处理器上复用线程，通常会带来次优性能。

在开发库而不是整个应用程序时，请提供一种机制，使库的用户可以方便地选择库所使用的线程数，因为用户可能具有外层并行性，这会使得库中的并行性变得不必要甚至有害。

在并行区域上使用 num_threads 子句来控制所使用的线程数，并使用 if 子句来决定是否使用多个线程。也可以使用 omp_set_num_threads() 例程，但它也会影响由调用线程创建的并行区域。num_threads 子句的影响是局部的，因此不会影响其他并行区域。显式设置线程数的缺点如下：

1. 在处理器数量较多的系统中，您的应用程序将使用部分而非全部处理器。
2. 在处理器数量较少的系统中，您的应用程序可能会强制过度订阅（over subscription），从而导致性能不佳。

除非您使用 omp_set_num_threads() 例程，否则 Intel OpenMP 运行时将创建与可用逻辑处理器数量相同的线程数。要确定实际限制，请使用 omp_get_thread_limit() 和 omp_get_max_active_levels()。开发人员应仔细考虑其线程使用情况和并行嵌套，以避免系统过载。OMP_THREAD_LIMIT 环境变量限制整个 OpenMP 程序使用的 OpenMP 线程数。OMP_MAX_ACTIVE_LEVELS 环境变量限制活动嵌套并行区域的数量。

## 绑定集与绑定区域（Binding Sets and Binding Regions）

OpenMP 结构的绑定任务集（binding task set）是指受其区域执行影响或为其提供上下文的任务集。它可以是所有任务、当前线程组的任务、在当前区域内生成的当前线程组的所有任务、绑定隐式任务或生成任务。

OpenMP 结构的绑定线程集（binding thread set）是指受其区域执行影响或为其提供上下文的线程集。它可以是设备上的所有线程、竞争组（contention group）中的所有线程、执行外层 teams 区域的所有主线程、当前线程组或遇到该结构的线程。

OpenMP 结构的绑定区域（binding region）是确定执行上下文和指令影响范围的外层区域：

- omp ordered 结构的绑定区域是最内层的包含该结构的 omp for 循环区域。
- omp taskwait 结构的绑定区域是最内层的包含该结构的 omp task 区域。
- 对于所有其他绑定线程集为当前线程组或绑定任务集为当前线程组任务的构造，绑定区域是最内层的外层区域。
- 对于绑定任务集为生成任务的结构，绑定区域是生成任务的区域。

<!-- ==== PAGE 671 ==== -->

- omp parallel 结构不必处于活动状态即可作为绑定区域。
- 结构不必是显式的即可作为绑定区域。
- 区域永远不会绑定到最内层外层并行区域之外的任何区域。

## 使用 OpenMP* 进行工作共享（Worksharing Using OpenMP*）

要从具有多核和 Intel® 超线程技术（Intel® HT Technology）的处理器获得最大性能收益，应用程序需要并行执行。并行执行需要线程，而为应用程序添加线程化并非易事；使用 OpenMP* 可以使这一过程变得容易得多。使用 OpenMP 编译指令，大多数没有循环携带依赖（loop-carried dependency）的循环只需一条简单语句即可实现线程化。本主题说明如何开始使用 OpenMP 并行化循环，这也称为工作共享（worksharing）。

使用 OpenMP 的选项可用于 Intel® 和非 Intel 微处理器，但这些选项在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。可能在 Intel® 微处理器上的表现不同于非 Intel 微处理器的、主要的用户可见 OpenMP 结构和功能列表包括：锁（内部和用户可见）、SINGLE 结构、屏障（显式和隐式）、并行循环调度、归约（reduction）、内存分配，以及线程亲和性（affinity）和绑定。

大多数循环都可以通过在循环之前紧邻插入一条编译指令来实现线程化。此外，将细节交给 Intel® oneAPI DPC++/C++ Compiler 和 OpenMP 处理，您可以花更多时间来确定哪些循环应该线程化以及如何最好地重构算法以获得最大性能。当 OpenMP 用于对热点（即应用程序中最耗时的循环）进行线程化时，可以发挥其最大性能。

OpenMP 的强大和简洁可以通过一个示例来说明。以下循环将 32 位 RGB（红、绿、蓝）像素转换为 8 位灰度像素。在循环之前紧邻插入的一条编译指令就足以实现并行执行。

```cpp
#pragma omp parallel for 
for (i=0; i < numPixels; i++) {
  pGrayScaleBitmap[i] = (unsigned BYTE)
    (pRGBBitmap[i].red * 0.299 +
     pRGBBitmap[i].green * 0.587 +
     pRGBBitmap[i].blue * 0.114); 
}
```

首先，该示例使用了工作共享，这是 OpenMP 中用于描述跨线程工作分配的通用术语。如示例所示，当工作共享与 for 结构一起使用时，循环的迭代会在多个线程之间分配，使得每个循环迭代恰好执行一次；如果存在多个可用线程，则不同迭代在不同线程上执行。for 结构本身只在现有线程之间分配循环迭代。该示例使用了 parallel for 结构，它结合了 parallel 和 for 结构，首先创建一个线程组，然后在线程之间分配循环迭代。由于没有显式的 num_threads 子句，OpenMP 决定要创建的线程数以及如何最好地创建、同步和销毁它们。OpenMP 对哪些循环可以线程化施加了以下五项限制：

- 循环变量必须是带符号或无符号整数、随机访问迭代器或指针类型。
- 比较操作必须采用 loop_variable <、<=、>、>= 或 != loop_invariant_expression 的形式，且为兼容类型。
- for 循环的第三个表达式或增量部分必须是加上或减去一个循环不变值。
- 如果比较操作是 < 或 <=，循环变量必须在每次迭代时递增；反之，如果比较操作是 > 或 >=，循环变量必须在每次迭代时递减。
- 循环体必须是单入口单出口的，即不允许从循环内部跳转到循环外部，除非是终止整个应用程序的 exit 语句。如果使用 goto 或 break 语句，这些语句必须跳转到循环内部，而不能跳出循环。同样，对于异常处理，异常必须在循环内捕获。

尽管这些限制听起来可能有些局限，但不符合要求的循环通常可以改写为遵循这些限制的形式。

<!-- ==== PAGE 672 ==== -->

## 编译基础（Basics of Compilation）

使用 OpenMP 编译指令需要与 OpenMP 兼容的编译器和线程安全库。向编译器添加 /Qopenmp（Windows*）或 -qopenmp（Linux*）选项，可指示编译器关注 OpenMP 编译指令并生成多线程代码。如果省略 /Qopenmp（Windows）或 -qopenmp（Linux）选项，编译器将忽略 OpenMP 编译指令，这提供了一种无需更改任何源代码即可生成单线程版本的非常简单的方法。要编译包含 target 及相关结构以便卸载（offload）到 GPU 的程序，在 Linux 上需要 -fopenmp-targets=spir64 标志，在 Windows 上需要 /Qopenmp-targets:spir64 标志。

对于条件编译，编译器定义 _OPENMP 宏。如有需要，可以按以下示例所示的方式测试该宏。

```cpp
#ifdef _OPENMP
   fn(); 
#endif
```

## 几个简单示例（A Few Simple Examples）

以下示例说明 OpenMP 使用起来有多么简单。在实际应用中还需要处理其他问题，但这些示例展示了一个很好的起点。

在第一个示例中，循环将数组裁剪到 0 到 255 的范围内。

```cpp
// clip an array to 0 <= x <= 255 
for (i=0; i < numElements; i++) {
  if (array[i] < 0)
  array[i] = 0;
  else if (array[i] > 255)
    array[i] = 255; 
}
```

您可以使用一条 OpenMP 编译指令为其添加线程化；将编译指令紧邻插入到循环之前：

```cpp
#pragma omp parallel for 
for (i=0; i < numElements; i++) {
  if (array[i] < 0)
  array[i] = 0;
  else if (array[i] > 255)
    array[i] = 255; 
}
```

在第二个示例中，循环为 0 到 100 的数字生成平方根表。

```cpp
double value; 
double roots[100]; 
for (value = 0.0; value < 100.0; value ++) { roots[(int)value] = sqrt(value); }
```

通过将循环变量改为带符号整数或无符号整数并插入 #pragma omp parallel for 编译指令来为循环添加线程化。

```cpp
int value; 
double roots[100]; 
#pragma omp parallel for 
for (value = 0; value < 100; value ++) { roots[value] = sqrt((double)value); }
```

## 避免数据依赖和竞争条件（Avoid Data Dependencies and Race Conditions）

当循环满足全部五项循环限制（如上所列）并且编译器对该循环进行了线程化时，由于数据依赖的存在，该循环仍可能无法正确工作。

<!-- ==== PAGE 673 ==== -->

当循环的不同迭代（更具体地说，是在不同线程上执行的循环迭代）读取或写入共享内存中的同一位置时，就存在数据依赖。请考虑以下计算阶乘的示例。

```cpp
// Each loop iteration writes a value that a different iteration reads. 
#pragma omp parallel for 
for (i=2; i < 10; i++) { factorial[i] = i * factorial[i-1]; }
```

编译器会对该循环进行线程化，但线程化将失败，因为至少有一个循环迭代在数据上依赖于另一个迭代。这种情况称为竞争条件（race condition）。竞争条件只会在使用共享资源（如内存）和并行执行时发生。要解决此问题，要么重写循环，要么选择不包含竞争条件的其他算法。

竞争条件很难检测，因为在给定的场景或系统中，线程可能会以恰好使程序正常工作的顺序赢得竞争。程序运行一次成功并不意味着程序在所有条件下都能正常工作。在各种机器（有些采用 Intel® 超线程技术，有些具有多个物理处理器）上测试程序，是帮助识别竞争条件的一个很好的起点。

传统调试器对检测竞争条件毫无用处，因为它们会使一个线程停止竞争，而其他线程继续运行，从而显著改变运行时行为；不过，线程检查工具可以提供帮助。

## 管理共享和私有数据（Manage Shared and Private Data）

几乎每个循环（在真实应用程序中）都会读取或写入内存；作为开发人员，您的职责是告诉编译器哪些内存应该在线程之间共享，哪些内存应该保持私有。当内存被标识为共享时，所有线程访问同一内存位置。而当内存被标识为私有时，会为每个线程制作一份单独的变量副本以供其私有访问。循环结束时，私有副本被销毁。默认情况下，除循环变量（它是私有的）外，所有变量都是共享的。

可以通过两种方式将内存声明为私有：

- 在循环内部——确切地说，在并行 OpenMP 编译指令内部——声明变量，且不使用 static 关键字。
- 在 OpenMP 编译指令上指定 private 子句。

以下循环无法正确工作，因为变量 temp 是共享的。它应该是私有的。

```cpp
// Variable temp is shared among all threads, so while one thread 
// is reading variable temp another thread might be writing to it 
#pragma omp parallel for 
for (i=0; i < 100; i++) {
  temp = array[i];
  array[i] = do_something(temp); 
}
```

以下两个示例都将变量 temp 声明为私有内存，从而解决了问题。

```cpp
#pragma omp parallel for 
for (i=0; i < 100; i++) {
  int temp; // variables declared within a parallel construct
            // are, by definition, private
  temp = array[i];
  array[i] = do_something(temp); 
}
```

<!-- ==== PAGE 674 ==== -->

还可以通过以下方式将 temp 变量设为私有：

```cpp
#pragma omp parallel for private(temp) 
for (i=0; i < 100; i++) {
  temp = array[i];
  array[i] = do_something(temp); 
}
```

每次使用 OpenMP 并行化循环时，都应仔细检查所有内存引用，包括被调用函数所做的引用。在并行结构内声明的变量被定义为私有变量，除非使用 static 声明符声明，因为 static 变量不在栈上分配。

## 归约（Reductions）

累加值的循环相当常见，OpenMP 有一个专门的子句来支持它们。请考虑以下计算整数数组总和的循环。

```cpp
sum = 0; 
for (i=0; i < 100; i++) { 
  sum += array[i]; // this variable needs to be shared to generate
                   // the correct results, but private to avoid
                   // race conditions from parallel execution 
}
```

上一循环中的变量 sum 必须共享才能生成正确的结果，但同时也必须是私有的，以允许多个线程访问。OpenMP 提供 reduction 子句，用于高效地合并循环中一个或多个变量的数学归约。以下示例演示循环如何使用 reduction 子句生成正确结果。

```cpp
sum = 0; 
#pragma omp parallel for reduction(+:sum) 
for (i=0; i < 100; i++) { sum += array[i]; }
```

在上述示例的情况下，归约为每个线程提供变量 sum 的私有副本，当线程退出时，将各值相加并将结果放入该变量的一个全局副本中。

下表列出了可能的归约操作及其初始值（数学恒等值）。

| 操作 | 私有变量初始化值 |
| --- | --- |
| +（加法） | 0 |
| -（减法） | 0 |
| *（乘法） | 1 |
| &（按位与） | ~0 |
| \|（按位或） | 0 |
| ^（按位异或） | 0 |
| &&（条件与） | 1 |
| \|\|（条件或） | 0 |

通过在给定的并行结构上指定以逗号分隔的变量和操作，可以在一个循环中进行多次归约。归约变量必须满足以下要求：

<!-- ==== PAGE 675 ==== -->

- 它们只能列在一个归约中。
- 它们不能被声明为常量。
- 它们不能在并行结构中被声明为私有。

## 负载均衡与循环调度（Load Balancing and Loop Scheduling）

负载均衡（load balancing），即在线程之间均等分配工作，是并行应用程序性能最重要的属性之一。负载均衡极为重要，因为它确保处理器在大部分（如果不是全部）时间里保持忙碌。如果没有均衡的负载，某些线程可能远早于其他线程完成，导致处理器资源闲置并浪费性能机会。

在循环结构中，负载均衡不佳通常是由循环迭代之间的计算时间差异引起的。通过检查源代码，通常很容易确定循环迭代计算时间的变异性。在大多数情况下，您会看到循环迭代消耗的时间是均匀的。如果不是这样，则有可能找到一组消耗时间相似的迭代。例如，有时所有偶数迭代的集合消耗的时间与所有奇数迭代的集合大致相同。类似地，也可能出现循环前半部分的集合与后半部分消耗的时间大致相同的情况。相反，也可能无法找到执行时间均匀的循环迭代集合。无论哪种情况，您都应该向 OpenMP 提供这些额外的循环调度信息，以便它能够更好地在线程（因而也就是处理器）之间分配循环迭代，实现最佳负载均衡。

如果您知道所有循环迭代消耗的时间大致相同，则应使用 OpenMP schedule 子句，通过调度策略在多个线程之间大致均等地分配循环迭代。此外，您还需要最小化因使用大块（chunk）而导致的伪共享（false sharing）可能引发的内存冲突几率。出现这种行为是可能的，因为循环通常按顺序访问内存，因此将循环拆分为大块——例如使用两个线程时的前半部分和后半部分——将使内存重叠的可能性最小。虽然这可能对内存问题是最佳选择，但对负载均衡可能不利。不幸的是，反过来也是如此；对负载均衡最佳的方案可能对内存性能不利。您必须通过测量性能来查看哪种方法产生最佳结果，从而在最佳内存使用与最佳负载均衡之间取得平衡。

要在并行结构上调度 OpenMP 循环，请使用以下一般形式：

```cpp
#pragma omp parallel for schedule(kind [, chunk size])
```

可以向 OpenMP 提供四种不同的循环调度类型（kind），如下表所示。可选参数（chunk）在指定时必须是正整数。

| 类型（Kind） | 说明 |
| --- | --- |
| static | 将循环划分为大小相等的块，或者当循环迭代次数不能被线程数乘以块大小整除时，尽可能划分得相等。默认情况下，块大小为 loop_count/number_of_threads。将 chunk 设置为 1 可以交错分配迭代。 |
| dynamic | 使用内部工作队列为每个线程提供一个块大小的循环迭代块。当线程完成时，它从工作队列顶部取回下一个循环迭代块。默认情况下，块大小为 1。由于涉及额外开销，使用此调度类型时请务必小心。 |
| guided | 与 dynamic 调度类似，但块大小开始时较大，然后逐渐减小，以更好地处理迭代之间的负载不平衡。可选的 chunk 参数指定要使用的最小块大小。默认情况下，块大小约为 loop_count/number_of_threads。 |

<!-- ==== PAGE 676 ==== -->

| 类型（Kind） | 说明 |
| --- | --- |
| auto | 指定 schedule (auto) 时，调度的决策委托给编译器。程序员赋予编译器自由，让它选择线程组中迭代到线程的任何可能映射。 |
| runtime | 使用 OMP_SCHEDULE 环境变量指定应使用三种循环调度类型中的哪一种。OMP_SCHEDULE 是一个字符串，其格式与出现在并行结构上的格式完全相同。 |

假设您想要并行化以下循环。

```cpp
for (i=0; i < NumElements; i++) {
   array[i] = StartVal;
   StartVal++; 
}
```

按原样编写时，该循环包含数据依赖，如果不进行修改就无法并行化。如下所示的新循环以相同方式填充数组，但没有数据依赖。新循环得益于使用编译器生成的 SIMD 指令。

```cpp
#pragma omp parallel for
for (i=0; i < NumElements; i++) 
{ 
     array[i] = StartVal + i; 
}
```

请注意，代码并非 100% 相同，因为变量 StartVal 的值未被递增。因此，当并行循环结束时，该变量的值将与串行版本产生的值不同。如果循环之后还需要 StartVal 的值，则需要如下所示的附加语句。

```cpp
// This works and is identical to the serial version. 
#pragma omp parallel for 
for (i=0; i < NumElements; i++) 
{ 
     array[i] = StartVal + i; 
} 
StartVal += NumElements;
```

## OpenMP 任务模型（OpenMP Tasking Model）

OpenMP 任务（tasking）模型使大量应用程序能够实现并行化。任务（task）是可执行代码及其数据环境的一个实例，可以由线程调度执行。

## task 结构（The task Construct）

task 结构定义一个显式任务区域，如下例所示：

```cpp
void test1(LIST *head) {
  #pragma omp parallel shared(head) 
  {
    #pragma omp single 
     {
      LIST *p = head; 
      while (p != NULL) {
        #pragma omp task firstprivate(p) 
        { 
          do_work1(p); 
```

<!-- ==== PAGE 677 ==== -->

```cpp
        }
        p = p->next;
     }
    }
  }
```

任务区域的绑定线程集是当前并行线程组。任务区域绑定到最内层的外层并行区域。当线程遇到 task 结构时，会从该结构所包含的结构化块生成一个任务。遇到该结构的线程可以立即执行该任务，也可以推迟其执行。task 结构可以嵌套在外部任务内部，但内部任务的任务区域不属于外部任务的任务区域的一部分。

## 在 task 结构中使用子句（Use Clauses with the task Construct）

task 结构可以使用可选子句。任务的数据环境根据 task 结构上的数据共享属性子句以及适用的任何默认值来创建。下面的示例展示了一种使用一个线程生成 N 个任务，并用并行线程组中的线程执行所生成任务的方法：

```cpp
double data[N];
int i;
#pragma omp parallel shared(data)
{  
  #pragma omp single private(i)
  {
    for (i=0, i<N; i++) 
    {
      #pragma omp task firstprivate(i) shared(data))
      {
        do_work(data, i); 
      }
    }
  } 
}
```

## 任务调度（Task Scheduling）

当线程到达任务调度点时，它可能会执行任务切换，挂起当前任务并开始或恢复执行绑定到当前线程组的另一个任务。任务调度点位置的完整列表请参阅 OpenMP 5.1 规范。一些示例如下：

- 显式生成任务的点
- 显式任务生成之后紧跟的点
- 任务区域的最后一条指令之后
- 在 taskwait 区域中
- 在 taskyield 区域中
- 在隐式和显式屏障区域中

**注意：** 任务调度点将任务区域动态划分为多个部分。每个部分从头到尾不间断地执行。同一任务区域的不同部分按照它们被遇到的顺序执行。在没有任务同步结构的情况下，线程执行不同可调度任务部分的顺序是未指定的。正确的程序必须与所有可想象的调度序列保持一致地正确运行。

## taskwait 结构（The taskwait Construct）

taskwait 结构指定等待自当前任务开始以来生成的子任务完成。taskwait 区域绑定到当前任务区域。taskwait 区域的绑定线程集是当前线程组。

taskwait 区域在当前任务区域中包含一个隐式任务调度点。当前任务区域在该任务调度点处挂起，直到 taskwait 区域之前生成的所有子任务执行完成。

```cpp
#pragma omp task // TASK1
{ 
  ...
  #pragma omp task // TASK 2 (child of TASK1)
  {
    do_work1();
  }
  #pragma omp task // TASK3 (child of TASK 1)
  {  
    ...
    #pragma omp task // TASK4 (child of TASK3, not TASK1)
    {
      do_work2(); 
    }
    ...
  }
  #pragma omp taskwait // suspend TASK1; wait for TASK2 and TASK3 to complete
  ... 
}
```

## taskyield 结构（The taskyield Construct）

taskyield 结构指定当前任务可以在该点挂起，并且线程可以切换到执行另一个任务。您可以使用此结构在任务中的特定位置提供显式任务调度点。

另请参阅

- OMP_SCHEDULE
- qopenmp, Qopenmp
- Supported Environment Variables

<!-- ==== PAGE 678 ==== -->

## 控制线程分配（Control Thread Allocation）

KMP_HW_SUBSET 和 KMP_AFFINITY 环境变量允许您控制 OpenMP* 运行时如何使用处理器上的硬件线程。这些环境变量允许您尝试在处理器内核上进行不同的线程分布，并确定这些线程如何绑定到内核。您可以使用这些环境变量来确定对应用程序最优的方案。

KMP_HW_SUBSET 变量控制硬件资源的分配，KMP_AFFINITY 变量控制 OpenMP 线程如何绑定到这些资源。

## 控制线程分布（Control Thread Distribution）

KMP_HW_SUBSET 变量控制程序将使用的硬件资源。该变量通常指定机器拓扑的三个层级：要使用的插槽（socket）数、每个插槽使用的内核数，以及每个内核使用的线程数。例如，KMP_HW_SUBSET=2s,12c,2t 表示使用两个插槽、每个插槽 12 个内核、每个内核两个线程，共提供 48 个可用硬件线程。

当机器拓扑中存在更多层级（NUMA 域、tile 等）时，您也可以指定这些层级。例如，KMP_HW_SUBSET=2s,2n,8c,2t 表示使用两个插槽、每个插槽两个 NUMA 域、每个 NUMA 域八个内核、每个内核两个线程，共提供 64 个可用硬件线程。由于历史原因，当某一层级未在 KMP_HW_SUBSET 中显式指定时，系统会假定您需要该未指定层级中的全部资源。您可以使用 KMP_AFFINITY=verbose 查看机器中检测到的所有不同层级。例如，KMP_HW_SUBSET=2s,2t 被解释为使用两个插槽、每个插槽的全部内核（也可能包括其他检测到的层级的所有资源），以及每个层级两个线程。

在可用时，您可以指定内核属性来选择不同的内核集。内核属性以冒号（:）和属性名附加到常规内核层规格之后。有两个属性可帮助过滤内核类型：

1. 内核类型，指定为 intel_core 或 intel_atom。
2. 内核效率，指定为 effnum，其中 num 是从零到检测到的内核效率数量减一之间的非负整数。效率值越大，内核性能越高。例如，KMP_HW_SUBSET=4c:eff0,5c:eff1 将选择所有插槽、四个效率为 0 的内核、五个效率为 1 的内核，以及这些内核上的所有线程。

还有一种特殊语法可以显式请求特定层级上的全部资源。您不必指定正整数，而可以使用可选的星号（*）。例如，KMP_HW_SUBSET=*c:eff0 或 KMP_HW_SUBSET=c:eff0 将请求全部效率为 0 的内核。

假设一个系统有 24 个内核，每个内核有四个硬件线程。虽然指定每个内核两个线程通常比每个内核一个线程带来更好的性能，但指定每个内核三个或四个线程可能会也可能不会改善性能。该变量使您能够方便地测量每个内核最多四个线程的性能。

<!-- ==== PAGE 679 ==== -->

例如，您可以通过指定以下变量设置，来确定在具有 24 个内核的系统中分配 24、48、72 或最多 96 个 OpenMP 线程的效果：

| 要分配的线程数... | 使用此设置... |
| --- | --- |
| 24 | KMP_HW_SUBSET=24c,1t |
| 48 | KMP_HW_SUBSET=24c,2t |
| 72 | KMP_HW_SUBSET=24c,3t |
| 96 | KMP_HW_SUBSET=24c,4t |

**警告：** 将此变量与 OMP_NUM_THREADS 变量一起使用时请务必小心。使用 OMP_NUM_THREADS 变量可能导致过度订阅或订阅不足。

**注意：** 如果您使用 KMP_HW_SUBSET 指定的资源多于系统实际拥有的资源，运行时将发出警告并忽略该设置。例如，在每个内核具有四个硬件线程的系统上，设置 KMP_HW_SUBSET=24c,5t 将被忽略。

## 控制线程绑定（Control Thread Bindings）

KMP_AFFINITY 变量控制 OpenMP 线程如何绑定到由 KMP_HW_SUBSET 变量分配的硬件资源。虽然可以将此变量设置为多种绑定或亲和性类型，但以下是在处理器上运行 OpenMP 线程时推荐使用的亲和性类型：

- compact：按顺序将线程分配到各个内核。
- scatter：以轮询（round robin）方式将线程分配到各个内核。最初每个内核分配一个线程，然后在内核之间重复分配。

当您希望通过指定 KMP_HW_SUBSET=2c,3t 在两个内核上每个内核使用三个线程时，下表显示了线程如何绑定到内核：

| 亲和性 | 内核 0 上的 OpenMP 线程 | 内核 1 上的 OpenMP 线程 |
| --- | --- | --- |
| KMP_AFFINITY=compact | 0, 1, 2 | 3, 4, 5 |
| KMP_AFFINITY=scatter | 0, 2, 4 | 1, 3, 5 |

## 确定最佳设置（Determine the Best Setting）

要使用这些变量确定最佳的线程分布和绑定，请执行以下操作：

1. 在使用这些环境变量之前，确保您的 OpenMP 代码正常工作。
2. 使用您当前的 OpenMP 代码建立基线，以便与将线程分配到处理器时的性能进行比较。
3. 使用 KMP_HW_SUBSET 变量测量每个内核分配一个、两个、三个或四个线程时的性能。
4. 使用 KMP_AFFINITY 变量测量将线程绑定到内核时的性能。

另请参阅

- Thread Affinity Interface
- Supported Environment Variables

<!-- ==== PAGE 680 ==== -->

## OpenMP* 库支持（OpenMP* Library Support）

本节提供有关 OpenMP* 运行时库例程、Intel® 编译器的 OpenMP 扩展例程、OpenMP 支持库及其使用方法，以及线程亲和性接口的信息。

## OpenMP* 运行时库例程（OpenMP* Runtime Library Routines）

OpenMP* 提供运行时库例程，帮助您在并行模式下管理程序。这些运行时库例程中有许多都有相应的环境变量可以设置为默认值。运行时库例程允许您动态更改这些因素，以协助控制程序。在所有情况下，对运行时库例程的调用都会覆盖任何相应的环境变量。

**警告：** 运行 OpenMP 运行时库例程可能会初始化 OpenMP 运行时环境，这可能导致后续以编程方式设置 OpenMP 环境变量无效。为避免这种情况，您可以使用 Intel 扩展例程 kmp_set_defaults() 来设置 OpenMP 环境变量。

编译器支持所有 OpenMP 运行时库例程。有关使用这些例程的详细信息，请参阅 OpenMP API 规范。

要添加例程的适当声明，请在源代码中包含如下所示的语句：

```cpp
#include <omp.h>
```

头文件位于编译器安装目录的 ../include（Linux*）或 ..\include（Windows*）目录中。

<!-- ==== PAGE 681 ==== -->

## 线程组例程（Thread Team Routines）

影响并监视当前竞争组中线程组的例程。

| 例程 | 说明 |
| --- | --- |
| void omp_set_num_threads(int nthreads) | 设置调用线程创建的后续并行区域要使用的线程数。 |
| int omp_get_num_threads(void) | 返回当前并行区域中正在使用的线程数。此函数不一定返回调用线程从 omp_set_num_threads() 函数继承的值。 |
| int omp_get_max_threads(void) | 返回调用线程创建的后续并行区域可用的线程数。 |
| int omp_get_thread_num(void) | 在当前并行区域的上下文中返回调用线程的线程号。 |
| int omp_in_parallel(void) | 如果在并行执行的并行区域的动态范围内调用，则返回 TRUE；否则返回 FALSE。 |
| void omp_set_dynamic(int dynamic_threads) | 启用或禁用用于执行并行区域的线程数的动态调整。如果 dynamic_threads 为 TRUE，则启用动态线程；如果 dynamic_threads 为 FALSE，则禁用动态线程。默认禁用动态线程。 |
| int omp_get_dynamic(void) | 如果启用了动态线程调整，则返回 TRUE，否则返回 FALSE。 |
| int omp_get_cancellation(void) | 如果启用了取消（cancellation），则返回 TRUE，否则返回 FALSE。此例程可能受环境变量 OMP_CANCELLATION 设置的影响。 |
| void omp_set_nested(int nested)（已弃用） | 启用或禁用嵌套并行。如果 nested 为 TRUE，则启用嵌套并行；如果 nested 为 FALSE，则禁用嵌套并行。默认禁用嵌套并行。 |
| int omp_get_nested(void)（已弃用） | 如果启用了嵌套并行，则返回 TRUE，否则返回 FALSE。 |

<!-- ==== PAGE 682 ==== -->

| 例程 | 说明 |
| --- | --- |
| void omp_set_schedule(omp_sched_t kind,int chunk_size) | 确定在将 'runtime' 用作调度类型时应用于工作共享循环的调度。 |
| void omp_get_schedule(omp_sched_kind *kind,int *chunk_size) | 返回在使用 'runtime' 调度时应用于工作共享循环的调度。 |
| int omp_get_thread_limit(void) | 返回 OpenMP 程序中同时执行的线程的最大数量。 |
| int omp_get_supported_active_levels(void) | 返回实现支持的并行活动级别数。 |
| void omp_set_max_active_levels(int max_active_levels) | 限制嵌套活动并行区域的数量。max_active_levels 的值必须为非负整数。 |
| int omp_get_max_active_levels(void) | 返回嵌套活动并行区域的最大数量。 |
| int omp_get_level(void) | 返回包含调用的任务的外层嵌套并行区域（无论活动与否）的数量，不包括隐式并行区域。 |
| int omp_get_ancestor_thread_num(int level) | 返回当前线程在给定嵌套级别上的祖先的线程号。 |
| int omp_get_team_size(int level) | 返回在给定嵌套级别上祖先或当前线程所属线程组的大小。 |
| int omp_get_active_level(void) | 返回包含调用的任务的外层嵌套活动并行区域的数量。 |

## 线程亲和性例程（Thread Affinity Routines）

影响和访问当前生效的线程亲和性策略的例程。

| 函数 | 说明 |
| --- | --- |
| omp_proc_bind_t omp_get_proc_bind(void) | 返回当前活动的线程亲和性策略，该策略可以由环境变量 OMP_PROC_BIND 初始化。此策略用于后续的嵌套并行区域。 |

<!-- ==== PAGE 683 ==== -->

| 函数 | 说明 |
| --- | --- |
| int omp_get_num_places(void) | 返回初始任务的位置列表中执行环境可用的位置数，通常是线程、内核或插槽。 |
| int omp_get_place_num_procs(int place_num) | 返回与编号为 place_num 的位置关联的处理器数量。当 place_num 为负数或大于等于 omp_get_num_places() 时，该例程返回零。 |
| void omp_get_place_proc_ids(int place_num, int *ids) | 返回与编号为 place_num 的位置关联的每个处理器的数字标识符。数字标识符为非负数，其含义由实现定义。数字标识符在数组 ids 中返回，其在数组中的顺序由实现定义。数组 ids 必须足够大，以容纳 omp_get_place_num_procs(place_num) 个元素。当 place_num 为负数或大于等于 omp_get_num_places() 时，该例程无效。 |
| int omp_get_place_num(void) | 返回遇到该例程的线程所绑定的位置的位置号。返回值在 0 到 omp_get_num_places() - 1 之间（含两端）。当遇到该例程的线程未绑定到位置时，该例程返回 -1。 |
| int omp_get_partition_num_places(void) | 返回最内层隐式任务的位置分区中的位置数。 |
| void omp_get_partition_place_nums(int *place_nums) | 返回与最内层隐式任务的 place-partition-var ICV 中位置对应的位置号列表。数组 place_nums 必须足够大，以容纳 omp_get_partition_num_places() 个元素。 |
| void omp_set_affinity_format(const char *format) | 通过设置 affinity-format-var ICV 的值，设置在设备上使用的亲和性格式。 |
| size_t omp_get_affinity_format(char *buffer, size_t size) | 返回设备上 affinity-format-var ICV 的值。 |
| void omp_display_affinity(const char *format) | 使用提供的格式规范打印 OpenMP 线程亲和性信息。 |
| size_t omp_capture_affinity(char *buffer, size_t size, const char *format) | 使用提供的格式规范将 OpenMP 线程亲和性信息打印到缓冲区中。 |

## teams 区域例程（Teams Region Routines）

影响和监视可能执行 teams 区域的团队联盟的例程。

| 函数 | 说明 |
| --- | --- |
| int omp_get_num_teams(void) | 返回当前 teams 区域中初始团队的数量。 |
| int omp_get_team_num(void) | 返回调用线程的初始团队编号。 |
| void omp_set_num_teams(int num_teams) | 影响未指定 num_teams 子句的后续 teams 区域要使用的团队数。 |
| int omp_get_max_teams(void) | 返回在从该例程返回后遇到的、不带 num_teams 子句的 teams 结构可能创建的团队数量的上限。 |
| void omp_set_teams_thread_limit(int thread_limit) | 定义可以参与由 teams 结构创建的每个竞争组的 OpenMP 线程的最大数量。 |
| int omp_get_teams_thread_limit(void) | 返回可参与由 teams 结构创建的每个竞争组的 OpenMP 线程的最大数量。 |

<!-- ==== PAGE 684 ==== -->

## 任务例程（Tasking Routines）

与 OpenMP 显式任务相关的例程。

| 函数 | 说明 |
| --- | --- |
| int omp_get_max_task_priority(void) | 返回可以在 priority 子句中指定的最大值。 |
| int omp_in_explicit_task(void) | 如果在显式任务区域内调用，则返回 TRUE；否则返回 FALSE。 |
| int omp_in_final(void) | 如果在 final 任务区域内调用，则返回 TRUE；否则返回 FALSE。 |

## 资源释放例程（Resource Relinquishing Routines）

释放 OpenMP 运行时所用资源的例程。这些例程仅在主机设备上有效。

| 函数 | 说明 |
| --- | --- |
| int omp_pause_resource(omp_pause_resource_t kind, int device_num) | 允许运行时释放 OpenMP 在指定设备上使用的资源。该例程在成功时返回零，否则返回非零。 |
| int omp_pause_resource_all(omp_pause_resource_t kind) | 允许运行时释放 OpenMP 在所有设备上使用的资源。该例程在成功时返回零，否则返回非零。 |

<!-- ==== PAGE 685 ==== -->

## 设备信息例程（Device Information Routines）

与 OpenMP 程序可访问的设备集相关的例程。

| 函数 | 说明 |
| --- | --- |
| int omp_get_num_procs(void) | 返回程序可用的处理器数量。 |
| void omp_set_default_device(int device_number) | 设置默认设备编号。 |
| int omp_get_default_device(void) | 返回默认设备编号。 |
| int omp_get_num_devices(void) | 返回目标设备的数量。 |
| int omp_get_device_num(void) | 返回调用线程正在其上执行的设备的设备编号。 |
| int omp_is_initial_device(void) | 如果当前任务正在主机设备上运行，则返回 TRUE；否则返回 FALSE。 |
| int omp_get_initial_device(void) | 返回主机设备的设备编号。设备编号的值由实现定义。如果它在 0 到 omp_get_num_devices()-1 之间，则它在所有设备结构和例程中有效；如果超出该范围，则它仅在设备内存例程中有效，而在 device 子句中无效。 |

## 设备内存例程（Device Memory Routines）

在目标设备的数据环境中支持内存分配和指针管理的例程。

| 例程 | 说明 |
| --- | --- |
| void *omp_target_alloc(size_t size, int device_num) | 在设备数据环境中分配内存，并返回指向该内存的设备指针。 |
| void omp_target_free(void *device_ptr, int device_num) | 释放由 omp_target_alloc 分配的设备内存。 |
| int omp_target_is_present(const void *ptr, int device_num) | 如果 device_num 指主机设备，或者 ptr 指向的存储在设备 device_num 的设备数据环境中有对应的存储，则返回 TRUE。否则返回 FALSE。 |
| int omp_target_is_accessible(const void *ptr, size_t size, int device_num) | 如果从设备 device_num 可以访问从 ptr 给出的地址开始的大小为 size 字节的存储，则返回 TRUE。否则返回 FALSE。 |
| int omp_target_memcpy(void *dst, const void *src, size_t length, size_t dst_offset, size_t src_offset, int dst_device_num, int src_device_num) | 此例程将 src 在设备 src_device_num 的设备数据环境中从偏移量 src_offset 开始的 length 字节内存复制到 dst，从设备 dst_device_num 指定的设备数据环境中的偏移量 dst_offset 开始。成功时返回零，失败时返回非零值。使用 omp_get_initial_device 返回可用于引用主机设备和主机设备数据环境的设备编号。此例程包含一个任务调度点。当从 target 区域内调用时，此例程的效果未指定。 |

<!-- ==== PAGE 686 ==== -->

| 例程 | 说明 |
| --- | --- |
| int omp_target_memcpy_rect(void *dst, const void *src, size_t element_size, int num_dims, const size_t *volume, const size_t *dst_offsets, const size_t *src_offsets, const size_t *dst_dimensions, const size_t *src_dimensions, int dst_device_num, int src_device_num) | 此例程将 src 在设备 src_device_num 指定的设备的数据环境中的矩形子体复制到 dst 在设备 dst_device_num 指定的设备的数据环境中。请以元素大小、维数以及长度为 num_dims 的常量数组来指定体积。支持的最大维数为三个或更多。volume 数组指定在每个维度上从 src 复制到 dst 的长度（以元素数计）。dst_offsets 和 src_offsets 参数指定从 dst 和 src 原点开始偏移的元素数（以元素计）。dst_dimensions 和 src_dimensions 参数指定 dst 和 src 每个维度的长度。如果成功，该例程返回零；否则返回非零值。如果 dst 和 src 都是 NULL 指针，则该例程返回实现为指定设备编号支持的维数。您可以使用 omp_get_initial_device 返回的设备编号来引用主机设备和主机设备数据环境。此例程包含一个任务调度点。当从 target 区域内调用时，此例程的效果未指定。 |
| int omp_target_associate_ptr(const void *host_ptr, const void *device_ptr, size_t size, size_t device_offset, int device_num) | 将设备指针（可能由 omp_target_alloc 返回）映射到主机指针。 |
| int omp_target_disassociate_ptr(const void *ptr, int device_num) | 从主机指针中移除给定设备的关联指针。 |
| void *omp_get_mapped_ptr(const void *ptr, int device_num) | 返回与给定设备的主机指针关联的设备指针。 |

## 锁例程（Lock Routines）

使用这些例程来影响 OpenMP 锁。

<!-- ==== PAGE 687 ==== -->

| 函数 | 说明 |
| --- | --- |
| void omp_init_lock(omp_lock_t *lock) | 将锁初始化为未锁定状态。 |
| void omp_init_nest_lock(omp_nest_lock_t *lock) | 将嵌套锁初始化为未锁定状态。嵌套锁的嵌套计数设置为零。 |
| void omp_init_lock_with_hint(omp_lock_t *lock, omp_sync_hint_t hint) | 将锁初始化为未锁定状态，可选地根据 hint 选择特定的锁实现。可用提示请参阅 OpenMP 规范。 |
| void omp_init_nest_lock_with_hint(omp_nest_lock_t *lock, omp_sync_hint_t hint) | 将嵌套锁初始化为未锁定状态，可选地根据 hint 选择特定的锁实现。嵌套锁的嵌套计数设置为零。可用提示请参阅 OpenMP 规范。 |
| void omp_destroy_lock(omp_lock_t *lock) | 将锁的状态更改为未初始化。 |
| void omp_destroy_nest_lock(omp_nest_lock_t *lock) | 将嵌套锁的状态更改为未初始化。 |
| void omp_set_lock(omp_lock_t *lock) | 强制执行线程等待直到锁可用。当锁变为可用时，线程获得锁的所有权。 |
| void omp_set_nest_lock(omp_nest_lock_t *lock) | 强制执行线程等待直到嵌套锁可用。如果线程已经拥有该锁，则锁嵌套计数递增。 |
| void omp_unset_lock(omp_lock_t *lock) | 释放执行线程对锁的所有权。如果执行线程不拥有该锁，则行为未定义。 |
| void omp_unset_nest_lock(omp_nest_lock_t *lock) | 递减嵌套锁的嵌套计数，如果所得嵌套计数为零，则释放执行线程对嵌套锁的所有权。如果执行线程不拥有该嵌套锁，则行为未定义。 |
| int omp_test_lock(omp_lock_t *lock) | 尝试设置锁。如果成功，返回 TRUE，否则返回 FALSE。 |
| int omp_test_nest_lock(omp_nest_lock_t *lock) | 尝试设置嵌套锁。如果成功，返回嵌套计数，否则返回零。 |

## 计时例程（Timing Routines）

| 函数 | 说明 |
| --- | --- |
| double omp_get_wtime(void) | 返回等于相对于任意参考时间的已用挂钟时间（以秒为单位）的双精度值。参考时间在程序执行期间不会改变。 |
| double omp_get_wtick(void) | 返回等于连续时钟滴答之间秒数的双精度值。 |

## 事件例程（Event Routines）

| 函数 | 说明 |
| --- | --- |
| void omp_fulfill_event(omp_event_handle_t event) | 完成与事件句柄 event 关联的事件并销毁该事件。 |

<!-- ==== PAGE 688 ==== -->

## 互操作性例程（Interoperability Routines）

| 函数 | 说明 |
| --- | --- |
| int omp_get_num_interop_properties(const omp_interop_t interop) | 返回可用于互操作的实现定义属性的数量。可用于互操作的总属性数为返回值减去 omp_ipr_first。 |
| omp_intptr_t omp_get_interop_int(const omp_interop_t interop, omp_interop_property_t property_id, int *ret_code) | 返回所请求的整数属性（如果可用）；如果发生错误或没有可用值，则返回零。 |
| void *omp_get_interop_ptr(const omp_interop_t interop, omp_interop_property_t property_id, int *ret_code) | 返回所请求的指针属性（如果可用）；如果发生错误或没有可用值，则返回 NULL。 |
| const char *omp_get_interop_str(const omp_interop_t interop, omp_interop_property_t property_id, int *ret_code) | 以 C 字符串形式返回所请求的字符串属性（如果可用）；如果发生错误或没有可用值，则返回 NULL。 |
| const char *omp_get_interop_name(const omp_interop_t interop, omp_interop_property_t property_id) | 以 C 字符串形式返回由 property_id 标识的属性的名称。 |
| const char *omp_get_interop_type_desc(const omp_interop_t interop, omp_interop_property_t property_id) | 以人类可读的形式返回描述由 property_id 标识的属性类型的 C 字符串。 |
| const char *omp_get_interop_rc_desc(const omp_interop_t interop, omp_interop_rc_t ret_code) | 以人类可读的形式返回描述返回代码 ret_code 的 C 字符串。 |

<!-- ==== PAGE 689 ==== -->

## 内存管理例程（Memory Management Routines）

| 函数 | 说明 |
| --- | --- |
| omp_allocator_handle_t omp_init_allocator(omp_memspace_handle_t memspace, int ntraits, const omp_alloctrait_t traits[]) | 创建与 memspace 内存空间关联的新分配器，并返回其句柄。 |
| void omp_destroy_allocator(omp_allocator_handle_t allocator) | 释放用于实现分配器句柄的所有资源。 |
| void omp_set_default_allocator(omp_allocator_handle_t allocator) | 将默认内存分配器设置为供未指定分配器的分配调用、allocate 指令和 allocate 子句使用。 |
| omp_allocator_handle_t omp_get_default_allocator(void) | 返回默认内存分配器的句柄，供未指定分配器的分配调用、allocate 指令和 allocate 子句使用。 |
| void *omp_alloc(size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求分配 size 字节的内存。 |
| void *omp_aligned_alloc(size_t alignment, size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求分配 size 字节的内存。由 omp_aligned_alloc 分配的内存将按 malloc 要求的对齐、分配器的对齐特性（alignment trait）和对齐参数值三者中的最大值进行字节对齐。 |
| void omp_free(void *ptr, omp_allocator_handle_t allocator) | 释放 ptr 指向的内存。ptr 参数必须由 OpenMP 分配例程返回。 |
| void *omp_calloc(size_t nmemb, size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求为包含 nmemb 个元素、每个元素 size 字节的数组分配内存。 |
| void *omp_aligned_calloc(size_t alignment, size_t nmemb, size_t size, omp_allocator_handle_t allocator) | 从指定的内存分配器请求为包含 nmemb 个元素、每个元素 size 字节的数组分配内存。由 omp_aligned_calloc 分配的内存将按 malloc 要求的对齐、分配器的对齐属性和对齐参数值三者中的最大值进行字节对齐。 |
| void *omp_realloc(void *ptr, size_t size, omp_allocator_handle_t allocator, omp_allocator_handle_t free_allocator) | 释放 ptr 指向的内存，并从指定的内存分配器请求分配 size 字节的新内存。成功后，它返回指向已分配内存的指针，且新对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
