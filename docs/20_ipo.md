<!-- ==== PAGE 804 ==== -->

过程间优化（Interprocedural Optimization）

- 循环反转（Loop Reversal）
- 配置文件引导的循环展开（Profile-Guided Loop Unrolling）
- 循环剥离（Loop Peeling）
- 数据变换：Malloc 合并与 Memset 合并、内存布局更改（Data Transformation: Malloc Combining and Memset Combining, Memory Layout Change）
- 循环重新滚合（Loop Rerolling）
- Memset 与 Memcpy 识别（Memset and Memcpy Recognition）
- 语句下沉以创建完美循环嵌套（Statement Sinking for Creating Perfect Loopnests）
- 多版本化（Multiversioning）：检查包括内存引用依赖和循环次数（Trip Counts）
- 循环折叠（Loop Collapsing）

# 过程间优化（Interprocedural Optimization，IPO）

过程间优化（IPO）是一个自动化的多步骤过程，它使编译器能够分析你的代码，以确定可以从哪些特定优化中受益。

编译器可能会应用以下优化：

- 别名分析（Alias analysis）
- 自动数组转置（Automatic array transposition）
- C++ 类层次分析（C++ class hierarchy analysis）
- 常量传播（Constant propagation）
- 死调用删除（Dead call deletion）
- 死形参消除（Dead formal argument elimination）
- 死函数消除（Dead function elimination）
- 前向替换（Forward substitution）
- 间接调用转换（Indirect call conversion）
- 内联（Inlining）
- 修改/引用分析（Mod/ref analysis）
- 在寄存器中传递参数以优化调用与寄存器使用（Passing arguments in registers to optimize calls and register usage）
- 指向分析（Points-to analysis）
- 例程关键属性传播（Routine key-attribute propagation）
- 特化（Specialization）
- 结构拆分与字段重排（Structure splitting and field reordering）
- 全程序分析（Whole program analysis）

## 使用 IPO 编译（Compile with IPO）

在使用 IPO 编译每个源文件时，编译器会将源代码的中间表示（IR，Intermediate Representation）存储在模拟目标文件（mock object file）中。模拟目标文件包含的是 IR，而不是正常的目标代码。在 IPO 编译阶段，只有模拟目标文件是可见的。

## 使用 IPO 链接（Link with IPO）

当你使用 -flto 或 /Qipo 编译器选项进行链接时，编译器会被最后一次调用。编译器会对所有模拟目标文件执行 IPO。模拟目标文件必须由编译器链接，或使用 LLVM 链接工具进行链接。使用 IPO 链接时，编译器和其他链接工具会编译模拟目标文件，同时调用目标平台上提供的真实目标文件链接器。

注意：从 2024.0 版本开始，通过 Clang -mllvm 标志指定的选项不再传递到链接器选项处理中。请改用 -Wl 选项将选项传递给链接器。例如，要将 -lto-debug-options 选项传递给链接器，请使用：

```sh
-Wl,-plugin-opt,-lto-debug-options
```

<!-- ==== PAGE 805 ==== -->

## 全程序分析（Whole Program Analysis）

编译器支持大量的 IPO 优化，当满足全程序条件时，这些优化可以被应用，或其有效性可以大幅提高。

在分析过程中，编译器会读取模拟文件、目标文件和库文件中的所有中间表示（IR），以确定所有引用是否都已解析，以及给定符号是否定义在模拟目标文件中。对于数据和函数而言，模拟目标文件中 IR 所包含的符号都是基于全程序分析结果进行操作的候选对象。

全程序分析有两种类型：对象读取器方法和表方法。如果任一类型的全程序分析确定存在全程序条件，就可以应用大多数优化；然而，某些优化需要对象读取器方法的结果，而某些优化需要表方法的结果。

### 对象读取器方法（Object Reader Method）

在对象读取器方法中，对象读取器模拟原生链接器的行为，尝试解析应用程序中的符号。如果所有符号都被解析，则满足全程序条件。这种类型的全程序分析更有可能检测到全程序条件。

### 表方法（Table Method）

在表方法中，编译器分析模拟目标文件并生成调用图（call-graph）。

