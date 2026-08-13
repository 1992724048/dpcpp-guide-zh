<!-- ==== PAGE 272 ==== -->
另请参阅
- Yu 编译器选项
- Fp 编译器选项

### Yu

告诉编译器使用预编译头文件（precompiled header file）。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/Yu[filename]`

**参数（Arguments）**

- `filename` — 是通过 `#include` 预处理器指令包含在源文件中的 C/C++ 头文件的名称。

**默认（Default）**

- OFF — 除非编译器被告知要这样做，否则它不使用预编译头文件。

**说明（Description）**

此选项告诉编译器使用预编译头（PCH）文件。当所有源文件使用同一个 .pch 文件时，它支持多个源文件。
编译器将头文件之前出现的所有代码视为已预编译。它会跳转到与该头文件关联的 `#include` 指令之后，使用 PCH 文件中包含的代码，然后编译 filename 之后的所有代码。
如果未指定 filename，编译器将使用基于源文件名称命名的 PCH 文件。如果指定了 `/Fp` 选项，它将使用该选项指定的 PCH 文件。
指定此选项时，编译器会忽略指定文件 `#include` 语句之前的所有文本，包括声明。
此选项不能与 `/Yc` 选项在同一个编译中使用。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Precompiled Headers > Precompiled Header
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

考虑以下示例命令：

```text
icx /c /Yuheader.h bar.cpp
```

使用的 PCH 文件名为 header.pch。

在以下命令行中，未指定文件名：

```text
icx /Yu bar.cpp
```

使用的 PCH 文件名为 bar.pch。

在以下命令行中，未指定文件名，但指定了 `/Fp` 选项：

```text
icx /Yu /Fpprecomp bar.cpp
```

使用的 PCH 文件名为 precomp.pch。

另请参阅
- Yc 编译器选项

### Zi, Z7, ZI

告诉编译器在目标（.obj）文件或项目数据库（PDB）文件中生成完整调试信息（debugging information）。

**语法（Syntax）**

- Linux OS：参见 g 选项。
- Windows OS：
  - `/Zi`
  - `/Z7`
  - `/ZI`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 不生成任何调试信息。

**说明（Description）**

`/Z7` 选项告诉编译器在目标（.obj）文件中生成符号调试信息，供调试器（debugger）使用。编译器不会生成 .pdb 文件。
`/ZI` 选项是 `/Zi` 选项的同义词。
`/Zi` 选项告诉编译器在程序数据库（PDB）文件中生成符号调试信息，供调试器使用。类型信息放在 .pdb 文件中，而不是 .obj 文件中，与 `/Z7` 选项相比，生成的目标文件更小。
指定 `/Zi` 选项时，会创建两个 PDB 文件：

<!-- ==== PAGE 273 ==== -->
<!-- ==== PAGE 274 ==== -->
- 编译器创建程序数据库 project.pdb。如果在没有项目的情况下编译文件，编译器会创建一个名为 vcx0.pdb 的数据库，其中 x 表示 Visual C++ 的主版本号，例如 vc140.pdb。该文件存储各个目标文件的全部调试信息，并驻留在与项目 makefile 相同的目录中。如果要更改此名称，请使用 `/Fd` 选项。
- 链接器（linker）创建程序数据库 executablename.pdb。该文件存储 .exe 文件的所有调试信息，并驻留在 debug 子目录中。它包含完整的调试信息，包括函数原型，而不仅仅是 vcx0.pdb 中的类型信息。

两个 PDB 文件都支持增量更新（incremental updates）。链接器还会将 .pdb 文件的路径嵌入到它创建的 .exe 或 .dll 文件中。
编译器不支持在可汇编文件中生成调试信息。如果指定这些选项，生成的目标文件将包含调试信息，但可汇编文件不会。
这些选项会关闭 `/O2` 选项，并使 `/Od` 成为默认值，除非在同一命令行中显式指定了 `/O2`（或更高）选项。
有关 `/Z7`、`/Zi` 和 `/ZI` 选项的更多信息，请参阅 Microsoft 文档。

**IDE 等效项（IDE Equivalent）**

- Visual Studio：General > Generate Debug Information
- Eclipse：无

**备用选项（Alternate Options）**

- Linux：`-g`
- Windows：无

另请参阅
- g 编译器选项
- debug（Windows*）编译器选项

## Preprocessor Options（预处理器选项）

本节包含与预处理相关的编译器选项说明。这些选项按字母顺序列出。

### B

指定可用于查找包含文件（include files）、库和可执行文件的目录。

**语法（Syntax）**

- Linux OS：`-Bdir`
- Windows OS：无

<!-- ==== PAGE 275 ==== -->
**参数（Arguments）**

- `dir` — 要使用的目录。如有必要，编译器会在 dir 末尾添加目录分隔符。

**默认（Default）**

- OFF — 编译器在 PATH 环境变量（environment variable）中指定的目录中查找文件。

**说明（Description）**

此选项指定一个可用于查找包含文件、库和可执行文件的目录。
编译器使用 dir 作为前缀。
对于包含文件，dir 转换为 `-I/dir/include`。此命令添加到传递给预处理器（preprocessor）的包含项的前面。
对于库，dir 转换为 `-L/dir`。此命令在添加系统库之前添加到标准 `-L` 包含项的前面。
对于可执行文件，如果 dir 包含工具名称（如 ld 或 as），编译器将使用该工具，而不是默认目录中的工具。
编译器在 dir/include 中查找包含文件，而库文件在 dir 中查找。
在 Linux* 系统上，实现此选项行为的另一种方式是使用环境变量 GCC_EXEC_PREFIX。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### C

在预处理后的源输出中保留注释。

**语法（Syntax）**

- Linux OS：`-C`
- Windows OS：`/C`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 预处理后的源输出中不保留注释。

**说明（Description）**

