<!-- ==== PAGE 666 ==== -->


OpenMP* 支持（OpenMP* Support）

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
<!-- ==== PAGE 690 ==== -->


## 工具控制例程（Tool Control Routines）

| 函数 | 描述 |
| --- | --- |
| int omp_control_tool(int command, int modifier, void *arg) | 使程序能够向活动工具传递命令。 |

## 环境显示例程（Environment Display Routines）

| 函数 | 描述 |
| --- | --- |
| void omp_display_env(int verbose) | 显示 OpenMP 版本号以及与这些环境变量关联的 ICV 的初始值。 |

## 可在 GPU 上使用的设备运行时例程（Device Runtime Routines Available on GPU）

以下设备运行时例程在 CPU 和 GPU 上均可用。

- omp_get_device_num
- omp_get_max_threads
- omp_get_num_devices
- omp_get_num_procs
- omp_get_num_teams
- omp_get_num_threads
- omp_get_team_num
- omp_get_team_size
- omp_get_thread_limit
- omp_get_thread_num
- omp_in_parallel
- omp_is_initial_device

另请参阅
- Intel 对 OpenMP* 的扩展例程（Intel Extension Routines to OpenMP*）

<!-- ==== PAGE 691 ==== -->


## Intel® 编译器对 OpenMP* 的扩展例程（Intel® Compiler Extension Routines to OpenMP*）

Intel® 编译器实现以下例程组，作为对 OpenMP* 运行时库的扩展：

- 获取和设置执行环境
- 获取和设置并行线程的栈大小
- 内存分配
- 获取和设置吞吐量执行模式下线程的休眠时间
- 目标内存分配

本节所述的 Intel® 扩展例程可用于低级调优，以验证库代码和应用程序是否按预期运行。这些例程通常不被其他符合 OpenMP 标准的编译器识别，这可能导致在其他编译器中链接阶段失败。要执行这些 OpenMP 例程，请使用 /Qopenmp-stubs（Windows*）或 -qopenmp-stubs（Linux*）选项。

在大多数情况下，可以使用环境变量代替扩展库例程。例如，可以使用 OMP_STACKSIZE 环境变量而不是 kmp_set_stacksize_s() 库例程来设置并行线程的栈大小。

**注意：** 对 Intel 扩展例程的运行时调用优先于相应的环境变量设置。

### 执行环境（Execution Environment）

| 函数 | 描述 |
| --- | --- |
| void kmp_set_defaults(char const *) | 设置 OpenMP 环境变量，定义为参数中以 "\|" 分隔的变量列表。 |
| void kmp_set_library_throughput(void) | 将执行模式设置为吞吐量（throughput），这是默认模式。允许应用程序确定运行时环境。适用于多用户环境。 |
| void kmp_set_library_turnaround(void) | 将执行模式设置为周转（turnaround）。适用于专用并行（单用户）环境。 |
| void kmp_set_library_serial(void) | 将执行模式设置为串行（serial）。 |
| void kmp_set_library(int) | 设置由传递给函数的值指示的执行模式。有效值为：<br>• 1：串行模式。<br>• 2：周转模式。<br>• 3：吞吐量模式。<br>在执行第一个并行区域之前调用此例程。 |
| int kmp_get_library(void) | 返回与当前执行模式对应的值：<br>• 1：串行模式。<br>• 2：周转模式。<br>• 3：吞吐量模式。 |

### 栈大小（Stack Size）

| 函数 | 描述 |
| --- | --- |
| size_t kmp_get_stacksize_s(void) | 返回将为每个并行线程分配用作其私有栈的字节数。该值可以在第一个并行区域之前通过 kmp_set_stacksize_s() 例程或通过 KMP_STACKSIZE 环境变量更改。 |
| int kmp_get_stacksize(void) | 仅为向后兼容而提供。请使用 kmp_get_stacksize_s() 例程以兼容不同系列的 Intel 处理器。 |
| void kmp_set_stacksize_s(size_tsize) | 将为每个并行线程分配用作其私有栈的字节数设置为 size。该值也可以通过 KMP_STACKSIZE 环境变量设置。为了使 kmp_set_stacksize_s() 生效，必须在程序中第一个（动态执行的）并行区域开始之前调用它。 |
| void kmp_set_stacksize(int size) | 仅为向后兼容而提供。请使用 kmp_set_stacksize_s() 以兼容不同系列的 Intel® 处理器。 |

<!-- ==== PAGE 692 ==== -->


### 内存分配（Memory Allocation）

Intel® 编译器实现一组内存分配例程作为对 OpenMP 运行时库的扩展，使线程能够从每个线程本地的堆中分配内存。这些例程包括：kmp_malloc()、kmp_calloc() 和 kmp_realloc()。

由这些例程分配的内存也必须由 kmp_free() 例程释放。虽然你可以在一个线程中分配内存，然后在另一个线程中释放该内存，但这种操作模式会带来轻微的性能损失。

| 函数 | 描述 |
| --- | --- |
| void* kmp_malloc(size_t size) | 从线程本地堆分配 size 字节的内存块。 |
| void* kmp_calloc(size_t nelem, size_t elsize) | 从线程本地堆分配包含 nelem 个元素、每个元素大小为 elsize 的数组。 |
| void* kmp_realloc(void* ptr, size_t size) | 从线程本地堆重新分配地址为 ptr、大小为 size 字节的内存块。 |
| void* kmp_free(void* ptr) | 从线程本地堆释放地址为 ptr 的内存块。<br>该内存必须先前已使用 kmp_malloc()、kmp_calloc() 或 kmp_realloc() 分配。 |

### 线程休眠时间（Thread Sleep Time）

在吞吐量 OpenMP* 支持库中，线程在并行区域结束时等待新的并行工作，然后在指定时间段之后休眠。此时间间隔可以通过 KMP_BLOCKTIME 环境变量或 kmp_set_blocktime() 函数设置。

| 函数 | 描述 |
| --- | --- |
| int kmp_get_blocktime(void) | 返回线程在完成并行区域的执行后、休眠前应等待的毫秒数，该值由 KMP_BLOCKTIME 环境变量或 kmp_set_blocktime() 设置。 |
| void kmp_set_blocktime(int msec) | 设置线程在完成并行区域的执行后、休眠前应等待的毫秒数。此例程影响调用线程以及由调用线程形成的任何 OpenMP 团队线程的阻塞时间（block time）设置。该例程不影响任何其他线程的阻塞时间。 |

<!-- ==== PAGE 693 ==== -->


### 目标内存分配（Target Memory Allocation）