编译器包含关于所有重要语言专用库（如 libc）中所有函数的详细表。在第二种方法中，编译器为应用程序构建调用图。然后编译器将函数表与应用程序调用图进行比较。对于调用图中每个未解析的函数，编译器会尝试在编译器表中为每个未解析函数查找条目来解析这些调用。如果编译器能够解析这些函数调用，则存在全程序条件。

另请参阅

- 过程间优化选项（Interprocedural Optimization Options）

## 过程间优化选项（Interprocedural Optimization Options）

- ipo, Qipo
- O

## 使用过程间优化（Use Interprocedural Optimization）

本主题讨论如何从命令行使用 IPO。

### 使用 IPO 编译和链接（Compile and Link Using IPO）

要启用 IPO，你首先需要编译每个源文件，然后链接生成的目标文件。

#### Linux

1. 使用 ipo 编译器选项编译源文件：

```sh
icpx -ipo -c a.cpp b.cpp c.cpp
```

该命令生成 a.o、b.o 和 c.o 目标文件。

使用 -c 编译器选项可以在生成 .o 目标文件后停止编译。输出文件包含与已编译源文件对应的编译器中间表示（IR）。

2. 链接生成的文件。以下示例命令将生成名为 app 的可执行文件：

```sh
icpx -ipo -o app a.o b.o c.o
```

该命令会对包含 IR 的对象调用编译器，并创建一组新的待链接对象列表。

<!-- ==== PAGE 806 ==== -->

可以将前面步骤中单独的编译和链接命令合并为一条命令，例如：

```sh
icpx -ipo -o app a.cpp b.cpp c.cpp
```

示例中所示的 icpx 命令会调用 GCC ld 来链接指定的目标文件并生成可执行应用程序，该应用程序由 -o 选项指定。

虽然 Linux 的默认链接器是标准的伯克利软件发行版（Berkeley Free Distribution），你也可以通过 -fuse-ld=lld 在命令行上指定 LLVM 项目的链接器 LLD。

#### Windows

1. 使用 /Qipo 编译器选项编译源文件：

```sh
icx /Qipo /c a.cpp b.cpp c.cpp
```

该命令生成 a.obj、b.obj 和 c.obj 目标文件。

使用 /c 编译器选项可以在生成 .obj 文件后停止编译。输出文件包含与已编译源文件对应的编译器中间表示（IR）。

2. 链接生成的文件。以下示例命令将生成名为 app 的可执行文件：

```sh
icx /Qipo /Feapp a.obj b.obj c.obj
```

该命令会对包含 IR 的对象调用编译器，并创建一组新的待链接对象列表。

可以将前面步骤中单独的编译和链接命令合并为一条命令，例如：

```sh
icx /Qipo /Feapp a.cpp b.cpp c.cpp
```

示例中所示的 icx 命令会调用 link.exe 来链接指定的目标文件并生成可执行应用程序，该应用程序由 /Fe 选项指定。

对于 Windows，唯一可用的链接器是 LLD；如果你使用 /Qipo，则默认指定该链接器。

注意：Linux：使用 icpx 可以让编译器自动使用标准 C++ 库；icx 则不会自动使用标准 C++ 库。

Intel 链接工具会模拟以 -O0（Linux）和 /Od（Windows）选项编译时的行为。

如果对一系列目标文件应用多文件 IPO，而这些目标文件中没有一个是模拟目标文件，则不会执行多文件 IPO。这些目标文件只是简单地用链接器进行链接。

注意：从 2024.0 版本开始，通过 Clang -mllvm 标志指定的选项不再传递到链接器选项处理中。请改用 -Wl 选项将选项传递给链接器。例如，要将 -lto-debug-options 选项传递给链接器，请使用：

```sh
-Wl,-plugin-opt,-lto-debug-options
```

另请参阅

- c 编译器选项
- o 编译器选项
- Fe 编译器选项
- ipo, Qipo 编译器选项

<!-- ==== PAGE 807 ==== -->

- O 编译器选项

## 性能注意事项（Performance Considerations）

### IPO 相关性能问题（IPO-Related Performance Issues）

使用 IPO 时，有一些通用的优化指导原则需要牢记：

- 对非常大的程序使用 IPO 可能会触发其他编译器优化阶段的内部限制。
- 编译器没有足够的中间表示（IR）覆盖范围来进行全程序分析的应用程序，其性能可能不如 IR 信息完整的应用程序。

除了这些通用指导原则外，使用 IPO 时还应避免一些做法。以下列表总结了应避免的操作：