此选项在预处理后的源输出中放置（或保留）注释。
但预处理指令之后的注释不会被保留。

<!-- ==== PAGE 276 ==== -->
**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Keep Comments
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

以下命令使编译器在 prog1.i 预处理文件中保留注释。

- Linux：

```text
icpx -C -P prog1.cpp prog2.cpp
```

- Windows：

```text
icx /C /P prog1.cpp prog2.cpp
```

### D

定义可与可选值关联的宏名称。

**语法（Syntax）**

- Linux OS：`-Dname[=value]`
- Windows OS：`/Dname[=value]`

**参数（Arguments）**

- `name` — 宏的名称。
- `value` — 可选的整数或用双引号分隔的可选字符串；例如 Dname=string。

**默认（Default）**

- OFF — 仅定义默认符号或宏。

**说明（Description）**

定义可与可选值关联的宏名称。此选项等效于 `#define` 预处理器指令。
如果未指定值，则 name 被定义为 "1"。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Preprocessor Definitions

<!-- ==== PAGE 277 ==== -->
- Linux：Eclipse：Preprocessor > Preprocessor Definitions

**备用选项（Alternate Options）**

- 无

**示例（Example）**

要定义名为 SIZE、值为 100 的宏，请输入以下命令：

- Linux：

```text
icpx -DSIZE=100 prog1.cpp
```

- Windows：

```text
icx /DSIZE=100 prog1.cpp
```

如果定义宏但未赋值，编译器默认宏的值为 1。

另请参阅
- 附加预定义宏（Additional Predefined Macros）

### dD, QdD

与 `-dM` 选项相同，但在预处理后的源中输出 `#define` 指令。

**语法（Syntax）**

- Linux OS：`-dD`
- Windows OS：`/QdD`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不输出 `#define` 指令。

**说明（Description）**

与 `-dM` 相同，但在预处理后的源中输出 `#define` 指令。要使用此选项，还必须指定 E 选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### dM, QdM

告诉编译器输出预处理后生效的宏定义。

<!-- ==== PAGE 278 ==== -->
**语法（Syntax）**

- Linux OS：`-dM`
- Windows OS：`/QdM`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器在预处理后不输出宏定义。

**说明（Description）**

此选项告诉编译器输出预处理后生效的宏定义。要使用此选项，还必须指定 E 选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- E 编译器选项

### E

使预处理器将输出发送到 stdout。

**语法（Syntax）**

- Linux OS：`-E`
- Windows OS：`/E`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 预处理后的源文件输出到编译器。

**说明（Description）**

此选项使预处理器将输出发送到 stdout。文件完成预处理后，编译停止。
指定此选项时，编译器的预处理器会展开源模块并将结果写入 stdout。预处理后的源包含 `#line` 指令，编译器使用这些指令来确定源文件和行号。

<!-- ==== PAGE 279 ==== -->
**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

要对两个源文件进行预处理并将其写入 stdout，请输入以下命令：

- Linux：

```text
icpx -E prog1.cpp prog2.cpp
```

- Windows：

```text
icx /E prog1.cpp prog2.cpp
```

### EP

使预处理器将输出发送到 stdout，省略 `#line` 指令。

**语法（Syntax）**

- Linux OS：`-EP`
- Windows OS：`/EP`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 预处理后的源文件输出到编译器。

**说明（Description）**

此选项使预处理器将输出发送到 stdout，省略 `#line` 指令。
如果还指定了 P 选项，预处理器将把结果（不含 `#line` 指令）写入文件，而不是 stdout。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Preprocess Suppress Line Numbers
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 280 ==== -->
**示例（Example）**

要在省略 `#line` 指令的情况下预处理到 stdout，请输入以下命令：

- Linux：

```text
icpx -EP prog1.cpp prog2.cpp
```

- Windows：

```text
icx /EP prog1.cpp prog2.cpp
```

### FI

告诉预处理器将指定文件名作为头文件包含。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/FIfilename`

**参数（Arguments）**

- `filename` — 要作为头文件包含的文件名。

**默认（Default）**

- OFF — 编译器使用默认头文件。

**说明（Description）**

此选项告诉预处理器将指定文件名作为头文件包含。
使用 `/FI` 指定的文件在主源文件第一行之前包含到编译中。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Advanced > Forced Include File
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

### H, QH

告诉编译器显示包含文件顺序并继续编译。

**语法（Syntax）**

- Linux OS：`-H`

<!-- ==== PAGE 281 ==== -->
- Windows OS：`/QH`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 照常编译。

**说明（Description）**

此选项告诉编译器显示包含文件顺序并继续编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### I

指定搜索包含文件的附加目录。

**语法（Syntax）**

- Linux OS：`-Idir`
- Windows OS：`/Idir`

**参数（Arguments）**

- `dir` — 用于搜索的附加目录。

**默认（Default）**

- OFF — 搜索默认目录以查找包含文件。

**说明（Description）**

此选项指定搜索包含文件的附加目录。要在命令行上指定多个目录，请为每个目录重复包含选项。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：General > Additional Include Directories
- Linux：Eclipse：Preprocessor > Additional Include Directories

<!-- ==== PAGE 282 ==== -->
**备用选项（Alternate Options）**

- 无

### idirafter

将目录添加到第二个包含文件搜索路径。

**语法（Syntax）**

- Linux OS：`-idirafterdir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 要添加的目录名称。

**默认（Default）**

- OFF — 包含文件搜索路径包括某些默认目录。

**说明（Description）**

此选项将目录添加到第二个包含文件搜索路径（在 `-I` 之后）。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### imacros

允许指定在翻译单元（translation unit）中其他头文件之前包含的头文件。

**语法（Syntax）**

- Linux OS：`-imacros filename`
- Windows OS：无

**参数（Arguments）**

- `filename` — 头文件名称。

**默认（Default）**

