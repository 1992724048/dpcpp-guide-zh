<!-- ==== PAGE 360 ==== -->
### shared-intel

**Windows OS：**

无

**参数：**

无

**默认：**

OFF

**描述：**

此选项使 Intel 提供的库以动态方式链接，与 `-static-intel` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

如果指定了选项 `-mcmodel=medium` 或 `-mcmodel=large`，则该选项会设置选项 `-shared-intel`。

> **注意：** 此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响设备专用编译。

**IDE 等价项：**

Visual Studio：无

Eclipse：无

**备选选项：**

无

**另请参阅：**

- static-intel 编译器选项
- qopenmp-link 编译器选项

### shared-libgcc

以动态方式链接 GNU libgcc 库。

**语法：**

Linux OS：

```
-shared-libgcc
```

Windows OS：

无

**参数：**

无

<!-- ==== PAGE 361 ==== -->
**默认：**

`-shared-libgcc` — 编译器以动态方式链接 libgcc 库。

**描述：**

此选项以动态方式链接 GNU libgcc 库，与选项 `static-libgcc` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

当您希望覆盖静态选项的默认行为（该行为会使所有库以静态方式链接）时，此选项非常有用。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- static-libgcc 编译器选项

### static

阻止与共享库链接。

**语法：**

Linux OS：

```
-static
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 除 `-static-intel` 或其默认值另行指定的情况外，编译器与共享库链接。

**描述：**

此选项阻止与共享库链接，它会使可执行文件以静态方式链接所有库。

> **注意：** 此选项不会导致没有静态版本的库进行静态链接。这些库只能以动态方式链接。

<!-- ==== PAGE 362 ==== -->
> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Visual Studio：无

Eclipse：Libraries > Link with static libraries

**备选选项：**

无

**另请参阅：**

- static-intel 编译器选项

### static-intel

使 Intel 提供的库以静态方式链接。

**语法：**

Linux OS：

```
-static-intel
```

Windows OS：

无

**参数：**

无

**默认：**

ON — Intel 提供的库以静态方式链接，以下情况除外：

- Intel OpenMP* 运行时支持库以动态方式链接。要防止此行为，请指定选项 `-qopenmp-link=static`。
- 当您指定选项 `shared` 时，Intel 库以动态方式链接。要防止此行为，当您指定 `shared` 时，还必须同时指定选项 `static-intel`。

**描述：**

此选项使 Intel 提供的库以静态方式链接，但存在某些例外情况（参见上述「默认」）。它与 `-shared-intel` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

如果在设置了选项 `-mcmodel=medium` 或 `-mcmodel=large` 时指定选项 `-static-intel`，将显示错误。

如果指定了选项 `-static-intel`，而某些 Intel 提供的库没有静态版本，将显示诊断信息。

<!-- ==== PAGE 363 ==== -->
> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- shared-intel 编译器选项
- qopenmp-link 编译器选项

### static-libgcc

以静态方式链接 GNU libgcc 库。

**语法：**

Linux OS：

```
-static-libgcc
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器以动态方式链接 GNU libgcc 库。

**描述：**

此选项以静态方式链接 GNU libgcc 库，与选项 `-shared-libgcc` 相反。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

当您希望覆盖默认行为（该行为会使库以动态方式链接）时，此选项非常有用。

> **注意：** 如果您想使用 traceback（回溯），还必须链接 libgcc 库的静态版本。该库支持打印回溯（backtrace）信息。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

<!-- ==== PAGE 364 ==== -->
**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- shared-libgcc 编译器选项
- static-libstdc++ 编译器选项

### static-libstdc++

以静态方式链接 GNU libstdc++ 库。

**语法：**

Linux OS：