- 不要将其他编译器为你的应用程序生成的模拟目标文件用于 IPO 编译的链接阶段。Intel 编译器无法检查其他编译器生成的模拟目标文件以寻找优化机会。
- 在脚本中使用 IPO 时，请确保更新 make 文件以调用 LLVM 链接器。你可以使用 -fuse-ld=lld 选项告诉编译器使用 lld 链接器。

另请参阅

- ipo, Qipo 编译器选项
- O 编译器选项

## 从 IPO 对象创建库（Create a Library from IPO Objects）

库通常使用库管理器创建，例如 Linux 上的 llvm-ar 或 Windows 上的 llvm-lib。给定一组对象，库管理器会将这些对象插入到命名库中，以供后续链接步骤使用。

### Linux

使用 llvm-ar 从一组对象创建库。例如，以下命令创建名为 user.a 的库，其中包含 a.o 和 b.o 对象：

```sh
llvm-ar cru user.a a.o b.o
```

### Windows

使用 llvm-lib 创建 IPO 模拟目标文件的库，并在命令行上链接它们。

例如：

1. 假设你使用类似以下的命令创建三个模拟目标文件：

```sh
icx /c /Qipo a.cpp b.cpp c.cpp
```

2. 进一步假设 a.obj 包含 main 子程序。使用类似以下的命令创建库：

```sh
llvm-lib -out:main.lib b.obj c.obj
```

3. 使用类似以下的命令链接库和主程序目标文件：

```sh
icx -fuse-ld=lld a.obj main.lib -o result.exe
```

另请参阅

- static 编译器选项

<!-- ==== PAGE 808 ==== -->

## 函数的内联展开（Inline Expansion of Functions）

内联函数展开不要求应用程序满足 IPO 通常要求的全程序分析条件；因此，这种优化是过程间优化（IPO）中最重要的优化之一。对于编译器认为执行频繁的函数调用，编译器通常会决定用函数本身的代码替换调用指令。

在编译器中，内联函数展开更频繁地应用于相对较小的用户函数，而不是相对较大的函数。这种优化通过执行以下操作来提高应用程序性能：

- 消除为函数调用设置参数的需要。
- 消除函数调用分支。
- 传播常量。

函数内联可以通过消除函数调用的运行时开销来缩短执行时间；然而，函数内联会增加代码大小、代码复杂度和编译时间。一般来说，当你指示编译器执行函数内联时，编译器可以在更大的上下文中检查源代码，并找到更多应用优化的机会。

指定 [Q]ip 编译器选项（单文件 IPO）会使编译器对当前源文件内定义的过程的调用执行内联函数展开；相反，指定 [Q]ipo 编译器选项（多文件 IPO）会使编译器对其他文件中定义的过程的调用执行内联函数展开。

警告：在某些情况下，使用 [Q]ip 和 [Q]ipo 的 Windows 选项会显著增加编译时间和代码大小。

### 选择要内联的例程（Select Routines for Inlining）

编译器会尝试选择内联展开对程序性能带来最大益处的例程。该选择使用默认启发式算法完成。如果你使用 [Q]prof-use 编译器选项，编译器使用的内联启发式算法会有所不同。

当你将 PGO 与 [Q]ip 或 [Q]ipo 一起使用时，编译器会遵循以下指导原则应用启发式算法：

- 默认启发式算法根据为程序收集的配置文件信息，专注于执行最频繁的调用点。
- 默认启发式算法始终内联满足最小内联标准的非常小的函数。

### 将 IPO 与 PGO 一起使用（Use IPO with PGO）

将 IPO 与 PGO 结合使用通常比单独使用 IPO 产生更好的结果。PGO 生成的动态分析信息通常可以提供比 IPO 中使用的静态分析信息更好的优化机会。

编译器使用源代码的特征来估计哪些函数调用执行得最频繁。它会将这些估计应用于上述基于 PGO 的指导原则。基于源代码静态特征的频率估计并不总是准确的。

### 库函数的内联展开（Inline Expansion of Library Functions）

默认情况下，编译器会在调用点自动内联（展开）许多标准库和数学库函数，这通常会带来更快的计算速度。

libirc、libm 或 svml 库中的许多例程，针对 Intel 微处理器进行了比针对非 Intel 微处理器更高度优化的实现。