- OFF

<!-- ==== PAGE 283 ==== -->
**说明（Description）**

允许指定在翻译单元中其他头文件之前包含的头文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### iprefix

允许指示引用包含头文件的目录的前缀。

**语法（Syntax）**

- Linux OS：`-iprefix prefix`
- Windows OS：无

**参数（Arguments）**

- `prefix` — 要使用的前缀。

**默认（Default）**

- OFF — 不包含前缀。

**说明（Description）**

用于指示引用包含头文件的目录的前缀的选项。将 prefix 与 `-iwithprefix` 选项一起用作前缀。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### iquote

将目录添加到用引号（而非尖括号）包含的文件的包含文件搜索路径前面。

**语法（Syntax）**

- Linux OS：`-iquote dir`
- Windows OS：无

<!-- ==== PAGE 284 ==== -->
**参数（Arguments）**

- `dir` — 要添加的目录名称。

**默认（Default）**

- OFF — 编译器不会将目录添加到包含文件搜索路径前面。

**说明（Description）**

将目录添加到用引号（而非尖括号）包含的文件的包含文件搜索路径前面。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### isystem

指定要添加到系统包含路径开头的目录。

**语法（Syntax）**

- Linux OS：`-isystemdir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 要添加到系统包含路径的目录。

**默认（Default）**

- OFF — 使用默认系统包含路径。

**说明（Description）**

此选项指定要添加到系统包含路径的目录。编译器在搜索 `-I` 编译器选项指定的所有目录之后、搜索标准系统目录之前，在指定目录中查找包含文件。
在 Linux* 系统上，此选项用于与 gcc 兼容。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 285 ==== -->
### iwithprefix

将目录追加到 `-iprefix` 传入的前缀，并将其放在包含目录末尾的包含搜索路径上。

**语法（Syntax）**

- Linux OS：`-iwithprefixdir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 包含目录。

**默认（Default）**

- OFF

**说明（Description）**

此选项将目录追加到 `-iprefix` 传入的前缀，并将其放在包含目录末尾的包含搜索路径上。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### iwithprefixbefore

与 `-iwithprefix` 类似，只是包含目录与 `-I` 命令行包含目录放在同一位置。

**语法（Syntax）**

- Linux OS：`-iwithprefixbeforedir`
- Windows OS：无

**参数（Arguments）**

- `dir` — 包含目录。

**默认（Default）**

- OFF

<!-- ==== PAGE 286 ==== -->
**说明（Description）**

与 `-iwithprefix` 类似，只是包含目录与 `-I` 命令行包含目录放在同一位置。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### M, QM

告诉编译器为每个源文件生成 makefile 依赖行。

**语法（Syntax）**

- Linux OS：`-M`
- Windows OS：`/QM`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不会为每个源文件生成 makefile 依赖行。

**说明（Description）**

此选项告诉编译器根据源文件中找到的 `#include` 行为每个源文件生成 makefile 依赖行。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MD, QMD

预处理并编译，生成包含以 .d 扩展名结尾的依赖信息的输出文件。

**语法（Syntax）**

- Linux OS：`-MD`
- Windows OS：`/QMD`

<!-- ==== PAGE 287 ==== -->
**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不生成依赖信息。

**说明（Description）**

预处理并编译，生成包含以 .d 扩展名结尾的依赖信息的输出文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MF, QMF

告诉编译器在文件中生成 makefile 依赖信息。

**语法（Syntax）**

- Linux OS：`-MFfilename`
- Windows OS：`/QMFfilename`

**参数（Arguments）**

- `filename` — 应放置 makefile 依赖信息的文件名。

**默认（Default）**

- OFF — 编译器不会在文件中生成 makefile 依赖信息。

**说明（Description）**

此选项告诉编译器在文件中生成 makefile 依赖信息。要使用此选项，还必须指定 `/QM` 或 `/QMM`。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- QM 编译器选项
- QMM 编译器选项

<!-- ==== PAGE 288 ==== -->
### MG, QMG

告诉编译器为每个源文件生成 makefile 依赖行。

**语法（Syntax）**

- Linux OS：`-MG`
- Windows OS：`/QMG`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不会在文件中生成 makefile 依赖信息。

**说明（Description）**

此选项告诉编译器为每个源文件生成 makefile 依赖行。它与 `/QM` 类似，但将缺失的头文件视为生成的文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- QM 编译器选项

### MM, QMM

告诉编译器为每个源文件生成 makefile 依赖行。

**语法（Syntax）**

- Linux OS：`-MM`
- Windows OS：`/QMM`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不会在文件中生成 makefile 依赖信息。

**说明（Description）**

此选项告诉编译器为每个源文件生成 makefile 依赖行。它与 `/QM` 类似，但不包括系统头文件。

<!-- ==== PAGE 289 ==== -->
**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- QM 编译器选项

### MMD, QMMD

告诉编译器生成包含依赖信息的输出文件。

**语法（Syntax）**

- Linux OS：`-MMD`
- Windows OS：`/QMMD`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不生成包含依赖信息的输出文件。

**说明（Description）**

此选项告诉编译器预处理并编译文件，然后生成包含依赖信息的输出文件（扩展名为 .d）。
它与 `/QMD` 类似，但不包括系统头文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MQ, QMQ

更改依赖生成的默认目标规则。

**语法（Syntax）**

- Linux OS：`-MQtarget`
- Windows OS：`/QMQtarget`

<!-- ==== PAGE 290 ==== -->
**参数（Arguments）**

- `target` — 要使用的目标规则。

**默认（Default）**

- OFF — 默认目标规则适用于依赖生成。

**说明（Description）**

此选项更改依赖生成的默认目标规则。它与 `-MT`（和 `/QMT`）类似，但会引用特殊 Make 字符。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### MT, QMT

更改依赖生成的默认目标规则。