```
-static-libstdc++
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器以动态方式链接 GNU libstdc++ 库。

**描述：**

此选项以静态方式链接 GNU libstdc++ 库。

此选项由发起链接的编译器驱动程序命令处理，将库名称显式添加到链接命令中。

当您希望覆盖默认行为（该行为会使库以动态方式链接）时，此选项非常有用。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- static-libgcc 编译器选项

<!-- ==== PAGE 365 ==== -->
### T

指示链接器从文件中读取链接命令。

**语法：**

Linux OS：

```
-Tfilename
```

Windows OS：

无

**参数：**

filename — 文件名。

**默认：**

OFF — 链接器不从文件中读取链接命令。

**描述：**

此选项指示链接器从文件中读取链接命令。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

### u (Linux*)

告知编译器指定的符号未定义。

**语法：**

Linux OS：

```
-u symbol
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 变量采用标准规则。

**描述：**

此选项告知编译器指定的符号未定义。

<!-- ==== PAGE 366 ==== -->
**IDE 等价项：**

无

**备选选项：**

无

### v

指定显示并执行驱动程序工具命令。

**语法：**

Linux OS：

```
-v [filename]
```

Windows OS：

无

**参数：**

filename — 要编译的源文件的名称。文件名前必须有一个空格。

**默认：**

OFF — 不显示任何工具命令。

**描述：**

此选项指定显示并执行驱动程序工具命令。

如果您在不指定源文件名的情况下使用此选项，编译器将仅显示编译器的版本。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- dryrun 编译器选项

### Wa

将选项传递给汇编器处理。

**语法：**

Linux OS：

```
-Wa,option1[,option2,...]
```

<!-- ==== PAGE 367 ==== -->
Windows OS：

无

**参数：**

option — 汇编器选项。此选项不由驱动程序处理，而是直接传递给汇编器。

**默认：**

OFF — 不向汇编器传递任何选项。

**描述：**

此选项将一个或多个选项传递给汇编器处理。如果未调用汇编器，这些选项将被忽略。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

### Wl

将选项传递给链接器处理。

**语法：**

Linux OS：

```
-Wl,option1[,option2,...]
```

Windows OS：

参见 link 选项。

**参数：**

option — 链接器选项。此选项不由驱动程序处理，而是直接传递给链接器。

**默认：**

OFF — 不向链接器传递任何选项。

**描述：**

选项 `-Wl` 将一个或多个选项传递给链接器处理。如果未调用链接器，这些选项将被忽略。

`-Wl` 选项等同于指定选项 `-Qoption,link,options`。

<!-- ==== PAGE 368 ==== -->
> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

Linux：无

Windows：/link

**另请参阅：**

- Qoption 编译器选项
- link 编译器选项

### Wp

将选项传递给预处理器。

**语法：**

Linux OS：

```
-Wp,option1[,option2,...]
```

Windows OS：

无

**参数：**

option — 预处理器选项。此选项不由驱动程序处理，而是直接传递给预处理器。

**默认：**

OFF — 不向预处理器传递任何选项。

**描述：**

此选项将一个或多个选项传递给预处理器。如果未调用预处理器，这些选项将被忽略。

此选项等同于指定选项 `-Qoption,cpp, options`。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

<!-- ==== PAGE 369 ==== -->
**另请参阅：**

- Qoption 编译器选项

### Xlinker

将链接器选项直接传递给链接器。

**语法：**

Linux OS：

```
-Xlinker option
```

Windows OS：

参见 link 选项。

**参数：**

option — 链接器选项。

**默认：**

OFF — 不直接向链接器传递任何选项。

**描述：**

此选项将链接器选项直接传递给链接器。如果指定了 `-Xlinker -shared`，则仅将 `-shared` 传递给链接器，不会为生成共享对象而做任何特殊工作来确保正确链接。`-Xlinker` 只是获取所提供的任何参数并将它们直接传递给链接器。

如果您想向链接器传递复合选项，例如 `"-L $HOME/lib"`，则必须使用以下方法：

```
-Xlinker -L -Xlinker $HOME/lib
```

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Windows

Visual Studio：无

Linux

Eclipse：Linker > Miscellaneous > Other Options

**备选选项：**

Linux：无

Windows：/link

**另请参阅：**