| 函数 | 描述 |
| --- | --- |
| void *omp_target_alloc_host(size_t size, int device_num) | 返回在主机内存中分配的、长度为 size 字节的存储位置的地址。同一指针可用于在主机和所有受支持的设备上访问该内存。如果分配不成功，则返回空指针。 |
| void *omp_target_alloc_device(size_t size, int device_num) | 返回长度为 size 字节的存储分配的地址。设备分配由 device_num 指定的设备拥有，位于该设备的设备内存中（如果存在）。通常，该分配只能由该设备访问，但可以复制到其他设备或主机分配的内存中。如果分配不成功，则返回空指针。 |
| void *omp_target_alloc_shared(size_t size, int device_num) | 返回长度为 size 字节的存储分配的地址。同一指针可用于在主机和指定设备上访问该内存。共享分配由主机和指定设备共享，并设计为在主机和设备之间迁移。如果分配不成功，则返回空指针。 |
| void *ompx_target_realloc(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存只能由指定设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_realloc_host(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存可由主机和所有受支持的设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_realloc_device(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存只能由指定设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_realloc_shared(void *ptr, size_t size, int device_num) | 释放 ptr 指定的设备内存，并为给定设备 device_num 分配指定大小（size 字节）的新设备内存。返回的内存可由主机和指定设备访问。新内存对象的内容与释放前旧对象的内容相同，范围以旧分配大小和 size 参数中的较小值为限。 |
| void *ompx_target_aligned_alloc(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存只能由指定设备访问。 |
| void *ompx_target_aligned_alloc_host(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存可由主机和所有受支持的设备访问。 |
| void *ompx_target_aligned_alloc_device(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存只能由指定设备访问。 |
| void *ompx_target_aligned_alloc_shared(size_t alignment, size_t size, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐的设备内存。返回的内存可由主机和指定设备访问。 |
| void *ompx_target_aligned_alloc_shared_with_hint(size_t align, size_t size, int access_hint, int device_num) | 为指定设备 device_num 分配与指定对齐参数 align 对齐、并带有指定 access_hint 的设备内存。返回的内存可由主机和指定设备访问。access_hint 允许使用以下命名常量：<br>• ompx_mem_hint_read_mostly<br>• ompx_mem_hint_prefer_device<br>• ompx_mem_hint_non_atomic_mostly<br>• ompx_mem_hint_cached<br>• ompx_mem_hint_uncached |

<!-- ==== PAGE 694 ==== -->


### 目标卸载（Target Offload）

| 函数 | 描述 |
| --- | --- |
| int ompx_get_device_info(int devce_num, int info_id, size_t info_size, void *info_value, size_t *info_size_ret) | 返回 device_num 设备上 info_id 所请求的设备信息，结果放入返回参数 info_value 中。当 info_value 为 NULL 且 info_size 为 0 时，该函数在 info_size_ret 中返回所请求信息的正确大小。如果查询成功，函数返回零，否则返回非零值。以下列表显示了 info_id 允许的命名常量、它们预期的数据类型以及信息的简短描述。如果所请求的设备信息在后端不可用，该函数将失败并返回非零值：<br>• ompx_devinfo_ccs_id：int32_t：如果设备支持，则为计算命令流（CCS）ID。<br>• ompx_devinfo_eu_simd_width：uint32_t：物理 EU SIMD 宽度。<br>• ompx_devinfo_eus_per_subslice：uint32_t：每个子片（sub-slice）的 EU 数量。<br>• ompx_devinfo_global_mem_cache_size：uint64_t：缓存大小（字节）。<br>• ompx_devinfo_global_mem_size：uint64_t：设备可用的总内存大小（字节）。<br>• ompx_devinfo_local_mem_size：uint32_t：每个组的最大共享本地内存（字节）。<br>• ompx_devinfo_max_clock_frequency：uint32_t：最大时钟频率（MHz）。<br>• ompx_devinfo_max_mem_alloc_size：size_t：最大内存分配大小（字节）。<br>• ompx_devinfo_name：char *：设备名称。<br>• ompx_devinfo_num_eus：uint32_t：EU 总数。<br>• ompx_devinfo_num_slices：uint32_t：片（slice）的数量。<br>• ompx_devinfo_num_threads_per_eu：uint32_t：每个 EU 的线程数。<br>• ompx_devinfo_pci_id：uint32_t：来自 PCI 配置的设备 ID。<br>• ompx_devinfo_plugin_name：char *：卸载后端（offload backend）的名称。<br>• ompx_devinfo_subslices_per_slice：uint32_t：每个片的子片数量。<br>• ompx_devinfo_tile_id：int32_t：如果设备支持，则为瓦片（tile）ID。 |
| int ompx_get_num_subdevices(int device_num, int level) | 返回指定设备 ID（device_num）在给定级别（level）上支持的子设备（subdevice）数量。 |
| int ompx_target_register_host_pointer(void *ptr, size_t size, int device_num) | 注册指定的主机指针 ptr，以便在 ptr 与为 device_num 分配的设备指针之间进行高效的内存复制。如果成功，函数返回非零值，否则返回零。<br>**注意：** 此功能仅适用于 Linux。 |
| void ompx_target_unregister_host_pointer(void *ptr, int device_num) | 注销指定的主机指针 ptr。<br>**注意：** 此功能仅适用于 Linux。 |
| int ompx_target_prefetch_shared_mem(size_t num_ptrs, void **ptrs, size_t *sizes, int device_num) | 在设备 device_num 上预取指针列表（num_ptrs 和 ptrs）中指定的共享内存。如果成功，函数返回零，否则返回非零值。 |
| int ompx_get_device_from_ptr(const void *ptr) | 返回指定设备指针 ptr 分配所在的 OpenMP 设备编号。如果成功，函数返回有效的 OpenMP 设备编号，否则返回负数。 |

另请参阅
- openmp-stubs、Qopenmp-stubs 编译器选项
- OpenMP* 运行时库例程（OpenMP* Runtime Library Routines）
- OpenMP* 支持库（OpenMP* Support Libraries）

<!-- ==== PAGE 695 ==== -->


## OpenMP* 支持库（OpenMP* Support Libraries）

Intel® oneAPI DPC++/C++ 编译器为 OpenMP* 提供支持库。有几种库：

- 性能（Performance）：支持并行的 OpenMP 执行。
- 桩（Stubs）：支持 OpenMP 应用程序的串行执行。

每种库在 Linux* 操作系统上均可用于动态链接和静态链接。在 Windows* 操作系统上仅支持动态链接。

### 性能库（Performance Libraries）

要使用这些库，请指定 /Qopenmp（Windows*）或 -qopenmp（Linux*）选项。

使用 OpenMP 的选项适用于 Intel® 和非 Intel 微处理器，但这些选项在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。可能在 Intel® 微处理器上与非 Intel 微处理器上表现不同的主要、用户可见的 OpenMP 构造和功能列表包括：锁（内部和用户可见）、SINGLE 构造、屏障（显式和隐式）、并行循环调度、归约（reduction）、内存分配以及线程亲和性和绑定。

| 操作系统 | 动态链接 | 静态链接 |
| --- | --- | --- |
| Linux | libiomp5.so | libiomp5.a |
| Windows | libiomp5md.lib、libiomp5md.dll | 无 |

OpenMP 支持库中的许多例程在 Intel® 微处理器上比在非 Intel 微处理器上优化程度更高。

### 桩库（Stubs Libraries）

要使用这些库，请指定 /Qopenmp-stubs（Windows*）或 -qopenmp-stubs（Linux*）选项。这些选项允许你以串行模式编译 OpenMP 应用程序，并为 OpenMP 例程和扩展的 Intel 专用例程提供桩（stub）。

| 操作系统 | 动态链接 | 静态链接 |
| --- | --- | --- |
| Linux | libiompstubs5.so | libiompstubs5.a |
| Windows | libiompstubs5md.lib、libiompstubs5md.dll | 无 |

<!-- ==== PAGE 696 ==== -->


### 执行模式（Execution Modes）

编译器使你能够在运行时指定的不同执行模式下运行应用程序；这些库支持周转（turnaround）、吞吐量（throughput）和串行（serial）模式。使用 KMP_LIBRARY 环境变量在运行时选择模式。

| 模式 | 描述 |
| --- | --- |
| throughput（默认） | 吞吐量模式允许程序让出给其他正在运行的程序，并调整资源使用，以便在动态环境中高效执行。<br>在并行机器负载不恒定或作业流不可预测的多用户环境中，设计并调整为吞吐量可能更好。这可以最大限度地缩短同时运行多个作业的总时间。在此模式下，工作线程在等待更多并行工作时让出给其他线程。<br>完成并行区域的执行后，线程等待新的并行工作可用。经过一定时间后，它们停止等待并休眠。在更多并行工作可用之前，休眠允许处理器和资源被并行区域之间可能执行的非 OpenMP 线程代码或其他应用程序用于其他工作。<br>休眠前等待的时间量由 KMP_BLOCKTIME 环境变量或 kmp_set_blocktime() 函数设置。<br>如果你的应用程序包含在并行区域之间执行的非 OpenMP 线程代码，较小的 blocktime 值可能会提供更好的整体性能。如果线程仅保留用于 OpenMP 执行，则较大的 blocktime 值可能更合适，但可能会损害其他并发运行的 OpenMP 或线程应用程序。 |
| turnaround | 周转模式旨在保持并行计算中涉及的所有处理器处于活动状态，从而最小化单个作业的执行时间。在此模式下，工作线程主动等待更多并行工作，而不让出给其他线程（尽管它们仍受 KMP_BLOCKTIME 控制）。<br>在专用（批处理或单用户）并行环境中，所有处理器在整个运行期间都独占分配给程序，持续有效地使用所有处理器最为重要。<br>**注意：** 避免过度分配系统资源。如果指定了太多线程，或运行时可用处理器太少，就可能出现这种情况。<br>如果系统资源过度分配，此模式将导致性能不佳。如果发生这种情况，请使用吞吐量模式。 |
| serial | 串行模式强制并行应用程序作为单个线程运行。 |

另请参阅
- qopenmp、Qopenmp 编译器选项
- qopenmp-stubs、Qopenmp-stubs 编译器选项
- 受支持的环境变量（Supported Environment Variables）

<!-- ==== PAGE 697 ==== -->


### 使用 OpenMP* 库（Use the OpenMP* Libraries）

本节介绍从命令行设置和使用 OpenMP* 库所需的步骤。在 Windows 系统上，你还可以在 Microsoft Visual Studio* 开发环境中构建使用 OpenMP 库编译的应用程序。

有关 OpenMP 库使用的选项和库列表，请参阅 OpenMP 支持库（OpenMP Support Libraries）。

#### 设置环境（Set Up Environment）

设置你的环境以访问编译器，确保在链接期间可以获得相应的 OpenMP 库。

**Linux**

在 Linux 系统上，你可以 source 相应的脚本文件（setvars 文件）。

**Windows**

在 Windows 系统上，你可以执行相应的批处理（.bat）文件，或使用编译器程序文件夹中随附的、已设置好环境的命令行窗口。

在编译期间，确保编译时使用的 omp.h 版本是该编译器提供的版本。例如，使用 GCC 编译时，请使用 GCC 提供的 omp.h。

**注意：** 请注意，使用 GCC 或 Microsoft 编译器时，你可能无意中使用不适当的头文件或模块文件。为避免这种情况，请将头文件或模块文件复制到单独的目录中，并使用 -I 选项将其放入适当的包含路径。

如果程序使用的数据结构或类包含在 omp.h 文件中定义的数据类型成员，则使用这些数据结构的源文件都应使用相同的 omp.h 文件编译。

<!-- ==== PAGE 698 ==== -->


#### Linux 示例（Linux Examples）

本节展示在 Linux 上从命令行使用 Intel® oneAPI DPC++/C++ 编译器使用 OpenMP 的几个示例。

##### 编译并链接 OpenMP 库（Compile and Link OpenMP Libraries）

你可以使用 -qopenmp 选项通过一条命令编译应用程序并链接 Intel OpenMP 库。例如：

```
icpx -qopenmp hello.cpp
```

默认情况下，Intel® oneAPI DPC++/C++ 编译器对 OpenMP 库执行动态链接。要执行静态链接（不推荐），请添加选项 -qopenmp-link=static。选项 -qopenmp-link 控制链接器在 Linux 系统上使用静态还是动态 OpenMP 库（默认为 -qopenmp-link=dynamic）。有关动态和静态 OpenMP 库的更多信息，请参阅 OpenMP 支持库（OpenMP Support Libraries）。

##### 链接使用 GCC 或 Intel® oneAPI DPC++/C++ 编译器编译的 OpenMP 目标文件（Link OpenMP Object Files Compiled with GCC or Intel® oneAPI DPC++/C++ Compiler）

你可以将 icx/icpx 编译器与 gcc/g++ 编译器一起使用来编译应用程序的各个部分，并创建随后可以链接的目标文件（对象级互操作性）。

使用 gcc 或 g++ 编译器将应用程序与 Intel oneAPI DPC++/C++ 编译器 OpenMP 兼容库链接时，需要指定以下内容：

- 使用 -l 选项指定 Intel OpenMP 库名称
- 使用 -l 选项指定 Linux pthread 库
- 使用 -L 选项指定安装 Intel oneAPI DPC++/C++ 编译器的 Intel 库的路径

例如：

1. 使用 gcc 编译 foo.c 和 bar.c，并使用 -fopenmp 选项启用 OpenMP 支持：

```
gcc -fopenmp -c foo.c bar.c
```

选项 -c 在此步骤中防止链接。

2. 使用 gcc 编译器将应用程序目标代码与 Intel OpenMP 库链接：

```
gcc foo.o bar.o -liomp5 -lpthread -L<install_dir>/lib
```

其中 <install_dir> 是已安装 Intel OpenMP 库的位置。

或者，你可以使用 Intel oneAPI DPC++/C++ 编译器链接应用程序，这样就不需要指定 gcc -liomp5 选项、-L 选项和 -lpthread 选项。

例如：

1. 使用 gcc 编译 foo.c，并使用 gcc -fopenmp 选项启用 OpenMP：

```
gcc -fopenmp -c foo.c
```

<!-- ==== PAGE 699 ==== -->


2. 使用 icx 编译 bar.c，并使用 -qopenmp 选项启用 OpenMP：

```
icx -qopenmp -c bar.c
```

3. 使用 icx 编译器将生成的应用程序目标代码与 Intel OpenMP 库链接：

```
icx -qopenmp foo.o bar.o
```

##### 链接混合 C/C++ 与 Fortran 目标文件（Link Mixed C/C++ and Fortran Object Files）

你可以混用 C/C++ 和 Fortran 目标文件，并使用 GNU、GCC 或 Intel oneAPI DPC++/C++ 编译器链接 Intel OpenMP 库。

此示例展示使用 Intel oneAPI DPC++/C++ 编译器链接的混合 C 和 Fortran 源文件。考虑混合源文件 ibar.c、gbar.c 和 foo.f，其中主程序包含在 ibar.c 中：

1. 使用 icx 编译器编译 ibar.c：

```
icx -qopenmp -c ibar.c
```

2. 使用 gcc 编译器编译 gbar.c：

```
gcc -fopenmp -c gbar.c
```

3. 使用 ifx 编译器编译 foo.f：

```
ifx -qopenmp -c foo.f
```

4. 使用 icx 编译器链接生成的目标文件：

```
icx -qopenmp foo.o ibar.o gbar.o
```

如果主程序包含在 Fortran 文件 foo.f 中，则链接步骤必须由 ifx 编译器执行。

**注意：** 不要混用（Intel 编译器）创建的目标文件与 GNU Fortran 编译器（gfortran）创建的目标文件；相反，应使用 ifx 重新编译所有 Fortran 源文件，或使用 GNU Fortran 编译器重新编译所有 Fortran 源文件。GNU Fortran 编译器仅适用于 Linux 操作系统。

使用 GNU gfortran 编译器将应用程序与 Intel oneAPI DPC++/C++ 编译器 OpenMP 兼容库链接时，需要指定以下内容：

- 使用 -l 选项指定 Intel® OpenMP 兼容库名称和 Intel®irc 库
- 使用 -l 选项指定 Linux pthread 库
- 使用 -L 选项指定安装 Intel oneAPI DPC++/C++ 编译器的 Intel® 库的路径

不需要在链接行上指定 -fopenmp 选项。

<!-- ==== PAGE 700 ==== -->


例如，考虑混合源文件 ibar.c、gbar.c 和 foo.f：

1. 使用 icx 编译器编译 ibar.c：

```
icx -qopenmp -c ibar.c
```

2. 使用 GCC 编译器编译 gbar.c：

```
gcc -fopenmp -c gbar.c
```

3. 使用 gfortran 编译器编译 foo.f：

```
gfortran -fopenmp -c foo.f
```

4. 使用 gfortran 编译器将应用程序目标代码与 Intel OpenMP 库链接。链接命令中不需要指定 -fopenmp 选项：

组件目录布局示例：

```
gfortran foo.o ibar.o gbar.o -lirc -liomp5 -lpthread -lc -L<install_dir>/lib
```

统一目录布局示例：

```
gfortran foo.o ibar.o gbar.o -lirc -liomp5 -lpthread -lc -L<install_dir>/<toolkit_version>/lib
```

其中 <install_dir> 是已安装 Intel OpenMP 库的位置。

或者，你可以使用 Intel oneAPI DPC++/C++ 编译器链接应用程序目标代码，但需要在链接步骤中使用 -l 选项传递多个 gfortran 库。

此示例展示使用 icx 编译器链接的混合 C 和 GNU Fortran 源文件。考虑混合源文件 ibar.c 和 foo.f：

1. 使用 icx 编译器编译 C 源文件：

```
icx -qopenmp -c ibar.c
```

2. 使用 gfortran 编译 GNU Fortran 源文件：

```
gfortran -fopenmp -c foo.f
```

3. 使用 icx 链接生成的目标文件，并使用 -l 选项传递所需的 gfortran 库：

```
icx -qopenmp foo.o ibar.o -lgfortran -L<install_dir_of_gfortran_libraries>
```

<!-- ==== PAGE 701 ==== -->


#### Windows 示例（Windows Examples）

本节展示在 Windows 上从命令行使用 Intel® C++ 编译器使用 OpenMP 的几个示例。

##### 编译并链接 OpenMP 库（Compile and Link OpenMP Libraries）

你可以使用 /Qopenmp 选项通过一条命令编译应用程序并链接兼容库。默认情况下，Intel oneAPI DPC++/C++ 编译器对 OpenMP 库执行动态链接。

例如，要使用 Intel® C++ 编译器编译源文件 hello.cpp 并链接兼容库：

```
icx /MD /Qopenmp hello.cpp
```

使用 Microsoft Visual C++ 编译器时，应使用 Intel® OpenMP 兼容库链接。你需要避免链接 Microsoft OpenMP 运行时库（vcomp），并使用 /link 选项显式传递 Intel® OpenMP 兼容库名称作为链接器选项。例如：

```
cl /MD /openmp hello.cpp /link /nodefaultlib:vcomp libiomp5md.lib
```

##### 混用 Visual C++ 编译器或 Intel oneAPI DPC++/C++ 编译器编译的 OpenMP 目标文件（Mix OpenMP Object Files Compiled with Visual C++ Compiler or Intel oneAPI DPC++/C++ Compiler）

你可以将 Intel oneAPI DPC++/C++ 编译器与 Visual C++ 编译器一起使用来编译应用程序的各个部分，并创建随后可以链接的目标文件（对象级互操作性）。

例如：

1. 使用 Visual C++ 编译器编译 f1.c 和 f2.c，并使用 /openmp 选项启用 OpenMP 支持：

```
cl /MD /openmp /c f1.c f2.c
```

/c 在此步骤中防止链接。

2. 使用 icx 编译器编译 f3.c 和 f4.c，并使用 /Qopenmp 选项启用 OpenMP 支持：

```
icx /MD /Qopenmp /c f3.c f4.c
```

<!-- ==== PAGE 702 ==== -->


3. 使用 icx 编译器将生成的应用程序目标代码与 Intel C++ 编译器 OpenMP 库链接：

```
icx /MD /Qopenmp f1.obj f2.obj f3.obj f4.obj /Feapp /link /nodefaultlib:vcomp
```

/Fe 指定生成的可执行文件名。

或者，使用 Visual C++ 链接器将应用程序目标代码与兼容库 libiomp5md.lib 链接：

```
link f1.obj f2.obj f3.obj f4.obj /out:app.exe /nodefaultlib:vcomp libiomp5md.lib
```

##### 从 Visual Studio 使用 Intel OpenMP 库（Use Intel OpenMP Libraries from Visual Studio）

在 Windows 上运行时，你可以在 Visual C++ Visual Studio 开发环境中进行某些更改，以使用 Intel oneAPI DPC++/C++ 编译器和 Visual C++ 创建使用 Intel OpenMP 库的应用程序。

设置项目属性页（Property Pages）以指示 Intel OpenMP 运行时库位置：

1. 从主菜单打开项目的属性页：项目 > 属性（Project > Properties）（或右键单击项目名称并选择属性（Properties））。
2. 选择配置属性 > 链接器 > 常规 > 附加库目录（Configuration Properties > Linker > General > Additional Library Directories）。
3. 输入 Intel® 提供的编译器库的路径。例如：

```
<Intel_compiler_installation_path>\<version>\lib
```

在运行时使 Intel OpenMP 动态运行时库可访问；你必须指定相应的路径：

1. 从主菜单打开项目的属性页：项目 > 属性（Project > Properties）（或右键单击项目名称并选择属性（Properties））。
2. 选择配置属性 > 调试 > 环境（Configuration Properties > Debugging > Environment）。
3. 输入 Intel® 提供的编译器库的路径。例如：

```
C:\Program Files (x86)\Common Files\intel\Shared Libraries
```

将 Intel OpenMP 运行时库名称添加到链接器选项，并排除默认的 Microsoft OpenMP 运行时库：

1. 从主菜单打开项目的属性页：项目 > 属性（Project > Properties）（或右键单击项目名称并选择属性（Properties））。
2. 选择配置属性 > 链接器 > 命令行 > 附加选项（Configuration Properties > Linker > Command Line > Additional Options）。
3. 输入 OpenMP 库名称和 Visual C++ 链接器选项 /nodefaultlib:vcomp libiomp5md.lib。

另请参阅
- qopenmp、Qopenmp 编译器选项
- 使用 IPO（Using IPO）
- OpenMP 支持库（OpenMP Support Libraries）
- qopenmp-link、Qopenmp-link 编译器选项

<!-- ==== PAGE 703 ==== -->


## 线程亲和性接口（Thread Affinity Interface）

Intel® 运行时库能够将 OpenMP* 线程绑定到物理处理单元。该接口使用 KMP_AFFINITY 环境变量控制。根据系统（机器）拓扑、应用程序和操作系统的不同，线程亲和性可能对应用程序速度产生巨大影响。

线程亲和性将某些线程（虚拟执行单元）的执行限制在多处理器计算机中物理处理单元的子集上。根据机器的拓扑，线程亲和性可能对程序的执行速度产生巨大影响。

线程亲和性在 Windows* 系统以及内核支持线程亲和性的 Linux* 系统版本上受支持。

Intel OpenMP 运行时库能够将 OpenMP 线程绑定到物理处理单元。有三种类型的接口可用于指定此绑定，统称为 Intel OpenMP 线程亲和性接口（Intel OpenMP Thread Affinity Interface）：

- 高级亲和性接口（high-level affinity interface）使用环境变量确定机器拓扑，并根据 OpenMP 线程在机器中的物理位置将其分配给处理器。此接口完全由 KMP_AFFINITY 环境变量控制。
- 中级亲和性接口（mid-level affinity interface）使用环境变量显式指定哪些处理器（以整数 ID 标记）绑定到 OpenMP 线程。此接口与 GCC* GOMP_CPU_AFFINITY 环境变量兼容，但也可以使用 KMP_AFFINITY 环境变量调用。GOMP_CPU_AFFINITY 环境变量仅在 Linux 系统上受支持，但 Windows 或 Linux 系统上的用户可以使用 KMP_AFFINITY 环境变量提供的类似功能。
- 低级亲和性接口（low-level affinity interface）使用 API 使 OpenMP 线程能够调用 OpenMP 运行时库，以显式指定它们要在其上运行的处理器集合。此接口在性质上类似于 Linux 系统上的 sched_setaffinity 及相关函数，或 Windows 系统上的 SetThreadAffinityMask 及相关函数。

此外，你可以指定 KMP_AFFINITY 环境变量的某些选项以影响低级 API 接口的行为。例如，你可以将 KMP_AFFINITY 的亲和性类型设置为 disabled，这会禁用低级亲和性接口；或者你可以使用 KMP_AFFINITY 或 GOMP_CPU_AFFINITY 环境变量设置初始亲和性掩码，然后通过低级 API 接口检索该掩码。

本节使用以下术语：

- 机器上处理元素的总数称为操作系统线程上下文（OS thread context）的数量。
- 每个处理元素称为操作系统处理器（Operating System processor，OS proc）。
- 每个 OS 处理器都有一个与之关联的唯一整数标识符，称为 OS proc ID。
- 术语封装（package）指单核或多核处理器芯片。
- 术语 OpenMP 全局线程 ID（Global Thread ID，GTID）指唯一标识 Intel OpenMP 运行时库已知的所有线程的整数。首先初始化库的线程被赋予 GTID 0。在正常情况下，所有其他线程都由库创建，且没有嵌套并行时，将创建 nthreads-var - 1 个新线程，其 GTID 范围为 1 到 ntheads-var - 1，每个线程的 GTID 等于函数 omp_get_thread_num() 返回的 OpenMP 线程编号。

高级和中级接口严重依赖此概念。因此，它们在包含嵌套并行的程序中的实用性有限。低级接口不使用 GTID 概念，可用于包含任意数量并行级别的程序。

某些环境变量在 Intel® 微处理器和非 Intel 微处理器上均可用，但在 Intel® 微处理器上执行的优化可能多于在非 Intel 微处理器上执行的优化。

### KMP_AFFINITY 环境变量（The KMP_AFFINITY Environment Variable）

**注意：** 必须在第一个并行区域之前，或某些 API 调用（包括 omp_get_max_threads()、omp_get_num_procs() 以及下文低级亲和性 API（Low Level Affinity API）中所述的任何亲和性 API 调用）之前设置 KMP_AFFINITY 环境变量。

KMP_AFFINITY 环境变量使用以下一般语法：

```
KMP_AFFINITY=[<modifier>,...]<type>[,<permute>][,<offset>]
```

例如，要列出机器拓扑映射，请指定 KMP_AFFINITY=verbose,none，使用 verbose 修饰符和 none 类型。

下表描述了支持的特定参数。

| 参数 | 默认值 | 描述 |
| --- | --- | --- |
| modifier | noverbose、respect、granularity=core | 可选。由关键字和说明符组成的字符串。<br>• granularity=<specifier> 接受以下说明符：fine、thread、core、tile、die、module、l1_cache、l2_cache、l3_cache、node（也可使用 numa_domain）、group 和 socket<br>• norespect<br>• noverbose<br>• nowarnings<br>• noreset<br>• proclist={<proc-list>}<br>• respect<br>• verbose<br>• warnings<br>• reset<br><proc-list> 的语法在中级亲和性接口（mid-level affinity interface）中说明。<br>注意：在具有多个处理器组的 Windows 系统上，当进程亲和性掩码等于单个处理器组（Windows 上的默认设置）时，假定使用 norespect 亲和性修饰符。否则，使用 respect 亲和性修饰符。 |
| type | none | 必需字符串。指示要使用的线程亲和性。<br>• balanced<br>• compact<br>• disabled<br>• explicit<br>• none<br>• scatter<br>• logical（已弃用；改用 compact，但不带任何 permute 值）<br>• physical（已弃用；改用 scatter，可能带 offset 值）<br>logical 和 physical 类型已弃用，但为向后兼容仍受支持。 |
| permute | 0 | 可选。正整数。对 explicit、none 或 disabled 类型值无效。 |
| offset | 0 | 可选。正整数。对 explicit、none 或 disabled 类型值无效。 |

<!-- ==== PAGE 704 ==== -->


### 亲和性类型（Affinity Types）

类型（type）是唯一必需的参数。

**type = none（默认）**

不将 OpenMP 线程绑定到特定的线程上下文；但是，如果操作系统支持亲和性，编译器仍使用 OpenMP 线程亲和性接口确定机器拓扑。指定 KMP_AFFINITY=verbose,none 以列出机器拓扑映射。

**type = balanced**

将线程放置到单独的核上，直到所有核都至少有一个线程，类似于 scatter 类型。但是，当运行时必须在同一核上使用多个硬件线程上下文时，balanced 类型确保 OpenMP 线程编号彼此接近，而 scatter 不会这样做。此亲和性类型仅在单插槽系统上受 CPU 支持。

**注意：** OpenMP* 环境变量 OMP_PROC_BIND=spread 类似于 KMP_AFFINITY=balanced，并且在所有平台上都可用，包括多插槽 CPU 系统。

**type = compact**

指定 compact 会将 OpenMP 线程 <n>+1 分配给尽可能靠近放置第 <n> 个 OpenMP 线程的线程上下文的空闲线程上下文。例如，在拓扑映射中，节点离根越近，该节点在排序线程时的重要性就越大。

**type = disabled**

指定 disabled 会完全禁用线程亲和性接口。这迫使 OpenMP 运行时库的行为如同操作系统不支持亲和性接口一样。这包括低级 API 接口，例如 kmp_set_affinity 和 kmp_get_affinity，它们不起作用并将返回非零错误代码。

**type = explicit**

指定 explicit 会将 OpenMP 线程分配给通过使用 proclist= 修饰符显式指定的 OS proc ID 列表，此修饰符是此亲和性类型所必需的。请参阅显式指定 OS 处理器 ID（GOMP_CPU_AFFINITY、KMP_AFFINITY）。

**type = scatter**

指定 scatter 会将线程尽可能均匀地分布在整个系统上。scatter 与 compact 相反；因此在机器拓扑映射中排序时，节点的叶子最重要。

**已弃用的类型：logical 和 physical**

类型 logical 和 physical 已弃用，并可能在未来的版本中不再受支持。两者都为向后兼容提供支持。

对于 logical 和 physical 亲和性类型，单个尾随整数被解释为 offset（偏移）说明符，而不是 permute（置换）说明符。相比之下，对于 compact 和 scatter 类型，单个尾随整数被解释为 permute 说明符。

- 指定 logical 会将 OpenMP 线程分配到连续的逻辑处理器，这些处理器也称为硬件线程上下文。该类型等同于 compact，但不允许使用 permute 说明符。因此，KMP_AFFINITY=logical,n 等同于 KMP_AFFINITY=compact,0,n（无论是否存在 granularity=fine 修饰符，此等同关系均成立）。
- 指定 physical 会将线程分配到连续的物理处理器（核）。对于每个核只有一个线程上下文的系统，该类型等同于 logical。对于每个核存在多个线程上下文的系统，physical 等同于 permute 说明符为 1 的 compact；即 KMP_AFFINITY=physical,n 等同于 KMP_AFFINITY=compact,1,n（无论是否存在 granularity=fine 修饰符，此等同关系均成立）。

这种等同关系意味着当编译器对映射进行排序时，应将机器拓扑映射的最内层级别置换到最外层，大概就是线程上下文级别。此类型不支持 permute 说明符。

#### compact 与 scatter 类型示例（Examples of Types compact and scatter）

下图说明了具有两个处理器的机器的拓扑，每个处理器有两个核；此外，每个核都启用了 Intel® 超线程技术（Intel® Hyper-Threading Technology，Intel® HT Technology）。

下图还说明了在指定 KMP_AFFINITY=granularity=fine,compact 时 OpenMP 线程到硬件线程上下文的绑定。

<!-- ==== PAGE 705 ==== -->


在如上图所示的同一系统上指定 scatter，OpenMP 线程将被分配如下图所示的线程上下文，该图显示了指定 KMP_AFFINITY=granularity=fine,scatter 的结果。

#### permute 与 offset 组合（permute and offset Combinations）

对于 compact 和 scatter，都允许使用 permute 和 offset；但是，如果你只指定一个整数，编译器会将该值解释为 permute 说明符。permute 和 offset 的默认值都为 0。

permute 说明符控制在对机器拓扑映射排序时哪些级别最重要。permute 的值强制映射使指定数量的最重要级别变为最不重要，并反转重要性顺序。树的根节点不被视为排序操作的单独级别。

offset 说明符指示线程分配的起始位置。

下图说明了指定 KMP_AFFINITY=granularity=fine,compact,0,5 的结果。

考虑上一个示例中的硬件配置，运行一个在循环连续迭代之间表现出数据共享的 OpenMP 应用程序。因此，我们希望连续的线程绑定在一起，就像使用 KMP_AFFINITY=compact 那样，以便最大限度地减少通信开销、缓存行失效开销和页面抖动。

<!-- ==== PAGE 706 ==== -->


现在，假设应用程序还有若干并行区域没有使用所有可用的 OpenMP 线程。由于线程通常在未与同一核上另一个活动线程竞争资源的核上执行得更快，你可能希望避免将多个线程绑定到同一个核，而让其他核闲置。下图说明了使用 KMP_AFFINITY=granularity=fine,compact,1,0 作为设置的策略。

OpenMP 线程 n+1 绑定到尽可能靠近 OpenMP 线程 n 的线程上下文，但在不同的核上。一旦每个核都分配了一个 OpenMP 线程，后续的 OpenMP 线程按相同顺序分配给可用的核，但分配在不同的线程上下文上。

#### 亲和性类型的修饰符值（Modifier Values for Affinity Types）

修饰符是位于 type 之前的可选参数。如果你不指定修饰符，将自动使用 noverbose、respect 和 granularity=core 修饰符。

修饰符按从左到右的顺序解释，并且可能冲突。冲突的修饰符之后的修饰符被忽略。例如，指定 KMP_AFFINITY=verbose,noverbose,scatter 因此等同于设置 KMP_AFFINITY=verbose,scatter。

**modifier = noverbose（默认）**

不打印详细消息。

**modifier = verbose**

打印有关所支持亲和性的消息。这些消息包括关于封装数量、每个封装中的核数、每个核的线程上下文数以及 OpenMP 线程到物理线程上下文的绑定的信息。

关于将 OpenMP 线程绑定到物理线程上下文的信息以硬件线程上下文与操作系统（OS）处理器（proc）ID 之间映射的形式间接显示。每个 OpenMP 线程的亲和性掩码打印为一组 OS 处理器 ID。

例如，在具有两个处理器且禁用 Intel® 超线程技术（Intel® HT Technology）的双核系统上指定 KMP_AFFINITY=verbose,scatter，程序执行时会得到类似于以下的输出列表：

```
...
KMP_AFFINITY: Initial OS proc set respected: 0,1,2,3
KMP_AFFINITY: affinity capable, using hwloc.
KMP_AFFINITY: 4 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 1 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0
KMP_AFFINITY: pid 79739 tid 79739 thread 0 bound to OS proc set 0
KMP_AFFINITY: pid 79739 tid 79740 thread 2 bound to OS proc set 2
KMP_AFFINITY: pid 79739 tid 79741 thread 3 bound to OS proc set 3
KMP_AFFINITY: pid 79739 tid 79742 thread 1 bound to OS proc set 1
```

<!-- ==== PAGE 707 ==== -->


verbose 修饰符生成几条标准的一般性消息。下表总结了如何解读这些消息。

| 消息字符串 | 描述 |
| --- | --- |
| "affinity capable" | 指示所有组件（编译器、操作系统和硬件）都支持亲和性，因此可以进行线程绑定。 |
| "decoding x2APIC ids" | 指示通过将线程绑定到每个操作系统处理器并解码 cpuid 指令的输出来发现机器拓扑。 |
| "using hwloc" | 指示使用 Portable Hardware Locality* (hwloc) 库确定机器拓扑。 |
| "using /proc/cpuinfo" | 仅限 Linux。指示正在使用 cpuinfo 确定机器拓扑。 |
| "using flat" | 假定操作系统处理器 ID 等同于物理封装 ID。如果其他方法均无效，则使用此方法确定机器拓扑，但可能无法准确检测实际的机器拓扑。 |
| "uniform topology" | 机器拓扑映射是一个完整的树，任何级别都没有缺失的叶子。 |

接下来打印从操作系统处理器到线程上下文 ID 的映射。除非亲和性类型为 none，否则接下来打印 OpenMP 线程上下文 ID 的绑定。有关更多信息，请参阅确定机器拓扑（Determining Machine Topology）。

**modifier = granularity**

在启用 Intel® 超线程技术（Intel® HT Technology）的 Intel 处理器系统上，将 OpenMP 线程绑定到特定的封装和核通常会带来性能提升；但是，将每个 OpenMP 线程绑定到特定核上的特定线程上下文通常没有好处。

粒度（granularity）描述 OpenMP 线程允许在拓扑映射中浮动的最低级别。此修饰符支持以下附加说明符。

| 说明符 | 描述 |
| --- | --- |
| core | 默认。允许绑定到某个核的所有 OpenMP 线程在不同的线程上下文之间浮动。 |
| fine 或 thread | 最细的粒度级别。使每个 OpenMP 线程绑定到单个线程上下文。这两个说明符功能等效。 |
| tile、die、module、node（也可使用 numa_domain）、group、l1_cache、l2_cache、l3_cache、socket | 允许绑定到指定资源的所有 OpenMP 线程在代表该资源的硬件线程上下文之间浮动。例如，granularity=socket 允许绑定到某个插槽的所有 OpenMP 线程在代表该插槽的硬件线程之间移动。<br>注意：仅在机器拓扑中检测到 Intel® 混合技术（Intel® Hybrid Technology）时可用：core_type 或 core_efficiency |

<!-- ==== PAGE 708 ==== -->


在上一节中相同的双核双处理器系统上指定 KMP_AFFINITY=verbose,granularity=core,compact，但启用 Intel® 超线程技术（Intel® HT Technology），程序执行时会得到类似于以下的输出列表：

```
KMP_AFFINITY: Initial OS proc set respected: 0-7
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 8 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockects x 2 cores/socket x 2 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0
KMP_AFFINITY: OS proc 4 maps to socket 0 core 0 thread 1
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0
KMP_AFFINITY: OS proc 6 maps to socket 0 core 1 thread 1
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0
KMP_AFFINITY: OS proc 5 maps to socket 3 core 0 thread 1
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0
KMP_AFFINITY: OS proc 7 maps to socket 3 core 1 thread 1
KMP_AFFINITY: pid 40880 tid 40880 thread 0 bound to OS proc set 0,4
KMP_AFFINITY: pid 40880 tid 40881 thread 1 bound to OS proc set 0,4
KMP_AFFINITY: pid 40880 tid 40882 thread 2 bound to OS proc set 2,6
KMP_AFFINITY: pid 40880 tid 40883 thread 3 bound to OS proc set 2,6
KMP_AFFINITY: pid 40880 tid 40884 thread 4 bound to OS proc set 1,5
KMP_AFFINITY: pid 40880 tid 40885 thread 5 bound to OS proc set 1,5
KMP_AFFINITY: pid 40880 tid 40886 thread 6 bound to OS proc set 3,7
KMP_AFFINITY: pid 40880 tid 40887 thread 7 bound to OS proc set 3,7
```

上面的输出列表中显示了每个 OpenMP 线程的亲和性掩码，即该 OpenMP 线程绑定到的操作系统处理器集合。

<!-- ==== PAGE 709 ==== -->


下图说明了上述输出列表的机器拓扑映射以及 OpenMP 线程绑定。

相比之下，指定 KMP_AFFINITY=verbose,granularity=fine,compact 或 KMP_AFFINITY=verbose,granularity=thread,compact，程序执行时会将每个 OpenMP 线程绑定到单个硬件线程上下文：

```
KMP_AFFINITY: Initial OS proc set respected: 0-7
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 8 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 2 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0
KMP_AFFINITY: OS proc 4 maps to socket 0 core 0 thread 1
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0
KMP_AFFINITY: OS proc 6 maps to socket 0 core 1 thread 1
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0
KMP_AFFINITY: OS proc 5 maps to socket 3 core 0 thread 1
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0
KMP_AFFINITY: OS proc 7 maps to socket 3 core 1 thread 1
KMP_AFFINITY: pid 40895 tid 40895 thread 0 bound to OS proc set 0
KMP_AFFINITY: pid 40895 tid 40896 thread 1 bound to OS proc set 4
KMP_AFFINITY: pid 40895 tid 40897 thread 2 bound to OS proc set 2
KMP_AFFINITY: pid 40895 tid 40898 thread 3 bound to OS proc set 6
KMP_AFFINITY: pid 40895 tid 40899 thread 4 bound to OS proc set 1
KMP_AFFINITY: pid 40895 tid 40900 thread 5 bound to OS proc set 5
KMP_AFFINITY: pid 40895 tid 40901 thread 6 bound to OS proc set 3
KMP_AFFINITY: pid 40895 tid 40902 thread 7 bound to OS proc set 7
```

此示例的 OpenMP 到硬件上下文绑定已在第一个示例中说明。

指定 granularity=fine 将始终使每个 OpenMP 线程绑定到单个 OS 处理器。这等同于 granularity=thread，目前是最细的粒度级别。

<!-- ==== PAGE 710 ==== -->


**modifier = respect（默认）**

遵循进程的原始亲和性掩码，或者更具体地说，遵循初始化 OpenMP 运行时库的线程当前的亲和性掩码。Linux 和 Windows 上的行为不同：

- Linux：遵循初始化 OpenMP 运行时库的线程的亲和性掩码。
- Windows：遵循进程的原始亲和性掩码。

**注意：** 在具有多个处理器组的 Windows 系统上，当进程亲和性掩码等于单个处理器组（Windows 上的默认设置）时，norespect 亲和性修饰符是默认值。否则，respect 亲和性修饰符是默认值。

<!-- ==== PAGE 711 ==== -->


在之前示例中使用的同一系统上指定 KMP_AFFINITY=verbose,compact，并启用 Intel® 超线程技术（Intel® HT Technology），且以初始亲和性掩码 {4,5,6,7}（每个核上的线程上下文 1）调用库，会使编译器将机器建模为禁用 Intel® HT Technology 的双核双处理器系统。

```
KMP_AFFINITY: Initial OS proc set respected: 4-7
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 4 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 1 threads/core (4 total cores)
KMP_AFFINITY: OS proc to physical thread map:
KMP_AFFINITY: OS proc 4 maps to socket 0 core 0 thread 1
KMP_AFFINITY: OS proc 6 maps to socket 0 core 1 thread 1
KMP_AFFINITY: OS proc 5 maps to socket 3 core 0 thread 1
KMP_AFFINITY: OS proc 7 maps to socket 3 core 1 thread 1
KMP_AFFINITY: pid 41032 tid 41032 thread 0 bound to OS proc set 4
KMP_AFFINITY: pid 41032 tid 41033 thread 1 bound to OS proc set 6
KMP_AFFINITY: pid 41032 tid 41034 thread 2 bound to OS proc set 5
KMP_AFFINITY: pid 41032 tid 41035 thread 3 bound to OS proc set 7
```

因为机器上可访问的线程上下文有四个，默认情况下编译器为 OpenMP 并行构造创建了四个线程。

下图说明了在通过 OMP_NUM_THREADS=8 请求八个 OpenMP 线程的情况下，对应的机器拓扑映射和线程放置。

<!-- ==== PAGE 712 ==== -->


当使用本地 cpuid 信息确定机器拓扑时，并不总能区分不支持 Intel® 超线程技术（Intel® HT Technology）的机器和支持但已禁用的机器。因此，如果某一级别的元素（节点）没有兄弟节点，编译器不会在映射中包含该级别，但封装级别始终会被建模。如前所述，即使机器中只有一个封装，封装级别也始终会出现在拓扑映射中。

**modifier = norespect**

不遵循进程的原始亲和性掩码。将 OpenMP 线程绑定到所有操作系统处理器。
<!-- ==== PAGE 713 ==== -->

在只支持 physical 和 logical 亲和性类型的早期 OpenMP 运行时库版本中，`norespect` 是默认值，且不被识别为修饰符。

在添加 compact 和 scatter 类型时，默认值被改为 respect；因此，在应用程序指定了部分初始线程亲和性掩码的情况下，使用较新编译器时线程绑定可能会发生变化。

```
modifier = nowarnings
```

不打印来自亲和性接口的警告消息。

```
modifier = warnings (Default)
```

打印来自亲和性接口的警告消息（默认值）。

```
modifier = noreset (Default)
```

每个最外层并行区域结束后不重置主线程的亲和性。此设置可在并行区域之间保持主线程的 OpenMP 亲和性设置。例如，如果 `KMP_AFFINITY=compact,granularity=core`，则主线程的亲和性在第一个并行区域被设置为第一个核心，并在线程的整个生命周期内保持不变，即使在串行区域期间也是如此。

```
modifier = reset
```

每个最外层并行区域结束后重置主线程的亲和性。此设置会在每个最外层并行区域结束后，将主线程的亲和性重置回 OpenMP 初始化之前的初始亲和性。

## 确定机器拓扑（Determine Machine Topology）

如果包具有 APIC（高级可编程中断控制器，Advanced Programmable Interrupt Controller），编译器将使用 cpuid 指令获取包 ID、核心 ID 和线程上下文 ID。在正常情况下，系统中的每个线程上下文在启动时都会被分配一个唯一的 APIC ID。编译器通过 cpuid 指令获取其他信息，这些信息与操作系统线程上下文的数量（机器上处理元素的总数）一起，决定如何将 APIC ID 分解为包 ID、核心 ID 和线程上下文 ID。

cpuid 指令有多种指定 APIC ID 的方法——叶 4 中的传统方法，以及叶 11 和叶 31 中的更现代方法。叶 4 中只有 256 个唯一 APIC ID 可用。叶 11 和叶 31 没有此限制。

通常，包上的所有核心 ID 和核心上的所有线程上下文 ID 都是连续的；但是，如上图所示，包 ID 的编号分配间隙很常见。

如果编译器无法通过任何其他方法确定机器拓扑，但操作系统支持亲和性，则会打印警告消息，并假定拓扑为扁平（flat）拓扑。例如，扁平拓扑假定操作系统进程 N 映射到包 N，并且每个核心只有一个线程上下文，每个包只有一个核心。

如果无法按上述方法准确确定机器拓扑，用户可以手动将 /proc/cpuinfo 复制到临时文件，纠正任何错误，并通过环境变量 `KMP_CPUINFO_FILE=<temp_filename>` 将机器拓扑指定给 OpenMP 运行时库，如「KMP_CPUINFO_FILE 和 /proc/cpuinfo」一节所述。

无论使用何种方法确定机器拓扑，如果机器上每个核心都只有一个线程上下文，则线程上下文层不会出现在拓扑图中。如果机器中每个包都只有一个核心，则核心层不会出现在机器拓扑图中。拓扑图不必是完整的树，因为不同的包可能包含不同数量的核心，不同的核心可能支持不同数量的线程上下文。

即使机器中只有一个包，包层也始终会出现在拓扑图中。

<!-- ==== PAGE 714 ==== -->

## KMP_CPUINFO_FILE 和 /proc/cpuinfo

英特尔® oneAPI DPC++/C++ Compiler 的 OpenMP 运行时库在 Linux 系统上可用于检测机器拓扑的方法之一是解析 /proc/cpuinfo 的内容。如果此文件（或映射到 Linux 文件系统中的设备）的内容不充分或有误，您可以考虑将其内容复制到可写的临时文件 `<temp_file>`，纠正或使用必要的信息对其进行扩展，并设置 `KMP_CPUINFO_FILE=<temp_file>`。

如果这样做，OpenMP 运行时库将读取 `KMP_CPUINFO_FILE` 所指向的 `<temp_file>` 位置，而不是 /proc/cpuinfo 中包含的信息，或尝试通过解码 APIC ID 来检测机器拓扑。也就是说，`<temp_file>` 中包含的信息将覆盖这些其他方法。您可以在 Windows 系统上使用 `KMP_CPUINFO_FILE` 接口，因为 Windows 上不存在 /proc/cpuinfo。

/proc/cpuinfo 或 `<temp_file>` 的内容应包含机器上每个处理元素的条目列表。每个处理器元素包含一个条目列表（每行一个描述性名称和值）。空白行分隔每个处理器元素的条目。仅使用以下字段从每个条目中确定机器拓扑，无论是在 `<temp_file>` 还是在 /proc/cpuinfo 中：

| 字段 | 说明 |
| ---- | ---- |
| `processor :` | 指定处理元素的 OS ID。OS ID 必须唯一。`processor` 和 `physical id` 字段是使用该接口唯一必需的两个字段。 |
| `physical id :` | 指定包 ID，即物理芯片 ID。每个包可包含多个核心。包层始终存在于编译器的 OpenMP 运行时库的机器拓扑模型中。 |
| `core id :` | 指定核心 ID。如果不存在，则默认为 0。如果机器上的每个包都只包含单个核心，则核心层不会出现在机器拓扑图中（即使某些核心 ID 字段非零）。 |
| `apicid :` | 指定线程 ID。如果不存在，则默认为 0。如果机器上的每个核心都只包含单个线程，则线程层不会出现在机器拓扑图中（即使某些线程 ID 字段非零）。 |
| `node_n id :` | 这是对 /proc/cpuinfo 正常内容的扩展，可用于在非一致内存访问（NUMA，Non-Uniform Memory Access）系统上指定内存互连不同层级的节点。支持任意多级 n。node_0 层最接近包层；多个包组成第 0 层的一个节点。多个第 0 层节点组成第 1 层的一个节点，依此类推。 |

每个条目必须完全按所示拼写，使用小写，后跟可选空白、冒号（:）、更多可选空白，然后是整数 ID。除所列字段外的其他字段将被忽略。

<!-- ==== PAGE 715 ==== -->

注意：在许多 Linux 变体上，/proc/cpuinfo 中通常缺少线程 ID 字段，而名为 siblings 的字段通常指定每个节点或每个包的线程数或节点数。但是，英特尔 OpenMP 运行时库会忽略名为 siblings 的字段，以便区分线程 ID 字段和 siblings 字段。当出现这种情况时，会打印警告消息 `Physical node/pkg/core/thread ids not unique`（除非指定的类型是 `nowarnings`）。

## Windows 处理器组（Windows Processor Groups）

在 64 位 Windows 操作系统上，可能存在多个处理器组以容纳超过 64 个处理器。每个组的大小有限制，最大值为 64 个处理器。

如果检测到多个处理器组，默认是将机器建模为 2 级树，其中第 0 级是组内的处理器，第 1 级是不同的组。线程被分配给一个组，直到绑定到该组的 OpenMP 线程数与组内的处理器数一样多。后续线程被分配给下一个组，依此类推。

默认情况下，线程可以在组内的所有处理器之间浮动，也就是说，granularity（粒度）等于组 `[granularity=group]`。您可以覆盖此绑定，并显式使用另一种亲和性类型，如 compact、scatter 等。如果这样做，粒度必须足够细，以防止线程被绑定到不同组中的多个处理器。

## 使用特定机器拓扑建模方法（KMP_TOPOLOGY_METHOD）

您可以设置 `KMP_TOPOLOGY_METHOD` 环境变量，以强制 OpenMP 使用特定的机器拓扑建模方法。

| 值 | 说明 |
| ---- | ---- |
| `cpuid_leaf31` | 按 cpuid 指令叶 31 的规定解码 APIC 标识符。 |
| `cpuid_leaf11` | 按 cpuid 指令叶 11 的规定解码 APIC 标识符。 |
| `cpuid_leaf4` | 按 cpuid 指令叶 4 的规定解码 APIC 标识符。 |
| `cpuinfo` | 如果未指定 `KMP_CPUINFO_FILE`，则强制 OpenMP 解析 /proc/cpuinfo 以确定拓扑（仅限 Linux）。如果按上述方式指定了 `KMP_CPUINFO_FILE`，则使用该文件（Windows 或 Linux）。 |
| `group` | 将机器建模为 2 级映射，第 0 级指定组中的不同处理器，第 1 级指定不同的组（仅限 64 位 Windows）。 |
| `flat` | 将机器建模为扁平的（线性）处理器列表。 |

<!-- ==== PAGE 716 ==== -->

| 值 | 说明 |
| ---- | ---- |
| `hwloc` | 按照 Portable Hardware Locality* (hwloc) 库的方式对机器建模。此模型最为详细，包括但不限于：NUMA 节点、包、核心、硬件线程、缓存和 Windows 处理器组。 |

## 显式指定 OS 处理器 ID（GOMP_CPU_AFFINITY、KMP_AFFINITY）

注意：您必须在第一个并行区域之前设置 `GOMP_CPU_AFFINITY` 或 `KMP_AFFINITY` 环境变量

- 第一个并行区域之前，
- 某些 API 调用之前，包括 `omp_get_max_threads()`、`omp_get_num_procs()` 以及任何亲和性 API 调用，如「低级亲和性 API（Low Level Affinity API）」所述。

除了允许库检测硬件拓扑并自动将 OpenMP 线程分配给处理元素之外，用户还可以通过使用操作系统（OS）处理器（proc）ID 列表来显式指定分配。但是，这需要了解 OS proc ID 代表哪些处理元素。

在 Linux 系统上，您可以使用 `GOMP_CPU_AFFINITY` 环境变量指定 OS 处理器 ID 列表。其语法与 libgomp 接受的语法相同（假设 `<proc_list>` 生成整个 `GOMP_CPU_AFFINITY` 环境字符串）：

| 值 | 说明 |
| ---- | ---- |
| `<proc_list> :=` | `<entry> \| <elem> , <list> \| <elem> <whitespace> <list>` |
| `<elem> :=` | `<proc_spec> \| <range>` |
| `<proc_spec> :=` | `<proc_id>` |
| `<range> :=` | `<proc_id> - <proc_id> \| <proc_id> - <proc_id> : <int>` |
| `<proc_id> :=` | `<positive_int>` |

此列表中指定的 OS 处理器随后按 OpenMP 全局线程 ID 的顺序分配给 OpenMP 线程。如果创建的 OpenMP 线程多于列表中的元素数，则分配按列表大小取模进行。也就是说，OpenMP 全局线程 ID n 绑定到列表元素 n mod `<list_size>`。

考虑前面提到的机器：一个未启用英特尔® 超线程技术（Intel® HT Technology）的双核、双包机器，其 OS proc ID 的分配方式与前面某个图示例中的方式相同。假设应用程序创建了六个 OpenMP 线程而不是 4 个（默认值），使机器过载。如果 `GOMP_CPU_AFFINITY=3,0-2`，则 OpenMP 线程的绑定如下下图所示，这与使用 gcc 编译并链接 libgomp 时应发生的情况一致：

<!-- ==== PAGE 717 ==== -->

相同的语法可用于在 `KMP_AFFINITY` 环境变量字符串的 `proclist=[<proc_list>]` 修饰符中指定 OS proc ID 列表。有一点小区别：为了与 gcc 的 OpenMP 运行时库 libgomp 具有严格相同的语义：`GOMP_CPU_AFFINITY` 环境变量隐含 `granularity=fine`。如果您在 `KMP_AFFINITY` 环境变量中指定 OS proc 列表而没有 `granularity=` 说明符，则默认粒度不会改变。也就是说，允许 OpenMP 线程在单个核心上的不同线程上下文之间浮动。因此，`GOMP_CPU_AFFINITY=<proc_list>` 是 `KMP_AFFINITY="granularity=fine,proclist=[<proc_list>],explicit"` 的别名。

在 `KMP_AFFINITY` 环境变量字符串中，语法被扩展以处理操作系统处理器 ID 集。用户可以在方括号中指定一组操作系统处理器 ID，OpenMP 线程可以在这些 ID 之间执行（"浮动"）：

| 值 | 说明 |
| ---- | ---- |
| `<proc_list> :=` | `<proc_id> \| { <float_list> }` |
| `<float_list> :=` | `<proc_id> \| <proc_id> , <float_list>` |

这提供了与 `granularity=` 说明符类似的功能，但更加灵活。OpenMP 线程执行所在的 OS 处理器可以排除机器拓扑中附近的其他 OS 处理器，但包含其他较远的 OS 处理器。在前一个示例的基础上，我们可以通过使用 `KMP_AFFINITY="granularity=fine,proclist=[3,0,{1,2},{1,2}],explicit"` 允许 OpenMP 线程 2 和 3 在 OS 处理器 1 和 OS 处理器 2 之间"浮动"，如下下图所示：

<!-- ==== PAGE 718 ==== -->

如果还指定了 verbose，则应用程序执行时的输出将包括：

```
KMP_AFFINITY: Initial OS proc set respected: 0,1,2,3 
KMP_AFFINITY: decoding x2APIC ids.
KMP_AFFINITY: 4 available OS procs
KMP_AFFINITY: Uniform topology
KMP_AFFINITY: 2 sockets x 2 cores/socket x 1 threads/core (4 total cores) 
KMP_AFFINITY: OS proc to physical thread map: 
KMP_AFFINITY: OS proc 0 maps to socket 0 core 0 thread 0 
KMP_AFFINITY: OS proc 2 maps to socket 0 core 1 thread 0 
KMP_AFFINITY: OS proc 1 maps to socket 3 core 0 thread 0 
KMP_AFFINITY: OS proc 3 maps to socket 3 core 1 thread 0 
KMP_AFFINITY: pid 41464 tid 41464 thread 0 bound to OS proc set 3 
KMP_AFFINITY: pid 41464 tid 41465 thread 1 bound to OS proc set 0 
KMP_AFFINITY: pid 41464 tid 41466 thread 2 bound to OS proc set 1,2 
KMP_AFFINITY: pid 41464 tid 41467 thread 3 bound to OS proc set 1,2 
KMP_AFFINITY: pid 41464 tid 41468 thread 4 bound to OS proc set 3 
KMP_AFFINITY: pid 41464 tid 41469 thread 5 bound to OS proc set 0
```

## 低级亲和性 API（Low Level Affinity API）

除了依赖用户在程序执行开始之前（或在到达第一个并行区域之前使用 `kmp_settings` 接口）通过设置环境变量来指定 OpenMP 线程与 OS proc 的绑定之外，每个 OpenMP 线程还可以确定其要在其上执行的期望 OS proc 集合，并通过 `kmp_set_affinity` API 调用来绑定到这些 OS proc。

<!-- ==== PAGE 719 ==== -->

警告：使用此亲和性接口时，您将完全控制线程运行所在的硬件资源。要做到这一点，您需要详细了解逻辑 CPU（操作系统控制的硬件线程枚举）如何映射到您所运行的特定机器的物理硬件。这种映射在不同机器上可能且很可能不同，因此您有可能将特定机器的信息硬编码到代码中，这可能导致您的代码在另一台机器上运行时显式地强制出错误的亲和性。而且，如果您关注到如此细节级别的优化，您的代码可能很有价值，因此很可能会迁移到另一台机器上。

此接口还可能允许您忽略程序启动机制（如消息传递接口（MPI，Message Passing Interface））设置的限制，该机制专门用于防止同一节点上的多个 OpenMP 进程使用相同的硬件线程。同样，这可能导致显式强制导致性能不佳的亲和性，OpenMP 运行时既不会阻止这种情况发生，也不会在发生时向您发出警告。这些是专家级接口，您必须谨慎使用。

因此，建议您尽可能使用更高级别的亲和性设置，因为它们更具可移植性，并且不需要这种低级知识。

C/C++ API 接口如下，其中类型名 `kmp_affinity_mask_t` 在 omp.h 中定义：

| 语法 | 说明 |
| ---- | ---- |
| `int kmp_set_affinity (kmp_affinity_mask_t *mask)` | 将当前 OpenMP 线程的亲和性掩码设置为 *mask，其中 *mask 是使用下面列出的 API 调用创建的 OS proc ID 集合，线程将仅在集合中的 OS proc 上执行。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_get_affinity (kmp_affinity_mask_t *mask)` | 检索当前 OpenMP 线程的亲和性掩码，并将其存储到 *mask 中，*mask 必须已通过调用 `kmp_create_affinity_mask()` 预先初始化。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_get_affinity_max_proc (void)` | 返回机器上最大的 OS proc ID 加 1。所有 OS proc ID 保证在 0（含）和 `kmp_get_affinity_max_proc()`（不含）之间。 |
| `void kmp_create_affinity_mask (kmp_affinity_mask_t *mask)` | 分配一个新的 OpenMP 线程亲和性掩码，并将 *mask 初始化为空的 OS proc 集合。实现可以自由地将 `kmp_affinity_mask_t` 对象用作集合本身、指向实际集合的指针，或者用作描述该集合的表中的索引。不要对实际表示形式做任何假设。 |
| `void kmp_destroy_affinity_mask (kmp_affinity_mask_t *mask)` | 释放 OpenMP 线程亲和性掩码。每次调用 `kmp_create_affinity_mask()`，都应有对应的 `kmp_destroy_affinity_mask()` 调用。 |

<!-- ==== PAGE 720 ==== -->

| 语法 | 说明 |
| ---- | ---- |
| `int kmp_set_affinity_mask_proc (int proc, kmp_affinity_mask_t *mask)` | 如果 OS proc ID proc 尚未在集合 *mask 中，则将其添加到集合。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_unset_affinity_mask_proc (int proc, kmp_affinity_mask_t *mask)` | 如果 OS proc ID proc 在集合 *mask 中，则将其移除。成功时返回 0，否则返回非零错误代码。 |
| `int kmp_get_affinity_mask_proc (int proc, kmp_affinity_mask_t *mask)` | 如果 OS proc ID proc 在集合 *mask 中，则返回 1；如果不在，则返回 0。 |

一旦 OpenMP 线程通过成功调用 `kmp_set_affinity()` 设置了自身的亲和性掩码，则该线程将保持绑定到相应的 OS proc 集合，直到至少并行区域结束，除非通过后续对 `kmp_set_affinity()` 的调用进行重置。

在并行区域之间，亲和性掩码（以及相应的 OpenMP 线程与 OS proc 的绑定）可以被视为线程私有数据对象，并具有与 OpenMP 应用程序编程接口（Application Program Interface）中描述的相同的持久性。有关更多信息，请参阅 OpenMP API 规范（http://www.openmp.org），其一些相关部分如下所示：

为了使亲和性掩码和线程绑定在两个连续的活跃并行区域之间保持持久，必须满足以下所有三个条件：

- 两个并行区域都不嵌套在另一个显式并行区域内。
- 用于执行两个并行区域的线程数相同。
- 在执行两个并行区域时，外层任务区域中 dyn-var 内部控制变量的值在进入时均为 false。

因此，通过在程序开头创建一个其唯一目的是为每个线程设置亲和性掩码的并行区域，如果程序执行遵循上述来自 OpenMP 规范的三条规则，您就可以使用低级亲和性 API 调用模拟 `KMP_AFFINITY` 环境变量的行为。

以下示例展示了如何使用这些低级接口。此代码将执行线程绑定到指定的逻辑 CPU：

```c
// Force the executing thread to execute on logical CPU i
// Returns 1 on success, 0 on failure.
int forceAffinity(int i)
{
    kmp_affinity_mask_t mask;
    kmp_create_affinity_mask(&mask); 
    kmp_set_affinity_mask_proc(i, &mask); 
        
    return (kmp_set_affinity(&mask) == 0); 
}
```

此程序片段在编写时已了解 OS proc ID 到目标机器物理处理元素的映射。在另一台机器上，或在安装了不同操作系统的同一台机器上，程序仍会运行，但 OpenMP 线程与物理处理元素的绑定可能会不同，并且您可能会显式地强制出糟糕的分布。

## OpenMP* 内存空间与分配器（Memory Spaces and Allocators）

为了存储和检索变量，OpenMP* 提供了称为内存空间（memory spaces）的内存。不同的内存空间具有不同的特性（traits）。变量的使用和访问方式决定了哪种内存空间适合分配该变量。

<!-- ==== PAGE 721 ==== -->

每个内存空间都有一个唯一的分配器（allocator），用于在该空间中分配和释放内存。分配器在连续空间中分配变量，该空间与内存空间中的任何其他分配都不重叠。具有不同特性的多个内存空间可以映射到单个内存资源。

分配器的行为受您指定的分配器特性影响。分配器特性、其可能的值及其默认值如下表所示：

| 分配器特性（Allocator Trait） | 可指定的值 | 默认值 |
| ---- | ---- | ---- |
| `access` | all、cgroup、pteam、thread | All |
| `alignment` | 值为 2 的幂的正整数，指定字节数 | 1 字节 |
| `fallback` | abort_fb、allocator_fb、default_mem_fb、null_fb | default_mem_fb |
| `fb_data` | 分配器句柄 | None |
| `partition` | blocked、environment、interleaved、nearest | environment |
| `pinned` | true、false | false |
| `pool_size` | 正整数 | 实现定义 |
| `sync_hint` | contended、uncontended、private、serialized | contended |

`access` 特性指定所分配内存的可访问性。以下是为 `access` 可以指定的值：

- `all` — 此值表示所分配的内存必须可由发生内存分配的设备中的所有线程访问。这是默认设置。
- `cgroup` — 此值表示所分配的内存必须可由与请求分配的线程处于同一竞争组（contention group）的所有线程访问。不属于同一竞争组的线程访问所分配的内存会导致未定义行为。
- `pteam` — 此值表示所分配的内存可由与请求分配的线程绑定到同一并行区域的所有线程访问。未与分配内存的线程绑定到同一并行区域的线程访问该内存会导致未定义行为。
- `thread`

<!-- ==== PAGE 722 ==== -->

此值表示所分配的内存仅可由分配它的线程访问。另一个线程尝试分配该内存会导致未定义行为。

`alignment` 特性指定所分配的变量将如何对齐。变量将至少按为此特性指定的值进行字节对齐。默认设置为 1 字节。对齐也可能受到指定对齐要求的指令（directives）和 OpenMP 运行时分配器例程的影响。

`fallback` 特性指示分配器在无法满足分配请求时的行为。以下是为 `fallback` 可以指定的值：

- `abort_fb` — 此值表示如果分配请求失败，程序将终止。
- `allocator_fb` — 如果指定此值且分配请求失败，则将由 `fb_data` 特性指定的分配器尝试分配。
- `default_mem_fb` — 此值表示失败的分配请求将在 `omp_default_mem_space` 内存空间中重试。`omp_default_mem_space` 分配器的所有特性都应设置为默认特性值，但 `fallback` 特性应设置为 `null_fb`。这是默认设置。
- `null_fb` — 此值表示分配请求失败时分配器返回零值。

`fb_data` 特性允许您指定一个备用分配器，在请求的分配器无法满足分配请求时使用。失败分配器的 `fallback` 特性必须设置为 `allocator_fb`，才能使用由 `fb_data` 特性指定的分配器。

`partition` 特性描述所分配的内存在分配器内存空间所表示的存储资源上的划分方式。以下是为 `partition` 可以指定的值：

- `blocked` — 此值表示所分配的内存被划分为大小大致相等的内存块，每个存储资源对应一个块。
- `environment` — 此值表示所分配内存的放置位置由运行时执行环境决定。这是默认设置。
- `interleaved` — 此值表示所分配的内存以轮询（round-robin）方式分布在存储资源上。
- `nearest` — 此值表示所分配的内存将被放置在离请求分配的线程最近的存储资源中。

如果 `pinned` 特性的值为 true，则分配器确保由分配器进行的每次分配都将保持在存储资源中分配时的同一位置，直到被释放。默认设置为 false。

`pool_size` 的值是在没有任何分配时分配器可用的存储总字节数。以下情况会影响 `pool_size`：

- 如果 `access` 特性的值为 all，则 `pool_size` 的值是所有可以访问该分配器的线程的所有分配的上限。
- 如果分配器的 `access` 特性的值为 cgroup，则 `pool_size` 的值是同一竞争组内线程所进行分配的上限。
- 对于 `access` 特性值为 pteam 的分配器，`pool_size` 的值是同一并行团队内所进行分配的上限。
- 如果 `access` 特性的值为 thread，则 `pool_size` 的值是使用该分配器的每个线程所进行分配的上限。
- 分配请求的空间大于 `pool_size` 的值会导致分配器不满足该分配请求。

<!-- ==== PAGE 723 ==== -->

`sync_hint` 特性描述多个线程可以访问分配器的方式。以下是为 `sync_hint` 可以指定的值：

- `contended` 或 `uncontended` — 值 contended 表示预计会有许多线程同时发出分配请求，而值 uncontended 表示预计只有少数线程会同时进行分配。默认设置为 contended。
- `private` — 此值表示所有分配请求都将来自同一个线程。如果不是这种情况却指定 private，并且两个或更多线程通过同一个分配器发出分配请求，则会导致未定义行为。
- `serialized` — 此值表示在给定时间内只有一个线程会请求分配。如果两个线程同时通过 `sync_hint` 值为 serialized 的分配器请求分配，则行为未定义。

OpenMP 中有五个预定义的内存空间：

- 系统默认内存被称为 `omp_default_mem_space`。
- 大容量内存被称为 `omp_large_cap_mem_space`。
- 高带宽内存被称为 `omp_high_bw_mem_space`。
- 低延迟内存被称为 `omp_low_lat_mem_space`。
- 为常量值的最优存储而设计的内存被称为 `omp_const_mem_space`。它可以用编译时常量表达式初始化，或通过使用 `firstprivate` 子句初始化。写入 `omp_const_mem_space` 中的变量会导致未定义行为。

还有三个额外的预定义内存空间，它们是 OpenMP 标准的扩展：

- `omp_target_host_mem_space` 是设备可访问的主机内存。
- `omp_target_shared_mem_space` 是可以在主机与设备之间迁移的内存。
- `omp_target_device_mem_space` 是设备可访问的内存。

下表显示了预定义的内存分配器、它们关联的内存空间以及它们拥有的非默认内存特性值。

注意：ifx 不识别表中列出的被实现/系统定义为实现的分配器名称。`omp_large_cap_mem_space`、`omp_low_lat_mem_space`、`omp_high_bw_mem_space` 和 `omp_const_mem_space` 与指定 `omp_default_mem_space` 具有相同的效果。

| 分配器名称 | 关联的内存空间 | 非默认特性值 |
| ---- | ---- | ---- |
| `omp_default_mem_alloc` | `omp_default_mem_space` | fallback=null_fb |
| `omp_large_cap_mem_alloc` | `omp_large_cap_mem_space` | none |
| `omp_low_lat_mem_alloc` | `omp_low_lat_mem_space` | none |
| `omp_high_bw_mem_alloc` | `omp_high_bw_mem_space` | none |
| `omp_const_mem_alloc` | `omp_const_mem_space` | none |
| `omp_cgroup_mem_alloc` | 实现/系统定义 | access=cgroup |
| `omp_pteam_mem_alloc` | 实现/系统定义 | access=pteam |

<!-- ==== PAGE 724 ==== -->

| 分配器名称 | 关联的内存空间 | 非默认特性值 |
| ---- | ---- | ---- |
| `omp_thread_mem_alloc` | 实现/系统定义 | access=thread |
| `omp_target_host_mem_alloc` | `omp_target_host_mem_space` | none |
| `omp_target_shared_mem_alloc` | `omp_target_shared_mem_space` | none |
| `omp_target_device_mem_alloc` | `omp_target_device_mem_space` | none |

另请参阅
- OpenMP* 运行时库例程

## OpenMP* 上下文（Contexts）

在 OpenMP* 程序的每个点上，都存在一个描述以下特性的 OpenMP 上下文：程序各部分执行所在的设备、实现支持的功能（例如目标指令集）、活跃的 OpenMP 结构以及可用的动态值。

存在多种特性集（trait sets）：construct、dynamic、device、implementation 和 target_device。特性的类别决定了用于匹配该特性的上下文选择器（context selector）的语法。

至少，必须为每个设备以及所有目标设备特性集定义以下特性：

### construct 特性集

这是程序中该点之前所有封闭结构的 pragma 名称集，直到 `omp target` 结构为止。每个封闭的指令名称都是一个特性。复合和组合结构作为不同的结构添加到特性集中，其嵌套顺序由结构指定的顺序相同。

实现是否将 `omp dispatch` 结构添加到特性集中是由实现定义的。如果添加了 dispatch 特性，则仅为代码的目标调用添加该特性。结构按 c1, … cN 排序，其中 c1 是最外层嵌套结构，cN 是最内层嵌套结构。在程序中未包含在 `omp target` 结构中的点上，按所示顺序应用以下规则：

1. 具有 `omp declare simd` 编译指令的过程，会为生成的 omp simd 版本将 omp simd 特性作为构造特性 c1 添加，使特性集的大小增加 1。
2. 由 `omp declare variant` 编译指令生成的过程的函数变体，会将构造 c1 到 cM 作为 c1, … cM 添加到其构造特性集的开头，使其构造特性集大小增加 M。
3. 对于为目标区域生成的过程版本，`omp target` 特性作为 c1 添加到设备例程的开头，使其构造特性集大小增加 1。

子句列表特性（clause list trait）omp simd 定义的属性与 `omp declare simd` 编译指令中接受的子句匹配，具有与子句相同的名称和语义。omp simd 特性至少定义 simdlen 属性，以及 inbranch 或 notinbranch 属性中的任一个。除 omp simd 之外的构造特性是非属性特性。

### device 特性集

这是定义程序中该点编译器所针对设备特征的集合。实现支持的每个目标设备都存在一个目标设备集，其中包括指定该设备特征的特性。必须为 device 和 target_device 特性集定义以下特性：

- `kind`（kind-name-list）特性指示设备的种类。定义的 kind-name 值如下：

<!-- ==== PAGE 725 ==== -->

- `any`：这与未指定 kind 选择器具有相同的效果
- `host`：这表示该设备是主机设备
- `nohost`：这表示该设备不是主机设备
- OpenMP 附加定义（Additional Definitions）文档中定义的附加值
- `arch`（architecture-name-list）指定设备支持的实现定义的架构。
- `isa`（isa-name-list）列出设备支持的实现定义的指令集架构。
- `vendor`（vendor-name-list）是 OpenMP 附加定义文档中定义的支持的 vendor-name 值。
- target_device 集还必须包含 `device_num` 特性，该特性指定设备的设备编号。

device 和目标设备特性中的 arch、isa、kind 和 vendor 特性是名称列表特性（name-list traits）。

### implementation 特性集

这是包含描述程序中该点 OpenMP 实现支持功能的特性的集合。可以定义以下特性：

- `extension`（extension-name-list）：列出对 OpenMP 规范的实现特定扩展。扩展名称由实现定义。
- `vendor`（vendor-name-list）。
- `requires`（requires-clause-list）特性：这是一个子句列表特性，其属性是程序中该点之前已在 `requires` 编译指令中指定的子句，包括任何实现定义的隐式要求。

vendor 和 extension 实现集特性是名称列表特性。

实现可以定义附加的 device、target_device 和 implementation 特性。这些附加特性是扩展特性。

程序在执行过程中任何点的动态属性由动态特性集指定。数据状态特性（data state trait）是一个动态特性，指程序在运行时可以访问的完整数据状态。

## OpenMP* 上下文选择器（Context Selectors）

上下文选择器定义可以匹配 OpenMP* 上下文的属性。OpenMP 定义了不同的选择器集，每个集包含一个或多个不同的选择器。

| 语法 | 说明 |
| ---- | ---- |
| `context-selector` | 即 `trait-set-selector` [, `trait-set-selector` [, . . . ]] |
| `trait-set-selector` | 即 `trait-set-selector-name`= {`trait-selector` [, `trait-selector` [, . . .]]} |
| `trait-set-selector-name` | 即 construct、device、implementation、target_device 或 user。 |
| `trait-selector` | 即 `trait-set-selector-name` [ ( [`trait-score` : ] `trait-property` [, `trait-property` [, . . .]] ) ] |
| `trait-score` | 即 score (`score-expression`) |
| `score-expression` | 即值为非负的标量整数常量表达式（scalar-integer-constant-expression）。 |
| `trait-property` | 即 `trait-property-name`、`trait-property-clause`、`trait-property-expression` 或 `trait-property-extension` |

注意：花括号是必需语法的一部分。

<!-- ==== PAGE 726 ==== -->

| 语法 | 说明 |
| ---- | ---- |
| `trait-property-name` | 即 kind、isa、arch 或 vendor，或默认字符常量（default-character-constant）。 |
| `trait-property-clause` | 即如 OpenMP 5.2 规范中定义的子句（clause）。 |
| `trait-property-expression` | 即标量表达式（scalar-expression）或标量整数表达式（scalar-integer-expression）。 |
| `trait-property-extension` | 即 `trait-property-name`，或 `identifier` ( `trait-property-extension` [, `trait-property-extension` [, . . .]] )，或常量整数表达式（constant-integer-expression）。 |

对于是名称列表特性的 trait-selector（device 和 target_device 特性集中的 kind、isa 和 arch），指定的 trait-property 应为 `trait-property-name`。对于这些 trait-selector，必须至少指定一个 trait-property。

对于与子句列表特性相对应的 trait-selector（construct 特性集中的 simd 特性，或 implementation 特性集中的 requires 子句），trait-property 应为 `trait-property-clause`。`trait-property-clause` 语法与匹配的 OpenMP 子句相同。requires 选择器必须至少指定一个 trait-property。

construct 上下文选择器集指定应在 OpenMP 上下文中处于活跃状态的构造特性。可以在 construct 上下文选择器中指定的 trait-selector 是上下文匹配结构的 OpenMP 指令名称。

对于 construct trait-selector 集中的 simd trait-selector-name 的 trait-property，其 `trait-property-clause` 的语法是 `omp declare simd` 编译指令的有效子句的语法，并带有该子句的相同限制。

device 和 implementation 选择器集定义应在 OpenMP 上下文的特性集中处于活跃状态的特性。target_device 选择器集指定应由 `device_num` 选择器标识的设备的目标设备特性集中处于活跃状态的特性。如果为 target_device 指定了 `device_num` 选择器，则只能指定一个 trait-property-expression。

device 和 target_device 选择器集的 kind 选择器可以指定 host、nohost 或 any。如果指定了 any，则 host 和 nohost 都不能出现在同一个选择器中。

`atomic_default_mem_order` 可以指定为 implementation 特性集的选择器。在这种情况下，只能出现单个 trait-property，并且它必须是 `omp requires` 编译指令中 `atomic_default_mem_order` 子句的有效参数之一的标识符。

requires 选择器也可以指定为 implementation 集的选择器。在这种情况下，其语法与 `omp requires` 编译指令的有效子句相同，并且适用相同的限制。

user 选择器定义了一个条件选择器，指定附加的用户定义条件。条件选择器必须包含一个 trait-property-expression，它是一个逻辑表达式；它必须求值为 true，选择器才为真。如果表达式不是常量表达式，则该选择器是动态的；否则，它是静态的。

上下文选择器的动态部分是它的 user 选择器集（如果它不是静态的）和它的 target_device 选择器集。上下文选择器的所有其他部分都是静态的。

在 `omp declare variant` 编译指令的 match 子句中，以下是上下文选择器表达式的规则：

- 对基函数形参的引用是对与该形参关联的实际参数的引用。
- 否则，上下文选择器表达式中对变量或函数的引用是对在出现上下文选择器的编译指令作用域内可访问的变量或函数的引用。

除 construct 选择器集外，每个 trait-property 只能指定一次。每个 trait-set-selector-name 在上下文选择器中只能出现一次。给定的 trait-selector-name 在上下文选择器中只能出现一次。

不能为 construct、device 或 target_device trait 选择器集指定 trait-score。

<!-- ==== PAGE 727 ==== -->

为 `device_num` 指定的表达式必须求值为非负整数值，且小于或等于调用 `omp_get_num_devices ()` 返回的值。

另请参阅
- OpenMP* 上下文
- 评分与匹配上下文选择器

## 评分与匹配上下文选择器（Score and Match Context Selectors）

如果满足以下条件，则 OpenMP* 上下文与上下文选择器兼容：

- user 特性集中指定的所有条件都求值为 true。
- implementation、device 和 construct 集定义的所有特性和特性属性在上下文对应的特性集中都处于活跃状态。
- target_device 集定义的所有特性和特性属性在对应于 `device_num` 选择器的设备的目标设备特性集中都处于活跃状态。
- 选择器的 construct 集中的选择器指定的结构排序与上下文的 construct 特性集相同。
- 对于上下文选择器中的每个选择器，指定的属性是上下文对应特性属性集的一个子集。
- 实现不会忽略任何指定的实现定义选择器。

以下附加规则适用于将某些 simd 选择器属性与 simd 特性匹配：

- 如果 n 是 m 的倍数，则选择器的 `aligned (list :n)` 属性与上下文的 `aligned (list :m)` 特性匹配。
- 如果 m 是 n 的倍数，则选择器中指定的 `simdlen (n)` 属性与上下文的 `simdlen (m)` 属性匹配。

以下算法用于为兼容的上下文选择器评分：

- 指定了 trait-score 的 trait-selector 被赋予 trait-score 表达式的值。
- 每个与上下文中的构造特性匹配的指定构造 trait-selector 被赋予值 2p-1，其中 p 是对应特性 cp 在上下文选择器指定的上下文特性集中的位置。如果与 construct 选择器集对应的特性在上下文中出现多次，则使用包含所有选择器且顺序相同的最高值上下文特性子集。
- 如果指定，kind、arch 和 isa 选择器分别被赋予值 2n、2n+1 和 2n+2，其中 n 是 construct 集中的特性数。
- 其他选择器被赋予零值。
- 赋予实现定义选择器的值由实现定义。
- 严格是另一个上下文选择器子集的上下文选择器得分为零。对于其他选择器，其最终值是所指定选择器的值之和加 1。

另请参阅
- OpenMP* 上下文
- OpenMP* 上下文选择器

## OpenMP* 卸载 SPMD/SIMT 和 SIMD 模型（Offloading SPMD/SIMT and SIMD Models）

对于英特尔 GPU，OpenMP 内核（kernel）生成支持两种编程模型：SPMD（单程序多数据，Single Program Multiple Data）和 SIMD（单指令多数据，Single Instruction Multiple Data）。主要区别在于：

- 数据并行性：SPMD 主要利用数据并行性，多个线程同时操作不同的数据元素。另一方面，SIMD 侧重于对多个数据元素执行相同的操作。
- 粒度：SPMD 通常以较粗的粒度运行，每个线程可能处理整体计算的很大一部分。SIMD 以较细的粒度运行，处理单个指令和向量化的数据元素。
- 语法：虽然 SPMD 和 SIMD 都可以使用 OpenMP 指令实现，但它们的具体指令（例如，SPMD 用 parallel for，SIMD 用 simd）反映了各自模型的特征。

OpenMP SPMD（也称为 SIMT（单指令多线程，Single Instruction Multiple Threads））模型是一种常见的 GPU 编程模型。对于以下代码片段，在内核级别，Loop-A 及其整个循环体被 SIMD8、SIMD16 或 SIMD32 向量化（例如，编译器为具有原生 SIMD8 硬件支持的英特尔® ARC GPU 生成 SIMD8、SIMD16 或 SIMD32 内核）。对于具有原生 SIMD16 硬件支持的英特尔® GPU Max 系列，Loop-A 及其整个循环体被 SIMD16 或 SIMD32 向量化；也就是说，编译器为 SIMT16 或 SIMT32 线程执行生成 SIMD16 或 SIMD32 内核。

```c
#pragma omp target teams distribute parallel for  // Loop-A is vectorized with SIMD8, SIMD16, or 
SIMD32 based on the HW width of the GPU SIMD hardware unit.
for (int a = 0; a < M; a++) {  
    code 1;
    for (int b = 0; b < N; b++) {  
        code 2;
   for (int c = 0; c < K; c++) {  
        code 3;
    code 4;
}
```

<!-- ==== PAGE 728 ==== -->

OpenMP 卸载 SPMD 模型是 OpenMP 卸载的默认模型，通过编译器选项 `-fiopenmp -fopenmp-targets=spir64` 启用。编译器生成 SIMD8、SIMD16 或 SIMD32 内核，如为外层 Loop-A 提供 8 路、16 路或 32 路 SIMT 并行支持。

OpenMP SIMD 模型是一种常见的 CPU 编程模型。英特尔 GPU 在其执行单元中具有 SIMD 引擎，这允许编译器从采用外层并行、内层 simd（outer-parallel-inner-simd）方案的良好调优 CPU 代码无缝过渡，生成显式 SIMD 代码。对于以下片段，Loop-A 及其整个循环体在内核级别不会被向量化（例如，编译器为线程执行生成 SIMD1 内核）。

```c
#pragma omp target teams distribute parallel for   // SIMD1 kernel is generated for Loop-A
for (int a = 0; a < M; a++) {  
    code 1;
    #pragma omp simd simdlen(32)                // Loop-B is vectorized with SIMD32 in the kernel
    for (int b = 0; b < N; b++) {  
        code 2;
    #pragma omp simd simdlen(8)                  // Loop-C is vectorized with SIMD8 in the 
kernel   
    for (int c = 0; c < K; c++) {  
        code 3;
    code 4;
}
```

OpenMP 卸载 SIMD 模型由编译器选项 `-fiopenmp -fopenmp-targets=spir64 -fopenmp-target-simd` 控制；它使编译器能够生成 SIMD1 内核，并在内核内部为 OpenMP SIMD 循环包含显式 SIMD 代码。该模型允许在目标区域（或内核）内的 OpenMP SIMD 循环的寄存器分配和 SIMD 宽度控制方面具有更大的灵活性。

另请参阅
- `fiopenmp, Qiopenmp` 编译器选项
- `fopenmp-target-simd, Qopenmp-target-simd` 编译器选项
- `fopenmp-targets, Qopenmp-targets` 编译器选项

## OpenMP* 高级问题（Advanced Issues）

本主题讨论如何使用 OpenMP* 库函数和环境变量，并讨论一些使用 OpenMP 提升性能的指导原则。

OpenMP 提供了特定的函数调用和环境变量。请参阅以下主题以回顾本主题中使用的主要函数和环境变量：

- OpenMP 运行时库例程
- OpenMP 环境变量

要使用这些函数调用，请包含 omp.h 头文件。此文件在编译器安装期间安装在 INCLUDE 目录中，并使用 `/Qopenmp`（Windows*）或 `-qopenmp`（Linux*）选项编译应用程序。

<!-- ==== PAGE 729 ==== -->

以下示例演示了如何使用 OpenMP 函数打印字母表，并说明了几个重要概念：

1. 当使用函数而不是编译指令（pragma）时，必须重写代码；重写可能意味着额外的调试、测试和维护工作。
2. 在没有 OpenMP 支持的情况下编译变得困难。
3. 很容易引入简单的错误，如示例所示的循环中，当线程数不是 26 的倍数时无法打印字母表中的所有字母。
4. 如果不创建自己的工作队列算法，您会失去调整循环调度的能力，而这需要付出大量额外努力。您会受限于自己的调度方式，很可能如示例所示是静态调度。

```c
#include <stdio.h>
#include <omp.h>
int main(void) {
    int i;
    omp_set_num_threads(4);
    
    #pragma omp parallel private(i)
    {
        // OMP_NUM_THREADS is not a multiple of 26,
        // which can be considered a bug in this code.
        int LettersPerThread = 26 / omp_get_num_threads();
        int ThisThreadNum = omp_get_thread_num();
        int StartLetter = 'a'+ThisThreadNum*LettersPerThread;
        int EndLetter = 'a'+ThisThreadNum*LettersPerThread+LettersPerThread;
        
        for (i=StartLetter; i<EndLetter; i++) { printf("%c", i); }
    }
    printf("\n");
    return 0;
}
```

调试多线程应用程序是一个复杂的过程，因为调试器会改变运行时性能，这可能会掩盖竞争条件。甚至打印语句也可能掩盖问题，因为它们使用同步和操作系统函数。OpenMP 本身也增加了一些复杂性，因为它通过区分私有变量和共享变量引入了额外的结构，并插入了额外的代码。支持 OpenMP 的调试器可以帮助您检查变量并单步执行线程化代码。您可以使用英特尔® Inspector 以分析方式检测许多难以发现的线程错误。有时，排除法可以帮助识别问题，而无需借助复杂的调试工具。

注意：英特尔® Inspector 已被弃用。有关更多信息，请参阅英特尔® Inspector 生命周期终止公告（End of Life Announcement）。

请记住，大多数错误都是竞争条件。大多数竞争条件是由共享变量引起的，这些变量实际上应该声明为私有。首先查看并行区域内的变量，并确保在必要时将变量声明为私有。接下来，检查在并行结构内调用的函数。默认情况下，在栈上声明的变量是私有的，但 C/C++ 关键字 static 会将变量更改为放置在全局堆上，因此对于 OpenMP 循环而言是共享的。

<!-- ==== PAGE 730 ==== -->

`default(none)` 子句可用于帮助查找那些难以发现的变量。如果指定了 `default(none)`，则每个变量都必须使用数据共享属性子句进行声明。例如：

```c
#pragma omp parallel for default(none) private(x,y) shared(a,b)
```

另一个常见错误是使用未初始化的变量。请记住，私有变量在进入并行结构时没有初始值。仅在必要时使用 `firstprivate` 和 `lastprivate` 子句初始化它们，因为这样做会增加额外的开销。

如果仍然找不到错误，请考虑缩小范围的可能性。尝试二分查找。使用并行结构上的 `if(0)` 强制并行部分重新串行化，或完全注释掉编译指令。另一种方法是将并行区域的大块强制为临界区。选择您认为包含错误的代码区域，并将其放入临界区。尝试找到一段代码，它在临界区内时突然正常工作，而不在临界区内时失败。现在查看变量，看看错误是否明显。如果仍然不起作用，请尝试通过设置编译器特定的环境变量 `KMP_LIBRARY=serial` 使整个程序以串行方式运行。

如果代码仍然无法工作，并且您没有使用任何 OpenMP API 函数调用，请在不使用 `/Qopenmp`（Windows）或 `-qopenmp`（Linux）选项的情况下编译，以确保串行版本正常工作。如果您正在使用 OpenMP API 函数调用，请使用 `/Qopenmp-stubs`（Windows）或 `-qopenmp-stubs`（Linux）选项。

### 性能（Performance）

OpenMP 多线程应用程序的性能在很大程度上取决于以下因素：

- 单线程代码的底层性能。
- CPU 利用率、空闲线程和负载均衡。
- 应用程序中由多个线程并行执行的部分所占的百分比。
- 线程之间的同步和通信量。
- 创建、管理、销毁和同步线程所需的开销，这因称为 fork-join 转换的单线程到并行或并行到单线程转换的数量而变得更糟。
- 共享资源（如内存、总线带宽和 CPU 执行单元）的性能限制。
- 由共享内存或伪共享（falsely shared）内存引起的内存冲突。

性能总是始于正确构建的并行算法或应用程序。例如，将冒泡排序并行化，即使是用手工优化的汇编语言编写的，也不是一个好的起点。请记住可扩展性；创建一个在 2 个 CPU 上运行良好的程序不如创建一个在 n 个 CPU 上运行良好的程序高效。使用 OpenMP，线程数由编译器选择，因此无论线程数多少都能良好工作的程序是非常可取的。生产者/消费者架构很少高效，因为它们是为两个线程专门设计的。

一旦算法就绪，请确保代码在目标英特尔® 架构上高效运行；单线程版本可能会带来很大帮助。关闭 `/Qopenmp`（Windows）或 `-qopenmp`（Linux）选项以生成单线程版本，或使用 `/Qopenmp-stubs`（Windows）或 `-qopenmp-stubs`（Linux）选项构建，并通过常规的优化流程运行单线程版本。

一旦您获得了单线程性能，就可以生成多线程版本并开始进行一些分析。

优化实际上是耐心、实验和实践的结合。制作模仿您的应用程序使用计算机资源方式的小测试程序，以了解哪些事情比其他事情更快。一定要尝试代码并行部分的不同调度子句。如果并行区域的开销相对于计算时间很大，您可能需要使用 if 子句来串行执行该部分。

另请参阅
- OpenMP* 运行时库例程
- 使用 OpenMP* 进行工作共享
- `qopenmp, Qopenmp`
- `qopenmp-stubs, Qopenmp-stubs`

## OpenMP* 实现定义行为（Implementation-Defined Behaviors）

本主题总结了在 OpenMP* API 规范中描述为实现定义的一些行为。有关完整列表，请参阅 OpenMP API 规范。

注意：下文中提到的内部控制变量（ICV，Internal Control Variables）在 OpenMP API 规范中有讨论。

<!-- ==== PAGE 731 ==== -->

| 名称 | 说明 |
| ---- | ---- |
| single 结构 | 第一个遇到 single 结构的线程执行结构化块。 |
| teams 结构 | 如果未指定 `num_teams` 子句，则创建的团队数等于 1。 |
| dist_schedule 子句、distribute 结构 | 如果未指定 `dist_schedule` 子句，则 distribute 结构的调度方式为 static。 |
| omp_set_num_threads 例程 | 如果参数不是正整数，则英特尔 OpenMP 实现将当前任务的 nthreads-var ICV 的第一个元素设置为 1。 |
| omp_set_max_active_levels 例程 | 如果参数是负整数，则忽略此调用并使用最后一次有效的设置。 |
| omp_get_max_active_levels 例程 | 从任何显式并行区域内调用时，omp_get_max_active_levels 区域的绑定线程集以及（如果需要）绑定区域是当前任务区域。 |
| OMP_SCHEDULE 环境变量 | 如果变量的值不符合指定格式，则 run-sched-var ICV 的值被设置为 static。 |
| OMP_NUM_THREADS 环境变量 | 如果环境变量中指定列表的任何值为负，则忽略整个列表。如果列表的任何值为零，则将该值设置为 1。 |
| OMP_PROC_BIND 环境变量 | 如果值不是 true、false 或由逗号分隔的 master（已弃用）、primary、close 或 spread 列表，则英特尔 OpenMP 实现将 bind-var ICV 的值设置为 false。 |
| OMP_DYNAMIC 环境变量 | 如果值既不是 true 也不是 false，则实现将 dyn-var ICV 的值设置为 false。 |
| OMP_NESTED 环境变量 | 如果值既不是 true 也不是 false，则实现将 nest-var ICV 的值设置为 false。 |
| OMP_STACKSIZE 环境变量 | 如果值不符合指定格式或实现无法提供指定大小的栈，则英特尔 OpenMP 实现将 stacksize-var ICV 的值设置为默认大小，根据架构不同指定为 1MB 到 4MB。在 Linux* 上，实现可以将 stacksize-var ICV 的值设置为最高 256MB，同时遵守操作系统的栈大小限制。 |

<!-- ==== PAGE 732 ==== -->

| 名称 | 说明 |
| ---- | ---- |
| OMP_MAX_ACTIVE_LEVELS 环境变量 | 如果值为负整数或大于实现可以支持的并行层级数，则英特尔 OpenMP 实现将 max-active-levels-var ICV 的值设置为 1。 |
| OMP_THREAD_LIMIT 环境变量 | 如果请求的值大于实现可以支持的线程数，或者值为负整数，则英特尔 OpenMP 实现将 thread-limit-var ICV 的值设置为特定平台上支持的最大线程数。如果请求的值为零，则实现将 thread-limit-var ICV 的值设置为 1。 |
| 运行时库定义 | 英特尔 OpenMP 实现同时提供包含文件 omp.h 和 omp-tools.h。 |

## OpenMP* 示例（Examples）

以下示例展示了如何使用 OpenMP* 功能。

### 一个简单的差分算子（A Simple Difference Operator）

此示例展示了一个简单的并行循环，其中每个迭代中的工作量不同。使用动态调度来改善负载均衡。

for 编译指令带有 nowait 子句，因为在并行区域结束时存在隐式屏障。因此，不必在 for 区域结束时也设置屏障。

```c
void for1(float a[], float b[], int n) {
  int i, j;
  #pragma omp parallel shared(a,b,n) 
  {
   #pragma omp for schedule(dynamic,1) private (i,j) nowait
    for (i = 1; i < n; i++)
       for (j = 0; j < i; j++)
         b[j + n*i] = (a[j + n*i] + a[j + n*(i-1)]) / 2.0;
  } 
}
```

<!-- ==== PAGE 733 ==== -->

### 两个差分算子：for 循环版本

此示例使用两个并行循环融合以减少 fork/join 开销。第一个 for 编译指令带有 nowait 子句，因为第二个循环中使用的所有数据与第一个循环中使用的所有数据不同。

```c
void for2(float a[], float b[], float c[], float d[], int n, int m) {
  int i, j;
  #pragma omp parallel shared(a,b,c,d,n,m) private(i,j) 
  {
    #pragma omp for schedule(dynamic,1) nowait
    for (i = 1; i < n; i++)
      for (j = 0; j < i; j++)
        b[j + n*i] = ( a[j + n*i] + a[j + n*(i-1)] )/2.0;
    #pragma omp for schedule(dynamic,1) nowait
    for (i = 1; i < m; i++)
      for (j = 0; j < i; j++)
        d[j + m*i] = ( c[j + m*i] + c[j + m*(i-1)] )/2.0;
  } 
}
```

### 两个差分算子：sections 版本

此示例演示了 sections 编译指令的使用。逻辑与前一个 for 编译指令示例相同，但它使用 sections 编译指令而不是 for 编译指令。这里的加速比限制为 2，因为只有两个工作单元，而在上面的示例中有 (n-1) + (m-1) 个工作单元。

```c
void sections1(float a[], float b[], float c[], float d[], int n, int m) {
  int i, j;
  #pragma omp parallel shared(a,b,c,d,n,m) private(i,j) 
  {
    #pragma omp sections nowait 
    {
      #pragma omp section
       for (i = 1; i < n; i++)
         for (j = 0; j < i; j++)
           b[j + n*i] = ( a[j + n*i] + a[j + n*(i-1)] )/2.0;
      #pragma omp section
       for (i = 1; i < m; i++)
         for (j = 0; j < i; j++)
           d[j + m*i] = ( c[j + m*i] + c[j + m*(i-1)] )/2.0;
     }
   } 
}
```

### 更新共享标量（Update a Shared Scalar）

此示例演示了如何使用 single 结构更新共享数组 a 的一个元素。第一个循环后的可选 nowait 被省略，因为在进入 single 结构之前有必要在循环结束时等待，以避免竞争条件。

```c
void sp_1a(float a[], float b[], int n) {
  int i;
  #pragma omp parallel shared(a,b,n) private(i) 
  {
    #pragma omp for
      for (i = 0; i < n; i++)
        a[i] = 1.0 / a[i];
      #pragma omp single
        a[0] = MIN( a[0], 1.0 );
      #pragma omp for nowait
      for (i = 0; i < n; i++)
      b[i] = b[i] / a[i];
   } 
}
```

### 更多示例（More Samples）

英特尔® oneAPI DPC++/C++ Compiler 的其他 OpenMP 代码示例可在 oneAPI Samples GitHub* 存储库中获得。另请参阅 OpenMP 网站上提供的 OpenMP API Examples 文档。