**语法（Syntax）**

- Linux OS：`-MTtarget`
- Windows OS：`/QMTtarget`

**参数（Arguments）**

- `target` — 要使用的目标规则。

**默认（Default）**

- OFF — 默认目标规则适用于依赖生成。

**说明（Description）**

此选项更改依赖生成的默认目标规则。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### nostdinc++

不要在 C++ 的标准目录中搜索头文件，但搜索其他标准目录。

<!-- ==== PAGE 291 ==== -->
**语法（Syntax）**

- Linux OS：`-nostdinc++`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF

**说明（Description）**

不要在 C++ 的标准目录中搜索头文件，但搜索其他标准目录。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### P

告诉编译器停止编译过程并将结果写入文件。

**语法（Syntax）**

- Linux OS：`-P`
- Windows OS：`/P`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 执行正常编译。

**说明（Description）**

此选项告诉编译器在 C 或 C++ 源文件完成预处理后停止编译过程，并将结果写入按编译器默认文件命名约定命名的文件。
在 Linux 系统上，此选项使预处理器展开源模块并将输出定向到 .i 文件，而不是 stdout。与 `-E` 选项不同，在 Linux 上 `-P` 的输出不包含 `#line` 行号指令。默认情况下，预处理器使用源文件名的前缀加 .i 扩展名创建输出文件名。可以使用 `-o` 选项更改此设置。

<!-- ==== PAGE 292 ==== -->
**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Generate Preprocessed File
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- Linux：`-F`
- Windows：无

### TP

告诉编译器将所有源文件或无法识别的文件类型作为 C++ 源文件处理。这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/TP`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器使用默认规则确定文件是否为 C++ 源文件。

**说明（Description）**

此选项告诉编译器将所有源文件或无法识别的文件类型作为 C++ 源文件处理。
这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。Kc++ 的替代选项是 `-x c++`；`/TP` 的替代选项是 `/Tp<file>`。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Advanced > Compile As
- Linux：Eclipse：无

<!-- ==== PAGE 293 ==== -->
**备用选项（Alternate Options）**

- Linux：`-x c++`
- Windows：`/Tp`

### U

取消指定宏当前生效的任何定义。

**语法（Syntax）**

- Linux OS：`-Uname`
- Windows OS：`/Uname`

**参数（Arguments）**

- `name` — 要取消定义的宏名称。

**默认（Default）**

- OFF — 宏定义在取消定义之前一直生效。

**说明（Description）**

此选项取消指定宏当前生效的任何定义。它等效于 `#undef` 预处理指令。
在 Windows 系统上，使用 `/u` 选项取消所有先前定义的预处理器值。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Undefine Preprocessor Definitions
- Linux：Eclipse：Preprocessor > Undefine Preprocessor Definitions

**备用选项（Alternate Options）**

- 无

**示例（Example）**

要取消定义宏，请输入以下命令：

- 在 Windows 系统上：

```text
icx /Uia64 prog1.cpp
```

- 在 Linux 系统上：

```text
icpx -Uia64 prog1.cpp
```

如果尝试取消定义 ANSI C 宏，编译器将发出错误：

```text
invalid macro undefinition: <name of macro>
```

另请参阅

<!-- ==== PAGE 294 ==== -->
### undef

禁用所有预定义宏。

**语法（Syntax）**

- Linux OS：`-undef`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 已定义的宏在取消定义之前一直生效。

**说明（Description）**

此选项禁用所有预定义宏。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### X

从包含文件搜索路径中移除标准目录。

**语法（Syntax）**

- Linux OS：`-X`
- Windows OS：`/X`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 标准目录在包含文件搜索路径中。

**说明（Description）**

此选项从包含文件搜索路径中移除标准目录。
在 Linux* 系统上，指定 `-X`（或 `-noinclude`）可防止编译器在 /usr/include 中搜索 INCLUDE 语句中指定的文件。

<!-- ==== PAGE 295 ==== -->
可以将此选项与 I 选项一起使用，以防止编译器搜索包含文件的默认路径，并指示它使用备用路径。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Preprocessor > Ignore Standard Include Path
- Linux：Eclipse：Preprocessor > Ignore Standard Include Path

**备用选项（Alternate Options）**

- Linux：`-nostdinc`
- Windows：无

另请参阅
- I 编译器选项

## Component Control Options（组件控制选项）

本节包含与组件控制相关的编译器选项说明。这些选项按字母顺序列出。

### Qoption

将选项传递给指定工具。

**语法（Syntax）**

- Linux OS：`-Qoption,string,options`
- Windows OS：`/Qoption,string,options`

**参数（Arguments）**

- `string` — 工具的名称。
- `options` — 为指定工具提供的一个或多个以逗号分隔的有效选项。请注意，某些工具可能要求选项出现在引号（" "）内。

**默认（Default）**

- OFF — 不向工具传递选项。

**说明（Description）**

此选项将选项传递给指定工具。
如果参数包含空格或制表符，必须将整个参数括在引号（" "）中。必须用逗号分隔多个参数。
string 可以是以下任一值：

<!-- ==== PAGE 296 ==== -->
- cpp — 表示编译器的预处理器。
- c — 表示 Intel® oneAPI DPC++/C++ Compiler。
- asm — 表示汇编器。
- link — 表示链接器。
- 在 Windows* 系统上，还提供以下值：
- masm — 表示 Microsoft 汇编器。
- 在 Linux* 系统上，还提供以下值：
- as — 表示汇编器。
- gas — 表示 GNU 汇编器。
- ld — 表示加载器（loader）。
- gld — 表示 GNU 加载器。
- lib — 表示附加库。
- crt — 表示链接到可执行文件中的 crt%.o 文件，它们包含执行开始的位置。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

## Language Options（语言选项）

本节包含与语言兼容性、一致性（合规）等相关的编译器选项说明。这些选项按字母顺序列出。