- shared 编译器选项
- link 编译器选项

<!-- ==== PAGE 370 ==== -->
### Zl

使库名称不出现在目标文件中。

**语法：**

Linux OS：

无

Windows OS：

```
/Zl
```

**参数：**

无

**默认：**

OFF — 默认或指定的库名称包含在目标文件中。

**描述：**

此选项使库名称不出现在目标文件中。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Windows

Visual Studio：Advanced > Omit Default Library Names

Linux

Eclipse：无

**备选选项：**

无

## 其他选项（Miscellaneous Options）

本节包含不属于特定类别的编译器选项的描述，按字母顺序列出。

### dryrun

指定仅显示而不执行驱动程序工具命令。

**语法：**

Linux OS：

```
-dryrun
```

<!-- ==== PAGE 371 ==== -->
Windows OS：

无

**参数：**

无

**默认：**

OFF — 不显示工具命令，但会执行它们。

**描述：**

此选项指定仅显示而不执行驱动程序工具命令。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- v 编译器选项

### dumpmachine

显示目标机器和操作系统配置。

**语法：**

Linux OS：

```
-dumpmachine
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器不显示目标机器或操作系统信息。

**描述：**

此选项显示目标机器和操作系统配置。不执行编译。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

<!-- ==== PAGE 372 ==== -->
**备选选项：**

无

**另请参阅：**

- dumpversion 编译器选项

### dumpversion

显示编译器的版本号。

**语法：**

Linux OS：

```
-dumpversion
```

Windows OS：

无

**参数：**

无

**默认：**

OFF — 编译器不显示编译器版本号。

**描述：**

此选项显示编译器的版本号。它不编译您的源文件。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- dumpmachine 编译器选项

### fpreview-breaking-changes

允许用户告知编译器愿意放弃向后兼容保证，并让编译器启用将在下一主版本中出现的新的向后不兼容更改。

**语法：**

Linux OS：

```
-fpreview-breaking-changes
```

<!-- ==== PAGE 373 ==== -->
Windows OS：

```
-fpreview-breaking-changes
```

**参数：**

无

**默认：**

OFF — 编译器遵循向后兼容的默认启发式规则。

**描述：**

此选项允许用户告知编译器愿意放弃向后兼容保证，并让编译器启用将在下一主版本中出现的新的向后不兼容更改。

指定的破坏性更改将在下一主版本中成为默认行为。因此，如果您愿意，可以使用此选项为那一版本做准备。

指定此选项时，它会设置宏 `__INTEL_PREVIEW_BREAKING_CHANGES`。

当此选项与选项 `-fsycl` 一起使用时，驱动程序将链接 libsycl 的另一种形式，即 libsycl-preview。

> **注意：** 要决定是否选择使用开发者所做的最新更改，请参阅发行说明（Release Notes），其中会显示每个发行版中选项 `-fpreview-breaking-release` 实际启用的内容。

**IDE 等价项：**

无

**备选选项：**

无

**示例：**

以下为使用此选项的示例：

```
> icpx -fpreview-breaking-changes -fsycl a.cpp -o a.out
> icx -fpreview-breaking-changes a.cpp -o a.out
> icpx -fpreview-breaking-changes -fiopenmp -fopenmp-targets=spir64 test.cpp
```

### help

按字母顺序显示受支持的编译器选项列表。

**语法：**

Linux OS：

```
-help
```

Windows OS：

```
/help
```

<!-- ==== PAGE 374 ==== -->
**参数：**

无

**默认：**

OFF — 除非指定了此编译器选项，否则不显示任何列表。

**描述：**

此选项按字母顺序显示受支持的编译器选项列表。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

### MP

创建多个进程，用于同时编译大量源文件。

**语法：**

Linux OS：

无

Windows OS：

```
/MP[processMax]
```

**参数：**

processMax — 可选。编译器应创建的最大进程数。

**默认：**

OFF — 使用单个进程编译源文件。

**描述：**

此选项创建多个进程，用于同时编译大量源文件。

它会使编译器创建一个或多个自身的副本，每个副本位于单独的进程中，然后这些实例同时编译源文件。在某些情况下，构建源文件的总时间可以显著缩短，从而提高性能。

如果不指定 processMax，编译器会从操作系统获取计算机上的有效处理器数，并为每个处理器创建一个进程。

此选项适用于编译，但不适用于链接或链接时代码生成。

<!-- ==== PAGE 375 ==== -->
**IDE 等价项：**

无

**备选选项：**

无

### nologo

告知编译器不显示编译器版本信息。

**语法：**

Linux OS：

无

Windows OS：

```
/nologo
```

**参数：**

无

**默认：**

OFF

**描述：**

告知编译器不显示编译器版本信息。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

Windows

Visual Studio：General > Suppress Startup Banner

Linux

Eclipse：无

**备选选项：**

无

### save-temps, Qsave-temps

告知编译器保存编译过程中创建的中间文件。

<!-- ==== PAGE 376 ==== -->
**语法：**

Linux OS：

```
-save-temps
-no-save-temps
```

Windows OS：

```
/Qsave-temps（仅限 C++）
/Qsave-temps-（仅限 C++）
无（仅限 SYCL）
```

**参数：**

无

**默认：**

Linux 系统：`-no-save-temps` — 在 Linux 系统上，编译完成后编译器会删除中间文件。

Windows 系统：保存 `.obj` 文件 — 在 Windows 系统上，编译完成后编译器仅保存中间目标文件。

**描述：**

此选项告知编译器保存编译过程中创建的中间文件。所保存文件的名称基于源文件的名称；文件保存在当前工作目录中。

如果指定了选项 `-save-temps`（Linux）或选项 `/Qsave-temps`（Windows），则会发生以下情况：

- 在 Linux 上，保存目标 `.o` 文件。
- 在 Windows 上，保存 `.obj` 目标文件。

如果在 Linux 系统上指定 `-no-save-temps`，则会发生以下情况：

- `.o` 文件被放入 /tmp 中，并在调用 ld 后删除。
- 预处理文件在编译器使用后不会被保存。

如果在 Windows 系统上指定 `/Qsave-temps-`，则会发生以下情况：

- `.obj` 文件在链接器步骤后不会被保存。
- 预处理文件在编译器使用后不会被保存。

> **注意：** 此选项仅保存编译过程中通常创建的中间文件。

**IDE 等价项：**

无

**备选选项：**

无

<!-- ==== PAGE 377 ==== -->
### showIncludes

告知编译器显示包含文件列表。

**语法：**

Linux OS：

无

Windows OS：

```
/showIncludes
```

**参数：**

无

**默认：**

OFF — 编译器不显示包含文件列表。

**描述：**

此选项告知编译器显示包含文件列表。嵌套的包含文件（从您包含的文件中再次包含的文件）也会显示。

**IDE 等价项：**

Windows

Visual Studio：Advanced > Show Includes

Linux

Eclipse：无

**备选选项：**

无

### sox

告知编译器将编译选项保存在可执行文件中。

**语法：**

Linux OS：

```
-sox[=keyword[,keyword]]
-no-sox
```

Windows OS：

无

**参数：**

keyword — 要包含的例程信息。可能的值有：

- inline — 包含每个对象中被内联的函数列表。

<!-- ==== PAGE 378 ==== -->
- profile — 当 profile 用于那些使用启用配置文件引导优化（PGO）的 Clang 选项（如 `-fprofile-use` 和 `-fprofile-instr-use`）编译的函数时，包含相关数据。
- secure — 去除目录名称以及使用这些目录名称的选项。
- secure-defines — 去除命令行中列出的定义（-D）。

**默认：**

`-no-sox` — 编译器不将这些信息字符串保存在目标文件中。

**描述：**

此选项告知编译器将编译选项保存在可执行文件中。该信息以字符串形式嵌入到每个目标文件或汇编输出中。

如果您指定不带关键字的选项 `sox`，编译器将保存组成可执行文件的对象在编译时所使用的编译器选项和版本号。

指定此选项时，磁盘上可执行文件的大小会略微增加。当您将目标文件链接为可执行文件时，链接器会将每个信息字符串放入可执行文件的头部。然后就可以使用 strings 之类的工具来确定构建可执行文件时使用了哪些选项。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**示例：**

以下为使用此选项的示例：

```
icpx -sox file.cpp
icpx -sox=inline,profile file.cpp
icpx -sox=inline -sox=profile file.cpp          // same as -sox=inline,profile
icpx -sox=inline -no-sox -sox=profile file.cpp  // same as -sox=profile
icpx -sox=secure-defines simple.cpp -D_HELLO_  // Skip including -D_HELLO_ in the .comment 
section in the ELF object file
icpx -sox=secure,secure-defines simple.cpp -I/tmp/dir -D_HELLO_    // Skip including -I/tmp/dir 
and -D_HELLO_ in the .comment section in the ELF object file
```

<!-- ==== PAGE 379 ==== -->
### sysroot

指定头文件和库所在的根目录。

**语法：**

Linux OS：

```
--sysroot=dir
```

Windows OS：

无

**参数：**

dir — 指定包含相应子目录中目标库副本的本地目录。

**默认：**

OFF — 编译器使用默认设置搜索头文件和库。

**描述：**

此选项指定头文件和库所在的根目录。

例如，如果头文件和库通常分别位于 /usr/include 和 /usr/lib，则 `--sysroot=/mydir` 会使编译器在 /mydir/usr/include 和 /mydir/usr/lib 中搜索头文件和库。

提供此选项是为了与 gcc 兼容。

> **注意：** 尽管此选项不支持 Windows 到 Windows 的本机编译器，但它支持 Windows 主机到 Linux 目标的编译器。

**IDE 等价项：**

无

**备选选项：**

无

### Tc

告知编译器将文件作为 C 源文件处理。

**语法：**

Linux OS：

无

Windows OS：

```
/Tcfilename
```

<!-- ==== PAGE 380 ==== -->
**参数：**

filename — 要作为 C 源文件处理的文件名。

**默认：**

OFF — 编译器使用默认规则来确定文件是否为 C 源文件。

**描述：**

此选项告知编译器将文件作为 C 源文件处理。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- TC 编译器选项
- Tp 编译器选项

### TC

告知编译器将所有源文件或无法识别的文件类型作为 C 源文件处理。

**语法：**

Linux OS：

无

Windows OS：

```
/TC
```

**参数：**

无

**默认：**

OFF — 编译器使用默认规则来确定文件是否为 C 源文件。

**描述：**

此选项告知编译器将所有源文件或无法识别的文件类型作为 C 源文件处理。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

<!-- ==== PAGE 381 ==== -->
**IDE 等价项：**

Windows

Visual Studio：Advanced > Compile As

Linux

Eclipse：无

**备选选项：**

无

**另请参阅：**

- TP 编译器选项
- Tc 编译器选项

### Tp

告知编译器将文件作为 C++ 源文件处理。

**语法：**

Linux OS：

无

Windows OS：

```
/Tpfilename
```

**参数：**

filename — 要作为 C++ 源文件处理的文件名。

**默认：**

OFF — 编译器使用默认规则来确定文件是否为 C++ 源文件。

**描述：**

此选项告知编译器将文件作为 C++ 源文件处理。

**IDE 等价项：**

无

**备选选项：**

无

**另请参阅：**

- TP 编译器选项
- Tc 编译器选项

### version

告知编译器显示 GCC 风格的版本信息。

<!-- ==== PAGE 382 ==== -->
**语法：**

Linux OS：

```
--version
```

Windows OS：

无

**参数：**

无

**默认：**

OFF

**描述：**

告知编译器显示 GCC 风格的版本信息。

> **注意：** 此选项仅适用于主机编译。启用设备卸载时，它不影响设备专用编译。

**IDE 等价项：**

无

**备选选项：**

无

## 已弃用和已移除的编译器选项

有时，编译器选项会被标记为「已弃用」（deprecated）。已弃用的选项在当前发行版中仍受支持，但在未来的发行版中可能不再受支持。

某些编译器选项已不再受支持并被移除。如果您使用这些选项之一，编译器会发出警告，忽略该选项，然后继续编译。

本主题列出已弃用和已移除的编译器选项，并建议可用的替换选项（如果有）。

有关编译器选项的更多信息，请参阅各个选项的详细描述。

### SYCL 的已弃用选项

下表列出了当前已弃用的选项。请注意，已弃用的选项不仅限于此列表。

| 已弃用的 Linux 和 Windows 选项 | 建议替换 |
| --- | --- |
| fsycl-explicit-simd | 无 |

### 其他已弃用选项

以下两个表列出了当前已弃用的选项。请注意，已弃用的选项不仅限于这些列表。

<!-- ==== PAGE 383 ==== -->
| 已弃用的 Linux 选项 | 建议替换 |
| --- | --- |
| daal | qdaal |
| device-math-lib | 无 |
| tbb | qtbb |

| 已弃用的 Windows 选项 | 建议替换 |
| --- | --- |
| device-math-lib | 无 |
| TP | 无 |
| Zg | 无 |

### 已移除的选项

以下两个表列出了不再受支持的选项。请注意，已移除的选项不仅限于这些列表。

| 已移除的 Linux 选项 | 建议替换 |
| --- | --- |
| c99 | std=c99 |
| check-uninit | check=uninit |
| foffload-static-lib | 无 |
| fsycl-add-targets | 无 |
| fsycl-link-huge-device-code | flink-huge-device-code |
| fsycl-link-targets | 无 |
| gcc-name and gxx-name | 无精确替换；使用 gcc-toolchain |
| std=c9x | std=c99 |
| syntax | fsyntax-only |

| 已移除的 Windows 选项 | 建议替换 |
| --- | --- |
| Qc99 | Qstd=c99 |

**产品与性能信息：** 性能因使用方式、配置及其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。公告修订版本 #20201201。

## 显示选项信息

要显示所有可用编译器选项的列表，请在命令行上指定选项 help。

要显示编译器选项的功能分组，请为选项 help 指定一个功能类别。例如，要显示影响诊断消息的选项列表，请输入以下命令之一：

<!-- ==== PAGE 384 ==== -->
Linux

```
-help diagnostics
```

Windows

```
/help diagnostics
```

有关您可以指定的其他类别的详细信息，请参见 help。

## 备选编译器选项

这些选项对 SYCL 应用程序无效。

本主题列出编译器选项的备选名称并显示主选项名称。某些备选选项名称已弃用，可能会在未来的发行版中移除。

有关编译器选项的更多信息，请参阅各个主选项的详细描述。

其中某些选项已弃用。有关更多信息，请参见「已弃用和已移除的编译器选项」。

Linux

| 备选 Linux* 选项 | 主选项名称 |
| --- | --- |
| **代码生成：** | |
| -fp | -fomit-frame-pointer |
| **高级优化：** | |
| -funroll-loops | -unroll |
| **OpenMP* 与并行处理选项：** | |
| **链接或链接器：** | |
| -i-dynamic | -shared-intel |
| -i-static | -static-intel |

Windows

| 备选 Windows* 选项 | 主选项名称 |
| --- | --- |
| **OpenMP* 与并行处理选项：** | |
| /openmp | /Qopenmp |

## 可移植性与 GCC 兼容警告选项

本节讨论可移植性选项和 GCC 兼容的警告选项。

此内容不适用于 SYCL。

### 可移植性选项

将应用程序从一种编译器移植到另一种编译器的一个挑战是确保支持您用来构建应用程序的编译器选项。Intel 编译器支持您可能正在使用的其他编译器上的许多有效选项。

第一个表列出了 Intel 编译器和 GCC 编译器均支持的编译器选项。该表之后，您会看到有关 GCC 兼容警告选项的信息。

<!-- ==== PAGE 385 ==== -->
第二个表列出了 Intel 编译器和 Microsoft C++ 编译器均支持的编译器选项。

两个编译器中任何一方独有的选项不在此主题中列出。

Linux

此表列出了 Intel 编译器和 GCC 编译器均支持的编译器选项。

```
-ansi
-B
-C
-c
-D
-dD
-dM
-E
-fargument-noalias
-fargument-noalias-global
-fcf-protection
-fdata-sections
-ffunction-sections
-f[no-]builtin
-f[no-]common
-f[no-]freestanding
-f[no-]gnu-keywords
-f[no-]inline
-f[no-]inline-functions
-f[no-]math-errno
-f[no-]operator-names
-f[no-]stack-protector
-f[no-]unsigned-bitfields
-fpack-struct
-fpermissive
-fPIC
-fpic
-fshort-enums
-fsyntax-only
```

<!-- ==== PAGE 386 ==== -->
```
-funroll-loops
-funsigned-char
-fverbose-asm
-H
-help
-I
-idirafter
-imacros
-iprefix
-iwithprefix
-iwithprefixbefore
-l
-L
-M
-march
-mcpu
-MD
-MF
-MG
-MM
-MMD
-m[no-]ieee-fp
-MP
-MQ
-msse
-msse2
-msse3
-MT
-nodefaultlibs
-nostartfiles
-nostdinc
-nostdinc++
-nostdlib
```

<!-- ==== PAGE 387 ==== -->
```
-o
-O
-O0
-O1
-O2
-O3
-Os
-p
-P
-S
-shared
-static
-std
-trigraphs
-U
-u
-v
-V
-Wall
-Werror
-W[no-]cast-qual
-W[no-]comment
-W[no-]comments
-W[no-]deprecated
-W[no-]fatal-errors
-W[no-]format-security
-W[no-]main
-W[no-]missing-declarations
-W[no-]missing-prototypes
-W[no-]overflow
-W[no-]overloaded-virtual
-W[no-]pointer-arith
-W[no-]return-type
```

<!-- ==== PAGE 388 ==== -->
```
-W[no-]strict-prototypes
-W[no-]trigraphs
-W[no-]uninitialized
-W[no-]unknown-pragmas
-W[no-]unused-function
-W[no-]unused-variable
-X
-x assembler-with-cpp
-x c
-x c++
-Xlinker
```

Intel 编译器识别许多 GCC 兼容的警告选项，但其中许多并未记录在案。

一般来说，如果编译器接受但未记录某个 GCC 兼容选项，则该选项的实现与 GCC 文档中的描述相同。

要查找有关 GCC 警告选项的 GCC 文档，您可以执行以下任一操作：

- 输入命令：`man gcc`
- 查看 GCC 网站。
- 在网上搜索「gcc warning options」。

Windows

此表列出了 Intel 编译器和 Microsoft C++ 编译器均支持的编译器选项。

有关这些选项的完整详细信息（例如下文出现 `<n>` 时其可能的值），请参阅 Microsoft Visual Studio C++ 文档。

```
/C
/c
/D<name>{=|#}<text>
/E
/EH{a|s|c|r}
/EP
/F<n>
/Fa[file]
/FA[{c|s|cs}]
/FC
/Fe<file>
/FI<file>
```

<!-- ==== PAGE 389 ==== -->
```
/Fo<file>
/fp:<model>
/Fp<file>
/FR[<file>]
/GA
/Gd
/GF
/GR[-]
/GS[-]
/Gs[<n>]
/Gy[-]
/GZ
/H<n>
/help
/I<dir>
/J
/LD
/LDd
/link
/MD
/MDd
/MT
/MTd
/nologo
/O1
/O2
/Od
/Oi[-]
/Os
/Ot
/Ox
/P
/QIfist[-]
```