### ansi

启用与 gcc ansi 选项的语言兼容性。

**语法（Syntax）**

- Linux OS：`-ansi`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 对 GNU C++ 的支持强于对 ANSI C 的支持。

**说明（Description）**

此选项启用与 gcc 的 `-ansi` 选项的语言兼容性，并提供与该选项相同级别的 ANSI 标准一致性（合规）。

<!-- ==== PAGE 297 ==== -->
如果需要严格的 ANSI 一致性，请使用 `-strict-ansi` 选项。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Language > ANSI Conformance

**备用选项（Alternate Options）**

- 无

### fno-gnu-keywords

告诉编译器不要将 typeof 识别为关键字。

**语法（Syntax）**

- Linux OS：`-fno-gnu-keywords`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 识别关键字 typeof。

**说明（Description）**

告诉编译器不要将 typeof 识别为关键字。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fno-operator-names

禁用对标准中指定的运算符名称的支持。

**语法（Syntax）**

- Linux OS：`-fno-operator-names`
- Windows OS：无

<!-- ==== PAGE 298 ==== -->
**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 支持标准中指定的运算符名称。

**说明（Description）**

此选项禁用对标准中指定的运算符名称的支持。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fno-rtti

禁用对运行时类型信息（RTTI）的支持。

**语法（Syntax）**

- Linux OS：`-fno-rtti`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 启用对运行时类型信息（RTTI）的支持。

**说明（Description）**

此选项禁用对运行时类型信息（RTTI）的支持。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fpermissive

告诉编译器允许不合规的代码。

**语法（Syntax）**

- Linux OS：`-fpermissive`

<!-- ==== PAGE 299 ==== -->
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不允许不合规的代码。

**说明（Description）**

告诉编译器允许不合规的代码。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fshort-enums

告诉编译器为枚举类型（enumerated types）分配所需数量的字节。

**语法（Syntax）**

- Linux OS：`-fshort-enums`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器为枚举类型分配默认数量的字节。

**说明（Description）**

此选项告诉编译器为枚举类型分配所需数量的字节。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Data > Associate as Many Bytes as Needed for Enumerated Types

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 300 ==== -->
### fsyntax-only, Zs

告诉编译器仅检查语法是否正确。

**语法（Syntax）**

- Linux OS：`-fsyntax-only`
- Windows OS：`/Zs`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 执行正常编译。

**说明（Description）**

此选项告诉编译器仅检查语法是否正确。不生成目标文件。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### funsigned-char, J

将默认字符类型设置为无符号。

**语法（Syntax）**

- Linux OS：`-funsigned-char`
- Windows OS：`/J`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 默认字符类型为有符号。

**说明（Description）**

此选项将默认字符类型设置为无符号。此选项对显式声明为有符号的字符值没有影响。此选项设置 `_CHAR_UNSIGNED = 1`。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Language > Default Char Unsigned

<!-- ==== PAGE 301 ==== -->
- Linux：Eclipse：Data > Change default char type to unsigned

**备用选项（Alternate Options）**

- 无

### std, Qstd

告诉编译器遵循特定的语言标准（language standard）。

**语法（Syntax）**

- Linux OS：`-std=val`
- Windows OS：
  - `/Qstd:val`
  - `/std:val`（用于 Microsoft* 兼容性）

**参数（Arguments）**

- `val` — 指定要遵循的语言标准。在 Windows* 上，`/Qstd` 选项支持的取值多于 `/std` 选项。`/std` 选项遵循 Microsoft `/std` 选项允许的取值。有关 Microsoft `/std` 选项的最新信息，请参阅 Microsoft 文档。
- 以下取值可在 Linux* 和 Windows* 上指定：

| 取值 | 说明 |
| ---- | ---- |
| c++2b | 启用对 ISO C++ 2023 DIS 标准工作草案（Working Draft）的支持。在 Windows 上，此设置仅受 `/Qstd` 选项支持。 |
| c++20 | 启用对 2020 ISO C++ DIS 标准的支持。 |
| c++17 | 启用对带修订的 2017 ISO C++ 标准的支持。 |
| c++14 | 启用对带修订的 2014 ISO C++ 标准的支持。 |
| c18 和 c17 | 两种设置均启用对 2017 ISO C 标准的支持。在 Windows 上，设置 c18 仅受 `/Qstd` 选项支持。也可以通过取值 iso9899:2017 启用对 c17 的支持。也可以通过取值 iso9899:2018 启用对 c18 的支持。 |
| c11 | 启用对 2011 ISO C 标准的支持。也可以通过取值 iso9899:2011 启用对此标准的支持。 |

- 在 Windows 上，只能为 `/std` 选项指定以下取值：

<!-- ==== PAGE 302 ==== -->
| 取值 | 说明 |
| ---- | ---- |
| c++latest | 启用所有当前已实现的、为下一个草案标准提议的编译器和标准库功能，以及一些进行中和实验性的功能。有关更多详细信息，请参阅 Microsoft 文档。 |

- 以下取值只能为 Linux 指定：

| 取值 | 说明 |
| ---- | ---- |
| c++11 | 启用对带修订的 2011 ISO C++ 标准的支持。 |
| c++98 和 c++03 | 启用对带修订的 1998 ISO C++ 标准的支持。 |
| c2x | 启用对 ISO C2x 标准工作草案的支持。 |
| c99 | 启用对 1999 ISO C 标准的支持。也可以通过取值 iso9899:1999 启用对此标准的支持。 |
| c90 和 c89 | 启用对 1990 ISO C 标准的支持。也可以通过取值 iso9899:1990 启用对此标准的支持。 |
| gnu++2b | 启用对 ISO C++ 2023 DIS 标准工作草案以及 GNU 扩展的支持。 |
| gnu++20 | 启用对 2020 ISO C++ DIS 标准以及 GNU 扩展的支持。 |
| gnu++17 | 启用对带修订的 2017 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu++14 | 启用对带修订的 2014 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu++11 | 启用对带修订的 2011 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu++98 和 gnu++03 | 启用对带修订的 1998 ISO C++ 标准以及 GNU 扩展的支持。 |
| gnu2x | 启用对 ISO C2x 标准工作草案以及 GNU 扩展的支持。 |
| gnu18 和 gnu17 | 启用对 2017 ISO C 标准以及 GNU 扩展的支持。 |
| gnu11 | 启用对 2011 ISO C 标准以及 GNU 扩展的支持。 |
| gnu99 | 启用对 1999 ISO C 标准以及 GNU 扩展的支持。 |
| gnu90 和 gnu89 | 启用对 1990 ISO C 标准以及 GNU 扩展的支持。 |

<!-- ==== PAGE 303 ==== -->
**默认（Default）**

- c++17 或 c17 — 对于 C++，编译器遵循 2017 ISO C++ 标准。对于 C，编译器遵循 2017 ISO C 标准。

**说明（Description）**

此选项告诉编译器遵循特定的语言标准。

**IDE 等效项（IDE Equivalent）**

- Visual Studio：Language > C/C++ Language Support
- Eclipse：Language > ANSI Conformance

**备用选项（Alternate Options）**

- 无

### strict-ansi

告诉编译器实现严格的 ANSI 一致性（合规）方言。

**语法（Syntax）**

- Linux OS：`-strict-ansi`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器遵循默认标准。

**说明（Description）**

此选项告诉编译器实现严格的 ANSI 一致性（合规）方言。在 Linux* 系统上，如果需要与 gcc 兼容，请使用 `-ansi` 选项。
此选项设置 fmath-errno 选项，该选项告诉编译器假定程序在调用数学库函数后测试 errno。这会限制优化，因为它使编译器将大多数数学函数视为具有副作用。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

<!-- ==== PAGE 304 ==== -->
**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Language > ANSI Conformance

**备用选项（Alternate Options）**

- 无

### vd

启用或抑制 C++ 对象中的隐藏 vtordisp 成员。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/vdn`

**参数（Arguments）**

- `n` — 可能的值：
  - 0：抑制在 C++ 对象中创建隐藏的 vtordisp 成员。
  - 1：在必要时启用 C++ 对象中隐藏的 vtordisp 成员的创建。
  - 2：为所有带虚函数的虚拟基类（virtual base classes）启用隐藏的 vtordisp 成员。在以下情况下建议使用此设置：
    - 虚拟基类中唯一的虚函数（virtual function）是析构函数时
    - 希望确保 dynamic_cast 运算符在部分构造的对象上的正确行为时

**默认（Default）**

- `/vd1` — 编译器在必要时启用 C++ 对象中隐藏的 vtordisp 成员的创建。

**说明（Description）**

此选项启用或抑制 C++ 对象中的隐藏 vtordisp 成员。
这是 Microsoft Visual C++* `/vdn` 选项的兼容选项。有关此编译器选项的完整详细信息，请参阅 Microsoft* 文档。

**IDE 等效项（IDE Equivalent）**

- 无

<!-- ==== PAGE 305 ==== -->
**备用选项（Alternate Options）**

- 无

### vmg

选择编译器用于指向成员的指针（pointers to members）的通用表示形式。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/vmg`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器使用默认规则来表示指向成员的指针。

**说明（Description）**

此选项选择编译器用于指向成员的指针的通用表示形式。如果在定义相应类之前声明指向成员的指针，请使用此选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### x（type 选项）

告诉编译器，`-x type` 之后发现的所有源文件都应识别为特定类型。

**语法（Syntax）**

- Linux OS：`-x type`
- Windows OS：无

**参数（Arguments）**

- `type` — 源文件类型。可能的值：
  - c++：C++ 源文件
  - c++-header：C++ 头文件

<!-- ==== PAGE 306 ==== -->
  - c++-cpp-output：C++ 预处理文件
  - c：C 源文件
  - c-header：C 头文件
  - cpp-output：C 预处理文件
  - assembler：汇编文件
  - assembler-with-cpp：需要预处理的汇编文件
  - none：禁用识别，恢复为文件扩展名。

**默认（Default）**

- OFF — 源文件类型不更改。

**说明（Description）**

告诉编译器，`-x type` 之后发现的所有源文件都应识别为特定类型。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

**示例（Example）**

假设要编译以下扩展名未被编译器识别的 C 和 C++ 源文件：

| 文件名 | 语言 |
| ------ | ---- |
| file1.c99 | C |
| file2.cplusplus | C++ |

并且还要包含这些扩展名已被识别的文件：

| 文件名 | 语言 |
| ------ | ---- |
| file3.c | C |
| file4.cpp | C++ |

以下是命令行调用：

```text
icpx -x c file1.c99 -x c++ file2.cplusplus -x none file3.c file4.cpp
```

### Zc

允许为某些语言功能指定 ANSI C 标准一致性（合规）。

**语法（Syntax）**

- Linux OS：无

<!-- ==== PAGE 307 ==== -->
- Windows OS：`/Zc:arg`

**参数（Arguments）**

- `arg` — 需要标准一致性的语言功能。这些设置与 Microsoft* 对 `/Zc` 选项的设置兼容。有关受支持设置的列表，请参阅本主题「说明」部分中的表格。

**默认（Default）**

- varies — 请参阅本主题「说明」部分中的表格。

**说明（Description）**

此选项允许为某些语言功能指定 ANSI C 标准一致性（合规）。
如果不希望一个或多个设置采用默认行为，必须指定该设置的否定形式。例如，如果不希望 threadSafeInit 的默认行为，应指定 `/Zc:threadSafeInit-`。
下表显示了 `/Zc` 选项支持的 Microsoft 设置。

| /Zc 设置名称 | 说明 |
| ------------ | ---- |
| alignedNew[-] | 启用 C++17 对齐分配（aligned allocation）函数（C++17 默认）。由 `/Zc:alignedNew-` 禁用。 |
| char8_t[-] | 启用 C++2a 的 char8_t。由 `/Zc:char8_t-` 禁用（默认）。 |
| cplusplus[-] | 启用 __cplusplus 预处理器宏来报告受支持的标准。由 `/Zc:cplusplus-` 禁用（默认）。 |
| dllexportInlines[-] | 启用 dllexport/dllimport 类的 dllexport/dllimport 内联成员函数（默认）。由 `/Zc:dllexportInlines-` 禁用。 |
| sizedDealloc[-] | 启用 C++14 指定大小全局释放（sized deallocation）函数（默认）。由 `/Zc:sizedDealloc-` 禁用。 |
| strictStrings[-] | 强制字符串字面量（string literals）的 const 限定。由 `/Zc:strictStrings-` 禁用（默认）。 |
| threadSafeInit[-] | 启用局部静态变量的线程安全（thread-safe）初始化（默认）。由 `/Zc:threadSafeInit-` 禁用。 |
| trigraphs[-] | 启用三字符组（trigraph）字符序列。由 `/Zc:trigraphs-` 禁用（默认）。 |
| twoPhase[-] | 启用模板中的两阶段名称查找（two-phase name lookup）。由 `/Zc:twoPhase-` 禁用（默认）。 |

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Language > Treat wchar_t as Built-in Type / Force Conformance In For Loop Scope；Language > Enforce type conversion rules (rvalueCast)

<!-- ==== PAGE 308 ==== -->
- Linux：Eclipse：无

**备用选项（Alternate Options）**

- 无

### Zg

告诉编译器生成函数原型。这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。

**语法（Syntax）**

- Linux OS：无
- Windows OS：`/Zg`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不创建函数原型。

**说明（Description）**

此选项告诉编译器生成函数原型。
这是一个已弃用（deprecated）选项，可能会在将来的版本中移除。没有替代选项。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### Zp

指定结构体在字节边界上的对齐。

**语法（Syntax）**

- Linux OS：`-Zp[n]`
- Windows OS：`/Zp[n]`

<!-- ==== PAGE 309 ==== -->
**参数（Arguments）**

- `n` — 字节大小边界。可能的值是 1、2、4、8 或 16。

**默认（Default）**

- Zp16 — 结构体在 16 边界或自然对齐它们的边界上对齐。

**说明（Description）**

此选项指定结构体在字节边界上的对齐。
如果不指定 n，则得到 Zp16。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：Code Generation > Struct Member Alignment
- Linux：Eclipse：Data > Structure Member Alignment

**备用选项（Alternate Options）**

- 无

## Data Options（数据选项）

本节包含与数据处理相关的编译器选项说明。这些选项按字母顺序列出。

### fcommon

确定编译器是否将公共符号（common symbol）视为全局定义。

**语法（Syntax）**

- Linux OS：
  - `-fcommon`
  - `-fno-common`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- `-fcommon` — 编译器不将公共符号视为全局定义。

**说明（Description）**

此选项确定编译器是否将公共符号视为全局定义，并在编译时为每个符号分配内存。

<!-- ==== PAGE 310 ==== -->
`-fno-common` 选项告诉编译器将公共符号视为全局定义。使用此选项时，公共变量只能在一个模块中声明；否则，多个定义符号将导致链接时（link time）错误。
通常，没有初始化器且没有 extern 或 static 关键字的文件作用域声明 "int i;" 表示为公共符号。这样的符号被视为外部引用（external reference）。但是，如果其他编译单元没有该名称的全局定义，链接器会为其分配内存。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Data > Allow gprel Addressing of Common Data Variables

**备用选项（Alternate Options）**

- 无

### fkeep-static-consts, Qkeep-static-consts

告诉编译器保留源中未引用的变量的分配。

**语法（Syntax）**

- Linux OS：
  - `-fkeep-static-consts`
  - `-fno-keep-static-consts`
- Windows OS：
  - `/Qkeep-static-consts`
  - `/Qkeep-static-consts-`

**参数（Arguments）**

- 无

**默认（Default）**

- `-fno-keep-static-consts` 或 `/Qkeep-static-consts-` — 如果变量在例程中从未被引用，则丢弃该变量，除非优化被 `-O0`（Linux*）或 `/Od`（Windows*）选项禁用。

**说明（Description）**

此选项告诉编译器保留源中未引用的变量的分配。
启用优化时，否定形式有助于减少静态数据的内存使用。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

<!-- ==== PAGE 311 ==== -->
### fmaintain-32-byte-stack-align, Qmaintain-32-byte-stack-align

告诉编译器：对于具有外部链接（external linkage）的函数，如果栈对齐不确定，则重新对齐栈到 32 字节，并对其余函数保持 32 字节对齐。

**语法（Syntax）**

- Linux OS：
  - `-fmaintain-32-byte-stack-align`
  - `-fno-maintain-32-byte-stack-align`
- Windows OS：
  - `/Qmaintain-32-byte-stack-align`
  - `/Qmaintain-32-byte-stack-align-`

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 除非指定了影响栈对齐的选项，否则编译器假定系统对齐。

**说明（Description）**

此选项告诉编译器：对于具有外部链接的函数，如果栈对齐不确定，则重新对齐栈到 32 字节，并对其余函数保持 32 字节对齐。
如果指定 Clang 选项 `-mstack-alignment` 或 `-mstackrealign`，则不应使用此选项。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fmath-errno

告诉编译器在调用标准数学库函数后可以可靠地测试 errno。

**语法（Syntax）**

- Linux OS：
  - `-fmath-errno`
  - `-fno-math-errno`

<!-- ==== PAGE 312 ==== -->
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- `-fno-math-errno` — 编译器假定程序在调用标准数学库函数后不测试 errno。

**说明（Description）**

此选项告诉编译器假定程序在调用数学库函数后测试 errno。这会限制优化，因为它使编译器将大多数数学函数视为具有副作用。
`-fno-math-errno` 选项告诉编译器假定程序在调用数学库函数后不测试 errno。这通常允许编译器生成更快的代码。依赖 IEEE 异常而不是 errno 来检测错误的浮点（floating-point）代码可以安全地使用此选项来提高性能。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

### fpack-struct

指定结构体成员应紧凑打包。

**语法（Syntax）**

- Linux OS：`-fpack-struct`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF

**说明（Description）**

指定结构体成员应紧凑打包。

注意：使用此选项可能导致代码无法与标准（系统）C 和 C++ 库一起使用。

<!-- ==== PAGE 313 ==== -->
**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- Linux：`-Zp1`
- Windows：无

### fpic

确定编译器是否生成位置无关代码（position-independent code）。

**语法（Syntax）**

- Linux OS：
  - `-fpic`
  - `-fno-pic`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- `-fno-pic` — 编译器不生成位置无关代码。

**说明（Description）**

此选项确定编译器是否生成位置无关代码。
`-fpic` 选项指定完全符号抢占（full symbol preemption）。全局符号定义以及全局符号引用都获得默认（即可抢占）可见性，除非明确指定其他可见性。
构建共享库（shared object）时必须使用 `-fpic` 选项。
此选项也可以指定为 `-fPIC`。

**IDE 等效项（IDE Equivalent）**

- Windows：Visual Studio：无
- Linux：Eclipse：Code Generation > Generate Position Independent Code

**备用选项（Alternate Options）**

- 无

### fpie

告诉编译器生成位置无关代码。生成的代码只能链接到可执行文件中。

<!-- ==== PAGE 314 ==== -->
**语法（Syntax）**

- Linux OS：`-fpie`
- Windows OS：无

**参数（Arguments）**

- 无

**默认（Default）**

- OFF — 编译器不为仅可执行文件的对象生成位置无关代码。

**说明（Description）**

此选项告诉编译器生成位置无关代码。它与 `-fpic` 类似，但 `-fpie` 生成的代码只能链接到可执行文件中。
由于对象链接到可执行文件中，此选项可以对某些符号引用进行更好的优化。
为确保可执行文件的运行时库正确设置，还应在链接命令行上向编译器驱动程序指定 `-pie` 选项。
`-fpie` 选项也可以指定为 `-fPIE`。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- fpic 编译器选项
- pie 编译器选项

### fstack-protector

启用或禁用栈溢出安全检查。

**语法（Syntax）**

- Linux OS：
  - 无
  - `-fno-stack-protector[-keyword]`
- Windows OS：无

**参数（Arguments）**

- `keyword` — 可能的值：

<!-- ==== PAGE 315 ==== -->
  - strong：指定 `-fstack-protector-strong` 选项时，为具有任何类型缓冲区的例程启用栈溢出安全检查。
  - all：指定 `-fstack-protector-all` 选项时，为每个例程启用栈溢出安全检查。
  - 如果未指定 `-keyword`，则 `-fstack-protector` 选项为具有字符串缓冲区的例程启用栈溢出安全检查。

**默认（Default）**

- `-fno-stack-protector`、`-fno-stack-protector-strong` — 不为相关例程启用栈溢出安全检查。
- `-fno-stack-protector-all` — 不为任何例程启用栈溢出安全检查。

**说明（Description）**

此选项为某些（或所有）例程启用或禁用栈溢出安全检查。当程序在执行栈的变量中存储的数据多于分配给该变量的数据时，就会发生栈溢出。写入超出字符串缓冲区末尾或使用超出数组边界的索引可能导致栈溢出和安全违规。
`-fstack-protector` 选项用于与 gcc 兼容。如果 gcc/glibc 实现可用，则使用它；否则，使用 Intel 实现。
有关此功能的 Intel 专用版本，请参阅 `-fstack-security-check` 选项。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- 无

另请参阅
- fstack-security-check 编译器选项
- GS 编译器选项

### fstack-security-check

确定编译器是否生成检测某些缓冲区越界（buffer overrun）的代码。

**语法（Syntax）**

- Linux OS：
  - `-fstack-security-check`
  - `-fno-stack-security-check`
- Windows OS：无

**参数（Arguments）**

- 无

<!-- ==== PAGE 316 ==== -->
**默认（Default）**

- `-fno-stack-security-check` — 编译器不检测缓冲区越界。

**说明（Description）**

此选项确定编译器是否生成检测某些覆盖返回地址的缓冲区越界的代码。这是利用不强制执行缓冲区大小限制的代码的常见技术。
此选项始终使用 Intel 实现。
有关此功能的 gcc 兼容版本，请参阅 fstack-protector 选项。

注意：此选项仅适用于主机编译。启用设备卸载（offload）时，它不影响特定于设备的编译。

**IDE 等效项（IDE Equivalent）**

- 无

**备用选项（Alternate Options）**

- Linux：无
- Windows：`/GS`

另请参阅
- fstack-protector 编译器选项
- GS 编译器选项

### fvisibility

指定全局符号的默认可见性（visibility），或声明、函数、变量中符号的可见性。

**语法（Syntax）**

- Linux OS：
  - `-fvisibility=arg`
  - `-fvisibility-global-new-delete-hidden`
  - `-fvisibility-inlines-hidden`
  - `-f[no]visibility-inlines-hidden-static-local-var`
  - `-fvisibility-ms-compat`
- Windows OS：无

**参数（Arguments）**

- `arg` — 指定可见性设置。可能的值：
