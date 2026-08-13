<!-- ==== PAGE 30 ==== -->
### 导出 Makefile（Export Makefiles）

Eclipse 可以为创建的 Executables（可执行文件）、Shared Libraries（共享库）或 Static Library Projects（静态库项目）生成包含 Intel® oneAPI DPC++/C++ Compiler 选项的 makefile。项目完成后，将 makefile 和项目源文件导出到另一个目录，然后使用 make 从命令行构建项目。

导出 makefile 的步骤：

1. 在 Eclipse 的 Project Explorer（项目资源管理器）视图中选择项目。
2. 选择 **File > Export**（文件 > 导出）以启动 Export Wizard（导出向导）。此时打开 Export（导出）对话框，显示 Select（选择）界面。
3. 选择 **General > File system**（常规 > 文件系统），然后单击 **Next**（下一步）。此时打开 File System（文件系统）界面。
4. 在左侧窗格中勾选 `hello_world` 和 `Release` 目录。确保右侧窗格中已勾选所有项目源文件。

> 注意：右侧窗格中的某些文件可能未被选中，例如 `hello_world.o` 目标文件和 `hello_world` 可执行文件。必须在 Options（选项）部分中选择 Create directory structure for files（为文件创建目录结构），才能成功创建导出目录。此过程适用于 `hello_world` 目录中的项目文件。

5. 使用 **Browse**（浏览）按钮将导出目标指向一个已存在的目录。对于在 To directory（目标目录）文本框中输入的完整路径，Eclipse 可以创建目录。例如，如果指定 `/code/makefile` 作为导出目录，Eclipse 会创建两个新的子目录：
   - `/code/makefile/hello_world`
   - `/code/makefile/hello_world/Release`
6. 单击 **Finish**（完成）以完成导出。

### 运行 Make（Run Make）

从命令行切换到项目目录，并使用以下命令运行 make：

```bash
make clean all
```

您应该会看到以下输出：

```text
rm -rf  ./new_source_file.o  ./new_source_file.d  hello_world

Building file: ../new_source_file.c
Invoking: Intel C++ Compiler
icx -O2 -MMD -MP -MF"new_source_file.d" -MT"new_source_file.d" -c -o "new_source_file.o" "../new_source_file.c"
Finished building: ../new_source_file.c

Building target: hello_world
Invoking: Intel C++ compiler
icx  -o "hello_world"  ./new_source_file.o
Finished building target: hello_world
```

此过程会在项目目录中生成 `hello_world` 可执行文件。

### 在 Eclipse 中使用 Intel 库（Use Intel Libraries with Eclipse）

您可以在编译器中使用以下 Intel 库，这些库可能作为产品的一部分包含在内：

- Intel® oneAPI Data Analytics Library (oneDAL)（Intel® oneAPI 数据分析库）
- Intel® Integrated Performance Primitives (Intel® IPP)（Intel® 集成性能原语）
- Intel® oneAPI Math Kernel Library (oneMKL)（Intel® oneAPI 数学核心函数库）
- Intel® oneAPI Threading Building Blocks (oneTBB)（Intel® oneAPI 线程构建块）

要在 Eclipse 中访问这些库，请使用属性页（property pages）：

1. 选择项目。
2. 从 **Project > Properties**（项目 > 属性）打开属性页，然后选择 **C/C++ Build > Settings**（C/C++ 构建 > 设置）。
3. 对于 C++ 项目，选择 **Intel C/C++ Compiler > Performance Library Build Components**（性能库构建组件）；对于 DPC++ 项目，选择 **Intel® oneAPI DPC++ Compiler > Performance Library Build Components**。

**Use Intel® oneAPI Data Analytics Library (oneDAL)**（使用 Intel® oneAPI 数据分析库）属性可以启用该库并引入关联的头文件。其选项如下：

- **None**（无）：禁用 oneDAL 的使用。
- **Use threaded Intel® oneDAL**（使用多线程版 Intel® oneDAL）：链接使用该库的多线程版本。
- **Use non-threaded Intel® oneDAL**（使用非多线程版 Intel® oneDAL）：链接使用该库的非多线程版本。

**Use Intel® Integrated Performance Primitives Libraries**（使用 Intel® 集成性能原语库）属性在下拉菜单中提供以下选项：

- **None**（无）：禁用 Intel® IPP 的使用。
- **Use main libraries set**（使用主库集）：链接使用主库集。
- **Use non-pic version of libraries**（使用库的非 pic 版本）：链接使用不含位置无关代码（position-independent code）的库版本。
- **Use main libraries and cryptography library**（使用主库和加密库）：链接使用主库或加密库。

<!-- ==== PAGE 31 ==== -->

**Use Intel® oneAPI Math Kernel Library**（使用 Intel® oneAPI 数学核心函数库）属性在下拉菜单中提供以下选项：

- **None**（无）：禁用 oneMKL 的使用。
- **Use threaded Intel® oneMKL library**（使用多线程版 Intel® oneMKL 库）：链接使用该库的多线程版本。
- **Use non-threaded Intel® oneMKL library**（使用非多线程版 Intel® oneMKL 库）：链接使用该库的非多线程版本。
- **Use Intel® oneMKL Cluster and sequential Intel® oneMKL libraries**（使用 Intel® oneMKL 集群库和顺序 Intel® oneMKL 库）：链接使用 oneMKL Cluster Edition 库和顺序 oneMKL 库。

> 注意：**Use Intel® oneMKL Cluster and sequential Intel® oneMKL libraries** 选项值仅适用于 Intel C Compiler 或 Intel C++ Compiler。

属性页上的 **Use Intel® oneAPI Threading Building Blocks**（使用 Intel® oneAPI 线程构建块）属性可以启用该库并引入关联的头文件。

有关更多信息，请参阅 oneDAL、Intel® IPP、oneMKL 和 oneTBB 文档。

#### 产品与性能信息（Product and Performance Information）

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

公告修订号 #20201201

## 使用 Microsoft Visual Studio（Use Microsoft Visual Studio）

您可以在 Microsoft Visual Studio 集成开发环境（IDE）中使用 Intel® oneAPI DPC++/C++ Compiler 来开发 C++ 或 DPC++ 应用程序，包括静态库（.LIB）、动态链接库（.DLL）和主可执行文件（.EXE）应用程序。该环境使创建、调试和执行程序变得容易。您可以使用 IDE 或从命令行将源代码构建为多种类型的程序和库。

IDE 提供以下主要优势：

- 通过提供可视化开发环境，使应用程序开发更快速、更容易。
- 提供与 Microsoft Visual Studio 本机调试器的集成。
- 使其他 IDE 工具可用。

### 查找产品信息（Find Product Information）

要访问 Intel® oneAPI DPC++ Compiler 的产品信息：

<!-- ==== PAGE 32 ==== -->

1. 打开 **Help > About Microsoft Visual Studio**（帮助 > 关于 Microsoft Visual Studio）。
2. 在左侧窗格中，选择 **Intel® oneAPI DPC++ Compiler - Package ID: [_package ID_]**（Intel® oneAPI DPC++ Compiler - 包 ID：[_包 ID_]）。
3. 在底部窗格中，产品详细信息将显示：Intel® oneAPI DPC++ Compiler - toolkit version [_toolkit version_]（工具包版本 [_工具包版本_]）、extension version [_extension version_]（扩展版本 [_扩展版本_]）、Package ID: [_package ID_]（包 ID：[_包 ID_]）、Copyright © [_copyright year_] Intel Corporation. All rights reserved. Other names and brands may be claimed as the property of others.（版权 © [_版权年份_] Intel Corporation。保留所有权利。其他名称和品牌可能是他人财产。）

要访问 Intel® C++ Compiler 的产品信息：

1. 打开 **Help > About Microsoft Visual Studio**。
2. 在左侧窗格中，选择 **Intel® C++ Compiler - Package ID: [_package ID_]**。
3. 在底部窗格中，产品详细信息将显示：Intel® C++ Compiler - toolkit version [_toolkit version_]、extension version [_extension version_]、Package ID: [_package ID_]、Copyright © [_copyright year_] Intel Corporation. All rights reserved. Other names and brands may be claimed as the property of others.

要访问 Intel Libraries for oneAPI 的产品信息：

1. 打开 **Help > About Microsoft Visual Studio**。
2. 在左侧窗格中，选择 **Intel Libraries for oneAPI - Package ID: [_package ID_]**。
3. 在底部窗格中，产品详细信息将显示：Intel Libraries for oneAPI - toolkit version [_toolkit version_]、extension version [_extension version_]、Package ID: [_package ID_]、Copyright © [_copyright year_] Intel Corporation. All rights reserved. Other names and brands may be claimed as the property of others.

### 创建新项目（Create a New Project）

以下步骤说明如何在 Microsoft Visual Studio* 中调用编译器。具体步骤可能因所使用的 Microsoft Visual Studio 版本而异。

对于 C/C++ 项目：

1. 选择 **File > New > Project**（文件 > 新建 > 项目）。
2. 在左侧窗格中，展开 **Visual C++** 并选择 **Windows Desktop**（Windows 桌面）。
3. 在右侧窗格中，选择 **Windows Console Application**（Windows 控制台应用程序）。
4. 在 **Name**（名称）字段中接受或指定项目名称。在本示例中，使用 `hello32` 作为项目名称。
5. 接受或指定项目目录的 **Location**（位置）。单击 **OK**（确定）。

对于 DPC++ 项目：

1. 选择 **File > New > Project**。
2. 在左侧窗格中，展开 **DPC++** 并选择 **Console Application**（控制台应用程序）。
3. 在右侧窗格中，选择 **DPC++ Console Application**（DPC++ 控制台应用程序）。
4. 在 **Name** 字段中接受或指定项目名称。在本示例中，使用 `hello_dpcpp` 作为项目名称。
5. 接受或指定项目目录的 **Location**。单击 **OK**。

### 使用 Intel® oneAPI DPC++/C++ Compiler（Use the Intel® oneAPI DPC++/C++ Compiler）

要配合 Microsoft Visual C++ (MSVC) 使用编译器：

1. 创建一个 MSVC 项目，或打开一个现有项目。
2. 在 Solution Explorer（解决方案资源管理器）中，选择要使用 Intel® oneAPI DPC++/C++ Compiler 构建的项目。
3. 打开 **Project > Properties**（项目 > 属性）。
4. 在左侧窗格中，展开 **Configuration Properties**（配置属性）类别并选择 **General**（常规）属性页。
5. 在右侧窗格中，将 **Platform Toolset**（平台工具集）更改为 `<compiler selection>`（编译器选择）。或者，您也可以通过选择 **Project > Intel Compiler > Use Intel oneAPI DPC++/C++ Compiler**（项目 > Intel 编译器 > 使用 Intel oneAPI DPC++/C++ Compiler）来更改工具集。这会为所有受支持的平台和配置将您指定的编译器版本设置为工具集。

<!-- ==== PAGE 33 ==== -->

> 注意：选择 **Intel(R) oneAPI DPC++ Compiler** 以调用 `icx-cl -fsycl`。选择 **Intel C++ Compiler <major version>**（Intel C++ Compiler <主版本号>，例如 2021）以调用 `icx`，或选择 **Intel C++ Compiler <major.minor>**（Intel C++ Compiler <主版本号.次版本号>，例如 19.2）以调用 `icl`。

6. 要添加选项，请转到 **Project > Properties > C/C++ > Command Line**（项目 > 属性 > C/C++ > 命令行），并在 **Additional Options**（附加选项）字段中添加新选项。或者，您也可以从 Intel 专有属性中选择选项。有关选项的完整列表，请参阅本文档中的 Compiler Options（编译器选项）部分。
7. 重新构建：对单个项目使用 **Build > Project only > Rebuild**（生成 > 仅项目 > 重新生成），或对解决方案使用 **Build > Rebuild Solution**（生成 > 重新生成解决方案）。

### 切换回 MSVC 编译器（Switch Back to the MSVC Compiler）

如果您的项目正在使用 Intel® oneAPI DPC++/C++ Compiler，您可以切换回 MSVC：

1. 选择您的项目。
2. 右键单击，然后从上下文菜单中选择 **Intel Compiler > Use Visual C++**（Intel 编译器 > 使用 Visual C++）。

### 在使用 MSVC 编译器时启用 Intel® oneAPI DPC++ Compiler 运行时环境（Enable an Intel® oneAPI DPC++ Compiler Runtime Environment when using the MSVC Compiler）

有两种方法可以为 MSVC 项目启用 Intel® oneAPI DPC++ Compiler 运行时环境。

**为当前配置启用（Enable for a Current Configuration）**

1. 选择您的项目，然后选择 **Project > Properties**。
2. 在左侧窗格中，选择 **Configuration Properties > Debugging**（配置属性 > 调试）。
3. 在右侧窗格中，将 **Enable Intel® oneAPI DPC++ Compiler Runtime Environment**（启用 Intel® oneAPI DPC++ Compiler 运行时环境）设置为 **Yes**（是）。

**为所有配置启用（Enable for All Configurations）**

1. 选择您的项目。
2. 有两种启用运行时环境的方法：
   - 从主菜单中选择 **Project > Enable Intel® oneAPI DPC++ Compiler Runtime Environment**（项目 > 启用 Intel® oneAPI DPC++ Compiler 运行时环境）。
   - 右键单击并选择 **Enable DPC++ Runtime Environment**（启用 DPC++ 运行时环境）。

### 验证 Intel® oneAPI DPC++/C++ Compiler 的使用（Verify Use of the Intel® oneAPI DPC++/C++ Compiler）

要验证 Intel® oneAPI DPC++/C++ Compiler 的使用：

1. 转到 **Project > Properties > C/C++ > General**。
2. 将 **Suppress Startup Banner**（禁止显示启动横幅）设置为 **No**（否）。单击 **OK**。
3. 重新构建您的应用程序。
4. 查看 **Output**（输出）窗口。

使用 Intel® oneAPI DPC++/C++ Compiler 时，您应该会看到类似以下内容的消息：

```text
Intel(R) oneAPI DPC++/C++ Compiler for applications running on XXXX, Version XX.X.X
```

### 不支持的 MSVC 项目类型（Unsupported MSVC Project Types）

以下项目类型不受支持：

- Class Library（类库）
- CLR Console Application（CLR 控制台应用程序）
- CLR Empty Project（CLR 空项目）
- Windows Forms Application（Windows 窗体应用程序）
- Windows Forms Control Library（Windows 窗体控件库）

<!-- ==== PAGE 34 ==== -->
### 使用提示（Tips for Use）

- 为使用 Intel® oneAPI DPC++/C++ Compiler 构建创建单独的配置：
  - 创建项目并将其指定为 Intel 项目后，创建一个新配置（例如，基于 Release 配置的 `rel_intelc`，或基于 Debug 配置的 `debug_intelc`）。
  - 仅通过项目属性页将 Intel® oneAPI DPC++/C++ Compiler 提供的任何特殊优化选项添加到这个新配置（例如 `rel_intelc` 或 `debug_intelc`）中。
  - 使用 Intel® oneAPI DPC++/C++ Compiler 构建。

### 选择编译器版本（Select the Compiler Version）

如果安装了多个版本的 Intel® oneAPI DPC++/C++ Compiler，您可以从 Compiler Selection（编译器选择）对话框中选择所需的版本：

1. 选择一个项目，然后转到 **Tools > Options > Intel Compilers and Libraries > <compiler> > Compilers**（工具 > 选项 > Intel 编译器和库 > <compiler> > 编译器）。`<compiler>` 的值为 C++ 或 DPC++。
2. 使用 **Selected Compiler**（选定的编译器）下拉菜单选择相应版本的编译器。
3. 单击 **OK**。

#### 另请参阅

- 使用 Intel® C++ 对话框（Use Intel® C++ dialog box）

### 指定基础平台工具集（Specify a Base Platform Toolset）

默认情况下，当您的项目使用 Intel® oneAPI DPC++/C++ Compiler 时，Base Platform Toolset（基础平台工具集）属性设置为将该编译器与构建环境一起使用。此环境包括与您所使用的 Microsoft Visual Studio* 版本对应的工具集的路径、库、包含文件等。

您可以将常规项目级属性 Base Platform Toolset 设置为使用某个已安装的非 Intel 平台工具集作为基础。

例如，如果您使用的是 Microsoft Visual Studio 2019，并且在 Platform Toolset 属性中选择了 Intel® oneAPI DPC++/C++ Compiler，则 Base Platform Toolset 使用 Microsoft Visual Studio 2019 环境（v142）。如果您想将 Microsoft Visual Studio 的其他环境与 Intel® oneAPI DPC++/C++ Compiler 一起使用，请将 Base Platform Toolset 属性设置为：

- `v143`，对应 Microsoft Visual Studio 2022
- `v142`，对应 Microsoft Visual Studio 2019

此属性显示所有已安装的工具集，不包括 Intel 工具集。

有两种设置 Base Platform Toolset 的方法：

**使用属性页：**

1. 选择项目并打开 **Project > Properties**。
2. 在左侧窗格中，选择 **Configuration Properties > General**。
3. 在右侧窗格中，找到 **Intel Specific > Base Platform Toolset**（Intel 特定 > 基础平台工具集）。
4. 从弹出菜单中选择一个值。

**使用带 `/p:PlatformToolset` 和 `/p:BasePlatformToolset` 选项的 msbuild.exe 命令行工具：**

- `/p:PlatformToolset`：当 Platform Toolset 属性已设置为使用 Intel® oneAPI DPC++/C++ Compiler 时，要使用 Microsoft Visual Studio 2019 环境构建项目，请使用以下命令：

```bat
Msbuild.exe myproject.vcxproj /p:BasePlatformToolset=v142
```

<!-- ==== PAGE 35 ==== -->

- `/p:BasePlatformToolset`：要将 Platform Toolset 属性设置为使用 Intel® oneAPI DPC++/C++ Compiler 并使用 Microsoft Visual Studio 2019 环境构建项目，请使用以下命令：

```bat
Msbuild.exe myproject.vcxproj /p:PlatformToolset="Intel C++ Compiler 2021" /p:BasePlatformToolset=v142
```

有关 `/p:BasePlatformToolset` 属性的可能值，请参阅上文所述的属性。

下次使用 Intel® oneAPI DPC++/C++ Compiler 构建项目时，将使用您选择的选项来指定构建环境。

### 使用属性页（Use Property Pages）

Intel® oneAPI DPC++/C++ Compiler 支持使用属性页（Property Pages）来管理 Intel 专有和常规编译器选项。

要在 Microsoft Visual Studio* 中设置编译器选项：

1. 在 Solution Explorer 视图中右键单击项目或源文件。
2. 从弹出菜单中选择 **Properties**（属性）。
3. 在 Property Pages（属性页）对话框中，展开 **C/C++**（针对 C++）或 **DPC++**（针对 DPC++）部分以查看编译器选项的类别。
4. 单击 **OK** 以完成选择。

您选择的选项将在下次构建项目时用于编译。

### 在 Microsoft Visual Studio* 中使用 Intel® 库（Use Intel® Libraries with Microsoft Visual Studio*）

您可以在编译器中使用以下 Intel® 库，这些库可能作为产品的一部分包含在内：

- Intel® oneAPI Data Analytics Library (oneDAL)
- Intel® Integrated Performance Primitives (Intel® IPP)
- Intel® oneAPI Threading Building Blocks (oneTBB)
- Intel® oneAPI Math Kernel Library (oneMKL)

使用属性页来指定要与所选项目配置一起使用的 Intel 库。该功能支持 Intel® C++、Intel® oneAPI DPC++ 和 Microsoft Visual C++* 项目类型。

要指定 Intel 库，请选择 **Project > Properties**。在 Configuration Properties 中，选择 **Intel Libraries for oneAPI**，然后执行以下操作：

1. 要使用 oneDAL，请按如下方式更改 **Use oneDAL**（使用 oneDAL）设置：
   - **No**（否）：禁用 oneDAL 的使用。
   - **Default Linking Method**（默认链接方式）：使用并行动态 oneDAL 库。
   - **Multi-threaded Static Library**（多线程静态库）：使用并行静态 oneDAL 库。
   - **Single-threaded Static Library**（单线程静态库）：使用顺序静态 oneDAL 库。
   - **Multi-threaded DLL**（多线程 DLL）：使用并行动态 oneDAL 库。
   - **Single-threaded DLL**（单线程 DLL）：使用顺序动态 oneDAL 库。
2. 要使用 Intel® Integrated Performance Primitives，请按如下方式更改 **Use Intel® IPP**（使用 Intel® IPP）设置：
   - **No**：禁用 Intel® IPP 库的使用。
   - **Default Linking Method**：使用动态 Intel® IPP 库。
   - **Static Library**（静态库）：使用静态 Intel® IPP 库。
   - **Dynamic Library**（动态库）：使用动态 Intel® IPP 库。
3. 要在项目中使用 oneTBB，请按如下方式更改 **Use oneTBB**（使用 oneTBB）设置：
   - **No**：禁用 oneTBB 库的使用。
   - **Use oneTBB**：设置为 **Yes** 以在应用程序中使用 oneTBB。
   - **Instrument for use with Analysis Tools**（为使用分析工具而插桩）：设置为 **Yes** 以分析您的发布模式应用程序（调试模式非必需）。

<!-- ==== PAGE 36 ==== -->
4. 要在项目中使用 oneMKL，请按如下方式更改 **Use oneMKL**（使用 oneMKL）属性设置：
   - **No**：禁用 oneMKL 库的使用。
   - **Parallel**（并行）：使用并行 oneMKL 库。
   - **Sequential**（顺序）：使用顺序 oneMKL 库。
   - **Cluster**（集群）：使用集群库。

Intel® oneAPI DPC++ 项目的目标平台设置为 x64，因此会出现最后一个选择：**Use interface**（使用接口）。如果选中，相应的 `ilp` oneMKL 库会被添加到链接器命令行。此外，`MKL_ILP64` 预处理器定义会被添加到编译器命令行。如果未做出此选择，则使用 `lp` oneMKL 库。

**Intel Libraries for oneAPI** 类别中还有用于 Microsoft Visual C++* Platform Toolset 的附加设置，可在 **Tools > Options**（工具 > 选项）中找到。

### 更改所选 Intel Libraries for oneAPI（Change the Selected Intel Libraries for oneAPI）

如果您安装了多个版本的 Intel Libraries for oneAPI，您可以指定要与 Microsoft Visual C++* 编译器一起使用的版本。操作步骤如下：

1. 选择 **Tools > Options**。
2. 在左侧窗格中，选择 **Intel Compilers and Libraries > Intel Libraries for oneAPI**。
3. 从右侧窗格的下拉框中选择所需的库版本。

有关更多信息，请参阅 Intel® oneAPI Data Analytics Library (oneDAL)、Intel® Integrated Performance Primitives (Intel® IPP)、Intel® oneAPI Threading Building Blocks (oneTBB) 和 Intel® oneAPI Math Kernel Library (oneMKL) 文档。

#### 产品与性能信息

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

公告修订号 #20201201

### 包含 MPI 支持（Include MPI Support）

要指定所需的 message-passing interface（MPI，消息传递接口）支持类型：

1. 打开项目的属性页，并选择 **Configuration Properties > Intel Libraries for oneAPI**。
2. 将 **Use oneMKL** 属性设置为 **Cluster**。
3. 将 **Use MPI Library**（使用 MPI 库）属性设置为以下值之一：
   - **Intel® MPI Library**
   - **MS-MPI**
4. 构建项目。

下次使用 Intel® oneAPI DPC++/C++ Compiler 或 Microsoft Visual C++ 编译器构建项目时，它将包含您所指定版本 MPI 的支持。

### 在 Microsoft Visual Studio* 中使用代码覆盖率（Use Code Coverage in Microsoft Visual Studio*）

代码覆盖率（code coverage）工具能够确定在对应用程序施加特定工作负载时执行了多少应用程序代码。该工具分析编译器生成的静态配置文件信息，以及通过在工作负载上运行插桩形式的应用程序二进制文件而生成的动态配置文件信息。该工具可以生成 HTML 格式的报告，并以文本和 XML 格式的文件导出数据。报告可以进一步自定义，以显示颜色编码、带注释的源代码清单，区分已使用和未使用的代码。

要启动代码覆盖率：

<!-- ==== PAGE 37 ==== -->

1. 选择 **Tools > Intel Compiler > Code Coverage...**（工具 > Intel 编译器 > 代码覆盖率...）。
2. 指定各个阶段的设置。
3. 单击 **Run**（运行）。

Output 窗口会显示覆盖率结果以及来自代码覆盖率的总体信息摘要。

### 在 Microsoft Visual Studio* 中使用配置文件引导优化（Use Profile Guided Optimization in Microsoft Visual Studio*）

配置文件引导优化（Profile Guided Optimization，PGO）通过重新组织代码布局来减少指令缓存问题、缩小代码大小并减少分支预测错误，从而提高应用程序性能。PGO 向编译器提供应用程序中最常执行区域的信息。通过了解这些区域，编译器能够更有选择性和针对性地优化应用程序。

要启动 PGO：

1. 选择 **Tools > Intel Compiler > Instrumented Profile Guided Optimization...**（工具 > Intel 编译器 > 插桩配置文件引导优化...）。
2. 指定各个阶段的设置。
3. 单击 **Run**。

Output 窗口会显示优化结果，并带有组合日志的链接。

### Microsoft Visual Studio* 中的优化报告（Optimization Reports in Microsoft Visual Studio*）

#### 在 Microsoft Visual Studio* 中启用（Enable in Microsoft Visual Studio*）

优化报告（optimization reports）可以帮助您解决向量化和优化问题。

当您构建解决方案或项目时，编译器会生成优化诊断信息。您可以在以下窗口中查看优化报告：

- Compiler Optimization Report（编译器优化报告）窗口，可按循环分组或按平面格式显示。
- Compiler Inline Report（编译器内联报告）窗口。
- 集成在源编辑器中的优化批注（optimization annotations）。

要启用优化报告：

1. 在项目的属性页中，选择 **Configuration Properties > C/C++ > Diagnostics [Intel C++]**（配置属性 > C/C++ > 诊断 [Intel C++]）。
2. 为以下任一选项设置非默认值：
   - **Optimization Diagnostics Level**（优化诊断级别）
   - **Optimization Diagnostics Phase**（优化诊断阶段）
   - **Optimization Diagnostics Routine**（优化诊断例程）
3. 构建项目以生成优化报告。

当编译器生成优化诊断信息时，Compiler Optimization Report 和 Compiler Inline Report 窗口会打开。优化报告批注会出现在源编辑器中。

> 注意：您可以通过 Optimization Reports（优化报告）对话框指定优化报告的显示方式。通过选择 **Tools > Options > Intel Compilers and Libraries > Optimization Reports** 访问此对话框。

#### 查看报告（View Reports）

当编译器生成优化诊断信息时，Compiler Optimization Report 和 Compiler Inline Report 窗口会打开，优化报告批注会出现在编辑器中。

Compiler Optimization Report 窗口显示优化报告以下阶段的诊断信息：

<!-- ==== PAGE 38 ==== -->
- PGO
- LNO
- PAR
- VEC
- Offload（仅限 Linux*）
- OpenMP*
- CG

Compiler Optimization Report 窗口中的信息按循环分组或按平面格式显示。要切换显示格式，请单击窗口工具栏上的齿轮按钮，并取消勾选 **Group by loops**（按循环分组）。

除了通过单击列标题排序和调整列宽外，您还可以使用下表中描述的窗口功能：

| 操作 | 目的 |
| --- | --- |
| 双击诊断信息。 | 跳转到编辑器中的相应位置。 |
| 单击 **Inlined into**（内联到）列中的链接。 | 跳转到循环被内联的函数调用点。 |
| 在 Group by loops（按循环分组）视图中展开或折叠诊断信息。 | 查看诊断信息的详细信息。 |
| 单击列标题。 | 按该列对信息进行排序。 |
| 单击筛选按钮。 | 选择范围，以筛选窗口中显示的诊断信息。Compiler Optimization Report 窗口的标题栏会显示所应用的筛选器。优化阶段筛选按钮上的标签会显示当前范围内每个阶段的诊断信息数量。 |
| 单击与某个优化报告阶段对应的 Compiler Optimization Report 窗口工具栏按钮。 | 打开或关闭某个优化阶段的诊断信息筛选。优化阶段筛选按钮上的标签会显示每个阶段的诊断信息总数。默认情况下所有阶段均为打开状态。 |
| 在 Compiler Optimization Report 窗口工具栏的搜索框中输入文本。 | 使用文本模式筛选诊断信息。停止输入时即进行筛选。按 Enter 键可将此模式保存在搜索历史中。要禁用筛选，请清空搜索框。要使用搜索历史中的模式，请单击搜索框旁边的向下箭头。 |

#### 优化注释（Optimization Notes）

编辑器中的 Viewing Optimization Notes（查看优化注释）窗口为编译器生成的诊断信息提供上下文：

- In Caller Site（在调用方位置）
- In Callee Site（在被调用方位置）
- In Caller and Callee Site（在调用方和被调用方位置）

您可以按下表所述使用优化注释：

<!-- ==== PAGE 39 ==== -->
| 操作 | 目的 |
| --- | --- |
| 右键单击优化注释。 | 展开或折叠当前优化注释，或全部展开或折叠。打开 Optimization Reports（优化报告）对话框以调整优化报告查看设置。您可以在以下位置之一查看优化注释：Caller Site（调用方位置）、Callee Site（被调用方位置）、Caller Site and Callee Site（调用方位置和被调用方位置）。 |
| 双击优化注释标题。 | 展开或折叠当前优化注释。 |
| 双击诊断详细信息。 | 跳转到编辑器中的相应位置。 |
| 单击优化注释中的超链接。 | 显示指定函数被内联的位置。 |
| 单击帮助 (?) 图标。 | 获取所选诊断信息的详细帮助。默认浏览器将打开，如果您已连接到互联网，则会显示此诊断信息的帮助主题。 |
| 将鼠标悬停在折叠的优化注释上。 | 查看有关该优化注释的详细工具提示。 |

#### 过程间优化（Interprocedural Optimization，IPO）

Compiler Inline Report 窗口显示优化报告中 IPO 阶段的诊断信息。此窗口以树形结构显示信息。树中的每个条目在右侧窗格的 **Properties**（属性）选项卡和 **Inlining options**（内联选项）选项卡下都有对应的信息。

您可以按下表所述使用此窗口：

| 操作 | 目的 |
| --- | --- |
| 双击树中的诊断信息，或单击 **Properties** 选项卡下的源位置链接。 | 跳转到编辑器中的相应位置。 |
| 单击 **Just My Code**（仅我的代码）。 | 仅显示来自您代码的函数，筛选掉不属于当前解决方案文件树的所有文件记录。 |
| 在编辑器中右键单击函数体，然后选择 **Intel Compiler > Show Inline report for <function name>**（Intel 编译器 > 显示函数名的内联报告）。 | 查看指定函数的详细信息。 |
| 在编辑器中右键单击函数体，然后选择 **Intel Compiler > Show where <function name> in inlined**（Intel 编译器 > 显示函数名在何处被内联）。 | 显示指定函数被内联的位置。 |
| 在 Compiler Inline Report 窗口工具栏的搜索框中输入文本。 | 使用文本模式筛选诊断信息。停止输入时即进行筛选。按 Enter 键可将此模式保存在搜索历史中。要禁用筛选，请清空搜索框。 |

<!-- ==== PAGE 40 ==== -->
| 操作 | 目的 |
| --- | --- |
| 要使用搜索历史中的模式，请单击搜索框旁边的向下箭头。 | — |

#### 另请参阅

- 过程间优化（Interprocedural Optimization）
- `qopt-report-phase`、`Qopt-report-phase`

## 对话框帮助（Dialog Box Help）

本节提供有关对话框访问的信息，以及编译器、库和转换器对话框的信息。

### 使用 Intel® oneAPI DPC++/C++ Compiler（Use Intel® oneAPI DPC++/C++ Compiler）对话框

要访问「使用 Intel® oneAPI DPC++/C++ Compiler（Use Intel® oneAPI DPC++/C++ Compiler）」对话框：

1. 在 Solution Explorer 中选择一个或多个文件。
2. 右键单击并选择 **Intel Compiler > Use Intel oneAPI DPC++/C++ Compiler for selected file(s)...**（Intel 编译器 > 对所选文件使用 Intel oneAPI DPC++/C++ Compiler...）。

使用此对话框可将一个或多个所选文件的编译器更改为 Intel® oneAPI DPC++/C++ Compiler。

**Select the configuration(s) to update**（选择要更新的配置）：

1. 选择所需的配置。
2. 在 **Active configuration**（活动配置）或 **All configurations**（所有配置）中选择。

如果选择 All configurations，则当前所选文件的编译器将在所有配置中更改。

**Select the Platform Toolset**（选择平台工具集）：

1. 选择所需的工具集。

仅当您安装了多个平台工具集时才适用。

### 硬件配置文件引导优化（Hardware Profile-Guided Optimization）对话框

本主题包含以下对话框的信息：

- 硬件配置文件引导优化（Hardware Profile-Guided Optimization，HWPGO）对话框
- 应用程序调用（Application Invocations）对话框
- 编辑命令（Edit Command）对话框
- 命令（Command）对话框

#### 硬件配置文件引导优化（HWPGO）对话框

要访问 Hardware Profile-Guided Optimization 对话框，请选择 **Tools > Intel Compiler > Hardware Profile-Guided Optimization**（工具 > Intel 编译器 > 硬件配置文件引导优化）。

使用 Hardware Profile-Guided Optimization 对话框设置 HWPGO 的选项。

**Phase 1 - Generate Application**（阶段 1 - 生成应用程序）：此阶段使用 `/fprofile-sample-generate` 选项编译项目，使编译器和链接器能够为 HWPGO 生成信息并调整优化。您可以选择出现在 **Compiler Options**（编译器选项）中的命令行编译器选项，其值可以是以下之一：

- `/fprofile-sample-generate`
- `/fprofile-sample-generate=keep-all-opt`

<!-- ==== PAGE 41 ==== -->
- `/fprofile-sample-generate=med-fidelity`
- `/fprofile-sample-generate=max-fidelity`

> 注意：默认编译器选项 `/fprofile-sample-generate` 不会影响 HWPGO 的任何优化。它等同于 `/fprofile-sample-generate=keep-all-opt`。
>
> 有关此编译器选项的详细信息，请参阅 `fprofile-sample-generate`。

**Phase 2 - Hardware Profiling**（阶段 2 - 硬件性能分析）：此阶段在 Application Invocations（应用程序调用）对话框中运行应用程序，以创建基于性能监控单元（Performance Monitoring Unit，PMU）的配置文件以及几个 LLVM 配置文件数据文件。基于 PMU 的配置文件由 Intel® VTune™ Profiler 提供的 SEP 工具创建。LLVM 配置文件数据文件由 `llvm-profgen` 工具创建。

您可以在 **Profile types**（配置文件类型）中选择配置文件类型。有关更多信息，请参阅 Hardware Profile-Guided Optimization。类型包括：

- **Execution Frequency**（执行频率）：为 HWPGO 启用执行频率反馈。
- **Execution Frequency and Branch Mispredict**（执行频率和分支预测错误）：为 HWPGO 启用执行频率和分支预测错误反馈。

单击 **Applications Invocations**（应用程序调用）以在列表中添加新应用程序或编辑现有应用程序。

**Phase 3 - Optimize with Profile Data**（阶段 3 - 使用配置文件数据优化）：此阶段执行 HWPGO。

取消选中该复选框以跳过此阶段。

**Profile Directory**（配置文件目录）：包含配置文件的目录。单击 **Edit**（编辑）编辑配置文件目录，或单击 **Browse**（浏览）按钮浏览配置文件目录。

**Show this dialog next time**（下次显示此对话框）：取消选中此复选框可在不显示此对话框的情况下运行 HWPGO。HWPGO 将使用先前保存的设置。

**Save Settings**（保存设置）：单击以保存您的设置。

**Run**（运行）：单击以启动 HWPGO。

**Cancel**（取消）：单击以关闭此对话框而不启动 HWPGO。

#### 应用程序调用（Application Invocations）对话框

要访问 Application Invocations 对话框，请单击 Hardware Profile-Guided Optimization 对话框中的 **Application Invocations...**。使用 Hardware Profile-Guided Optimization 对话框配置应用程序选项并添加附加调用。

应用程序列表来自 Startup Project（启动项目）的调试设置。

**Merge Environment**（合并环境）：选中此复选框可将应用程序环境与操作系统定义的环境合并。

要添加、编辑或删除应用程序，请单击其中一个按钮。

- **Add**（添加）：单击以在 Add Command（添加命令）对话框中添加新应用程序。
- **Duplicate**（复制）：选择应用程序后单击以复制其设置，从而使用不同的设置。
- **Edit**（编辑）：选择应用程序后单击以在 Edit Command（编辑命令）对话框中更改其设置。
- **Delete**（删除）：单击以从列表中删除所选应用程序。
- **OK**（确定）：单击以保存设置并关闭此对话框。
- **Cancel**（取消）：单击以放弃设置并关闭此对话框。

#### 添加命令（Add Command）对话框

要访问 Add Command 对话框，请单击 Application Invocations 对话框中的 **Add**。使用 Add Command 对话框在 Application Invocations 对话框中添加新应用程序。

<!-- ==== PAGE 42 ==== -->
**Command**（命令）：添加新应用程序或编辑现有应用程序。单击 **Edit** 打开包含宏列表的 Command（命令）对话框。单击 **Browse** 导航到包含该应用程序的其他目录。

**Command Arguments**（命令参数）：输入应用程序所需的参数。

**Post Commands**（后置命令）：添加新的或编辑现有的、在 Command 之后运行的 `llvm-profgen` 命令。单击 **Add** 将新的 `llvm-profgen` 命令追加到列表中。选择现有命令后单击 **Duplicate** 可复制其设置以进一步修改。单击 **Delete** 删除所选命令。

**Working Directory**（工作目录）：输入新的或编辑应用程序的工作目录。单击 **Edit** 打开包含宏列表的 Working Directory（工作目录）对话框。单击 **Browse** 导航到应用程序的工作目录。

**Environment**（环境）：输入此应用程序所需的环境变量。

**Merge Environment**：选中此复选框可将应用程序环境与操作系统定义的环境合并。

**Load from Debugging Settings**（从调试设置加载）：单击以加载此应用程序的调试设置。

**OK**：单击以保存设置并关闭此对话框。

**Cancel**：单击以放弃设置并关闭此对话框。

> 注意：Edit Command 和 Add Command 对话框类似。要使用 Edit Command 对话框，请将上述选项中的 Add 替换为 Edit。

#### 命令（Command）对话框

要访问 Command 对话框，请单击 Edit Command 对话框中的 **Edit**，或单击 Add Command 对话框中的 **Add**。使用 Command 对话框指定或更改在 HWPGO 中运行的应用程序所使用的宏。

从列表中选择一个宏，然后单击以下按钮之一：

- **Macro**（宏）：单击以显示或关闭可用宏的列表。
- **Insert**（插入）：单击以使用所选宏。
- **OK**：单击以保存设置并关闭此对话框。
- **Cancel**：单击以放弃设置并关闭此对话框。

#### 另请参阅

- 硬件配置文件引导优化（Hardware Profile-Guided Optimization）
- 配置文件引导优化（Profile Guided Optimization）对话框
- 选项：配置文件引导优化（PGO）对话框

### 选项：编译器（Options: Compilers）对话框

要访问 Compilers（编译器）页面：

1. 打开 **Tools > Options**。
2. 在左侧窗格中，对于 `icx`，选择 **Intel Compilers and Libraries > C++ > Compilers**；对于 `icx-cl -fsycl`，选择 **Intel Compilers and Libraries > DPC++ > Compilers**。

**Compiler Selection for Intel® C++**（Intel® C++ 的编译器选择）：

**Target Platform**（目标平台）：选择您的目标平台。

<!-- ==== PAGE 43 ==== -->
**Platform Toolset/Selected Compiler**（平台工具集/所选编译器）：为您的平台工具集选择编译器。左列列出平台工具集名称。右列列出用于选择编译器的组合框。当前表中所有组合框的默认值均为 `<Latest>`（最新）。

> 注意：左列包含 Intel® C++ Compiler Classic 和 Intel® oneAPI DPC++/C++ Compiler 选项。**Intel C++ Compiler <major.minor>**（例如 19.2）选择 Intel® C++ Compiler Classic（icc）。**Intel C++ Compiler <major>**（例如 2021）选择 Intel® oneAPI DPC++/C++ Compiler（icx）。

**Default Options**（默认选项）：为所选编译器设置默认选项。您可以为每个所选编译器指定此设置。

**Environment**（环境）：设置自定义环境变量。您可以为每个所选编译器指定此设置。

> 注意：Environment 选项仅适用于 `icx`。

**Compiler Information**（编译器信息）：显示所选编译器的详细说明。

**Reset All**（全部重置）：将对话框中的所有内容恢复为默认值。

**Compiler Selection for Intel® oneAPI DPC++**（Intel® oneAPI DPC++ 的编译器选择）：

**Platform Toolset/Selected Compiler**：为您的平台工具集选择编译器。左列列出平台工具集名称。右列列出用于选择编译器的组合框。当前表中所有组合框的默认值均为 `<Latest>`。

**Default Options**：为所选编译器设置默认选项。您可以为每个所选编译器指定此设置。

**Environment**：设置自定义环境变量。您可以为每个所选编译器指定此设置。

> 注意：Environment 选项仅适用于 `icx`。

**Compiler Information**：显示所选编译器的详细说明。

**Reset All**：将对话框中的所有内容恢复为默认值。

#### 另请参阅

- 选项：Intel Libraries for oneAPI（Options: Intel Libraries for oneAPI）对话框

### Intel Libraries for oneAPI（Options: Intel Libraries for oneAPI）对话框

使用 Intel Libraries for oneAPI 对话框指定要与 Microsoft Visual C++* 编译器一起使用的独立库版本。

要访问 Intel Libraries for oneAPI 对话框：

1. 打开 **Tools > Options**。
2. 选择 **Intel Compilers and Libraries > Intel Libraries for oneAPI**。

在对话框中，您可以从下拉框中选择所需的库版本，其值可以是以下之一：

- **oneDAL**
- **Intel IPP**
- **oneTBB**
- **oneMKL**
- **Reset All**（全部重置）：使用最新库（默认）

<!-- ==== PAGE 44 ==== -->
> 注意：要启用或禁用 Intel Libraries for oneAPI，请使用位于 Configuration Properties（配置属性）类别中的属性页。

#### 产品与性能信息

性能因使用情况、配置和其他因素而异。了解更多信息，请访问 www.Intel.com/PerformanceIndex。

公告修订号 #20201201

#### 另请参阅

- 使用 Intel® Libraries for oneAPI（Use Intel® Libraries for oneAPI）

### 选项：转换器（Options: Converter）对话框

要访问 Converter（转换器）页面：

1. 单击 **Tools > Options**。
2. 选择 **Intel Compilers and Libraries > C++ > Converter**。

使用 Converter 页面指定将 Intel® C++ 解决方案（.icproj）从较旧版本的 Microsoft Visual Studio 升级到 Microsoft Visual Studio 2019 或更高版本支持的 C++ 项目（.vcxproj）时要使用的平台工具集。解决方案升级后，.icproj 文件将不再使用，可以删除。

**X64**：选择在转换基于 x64 体系结构的项目时要使用的所需编译器版本。

**Reset All**：单击此按钮可使用默认平台工具集。

### 选项：优化报告（Options: Optimization Reports）对话框

要访问 Optimization Reports 页面，请单击 **Tools > Options**，然后选择 **Intel Compilers and Libraries > Optimization Reports**。使用此页面指定优化报告的显示方式。此页面与项目或解决方案的 Diagnostics（诊断）属性页一起，定义 Visual Studio* 中优化报告查看的设置。

**General**（常规）：

**Always Show Compiler Inline Report**（始终显示编译器内联报告）：指定在存在内联诊断信息时，构建或重新构建解决方案或项目后是否显示 Compiler Inline Report。

**Always Show Compiler Optimization Report**（始终显示编译器优化报告）：指定在存在优化诊断信息时，构建或重新构建解决方案或项目后是否显示 Compiler Optimization Report。此选项的优先级高于 Always Show Compiler Inline Report。如果两个选项均设置为 True，则默认焦点在此窗口上。

**Show Optimization Notes in Text Editor Margin**（在文本编辑器边距中显示优化注释）：指定优化注释是否作为源代码批注出现在编辑器中。

**Optimization Notes in Text Editor**（文本编辑器中的优化注释）：

**Collapse by Default**（默认折叠）：指定优化注释默认是展开还是折叠。

**Show Optimization Notes**（显示优化注释）：指定源代码批注是否出现在编辑器中。

**Site**（位置）：指定优化注释出现在编辑器中的位置。从以下选项中选择：

- Caller Site（调用方位置）
- Callee Site（被调用方位置）
- Caller and Callee Sites（调用方和被调用方位置）

<!-- ==== PAGE 45 ==== -->
#### 另请参阅

- 优化报告：在 Visual Studio* 中启用（Optimization Reports: Enabling in Visual Studio*）

### 选项：配置文件引导优化（Options: Profile Guided Optimization）对话框

使用 Profile Guided Optimization (PGO) 页面指定 PGO 的设置。要访问 Profile Guided Optimization 页面，请单击 **Tools > Options**，然后选择 **Intel Compilers and Libraries > Profile Guided Optimization**。

**PGO Options**（PGO 选项）：

**Show PGO Dialog**（显示 PGO 对话框）：指定开始 PGO 时是否显示 Profile Guided Optimization 对话框。

#### 另请参阅

- 在 Microsoft Visual Studio* 中使用配置文件引导优化（Use Profile Guided Optimization in Microsoft* Visual Studio*）
- 配置文件引导优化（Profile Guided Optimization）对话框

### 配置文件引导优化（Profile Guided Optimization，PGO）对话框

本主题包含以下对话框的信息：

- 配置文件引导优化（Profile Guided Optimization，PGO）对话框
- 应用程序调用（Application Invocations）对话框
- 编辑命令（Edit Command）对话框
- 命令（Command）对话框

#### 配置文件引导优化（PGO）对话框

要访问 Profile Guided Optimization 对话框，请选择 **Tools > Intel Compiler > Instrumented Profile Guided Optimization**（工具 > Intel 编译器 > 插桩配置文件引导优化）。

使用 Profile Guided Optimization 对话框设置配置文件引导优化的选项。

**Phase 1 - Instrument**（阶段 1 - 插桩）：此阶段为配置文件引导优化生成插桩目标文件。您选择的每个优化插桩对应的命令行编译器选项会出现在 **Compiler Options** 中。

- **Enable Function Ordering in the optimized application**（在优化后的应用程序中启用函数排序）：选中此复选框以使用配置文件信息对静态和外部例程进行排序。此优化指定链接器应链接应用程序函数的顺序。此优化可以通过改善代码局部性和减少分页来提高应用程序性能。
- **Enable Static Data Layout in the optimized application**（在优化后的应用程序中启用静态数据布局）：选中此复选框以根据配置文件信息对静态全局数据项进行排序。此优化指定链接器应链接程序全局数据的顺序。此优化可以通过改善静态全局数据的局部性、减少大数据集的分页以及改善数据缓存的使用来提高应用程序性能。
- **Instrument with guards for threaded application**（为线程应用程序使用守卫进行插桩）：选中此复选框以生成插桩目标文件，该文件包含在并行度较高的应用程序上收集 PGO 数据的功能。选择某个选项会生成静态配置文件信息文件（.spi），但也会增加并行构建所需的时间。

取消选中该复选框可跳过此阶段，以节省运行配置文件引导优化所需的时间。跳过此阶段时，运行配置文件引导优化将使用现有配置文件信息。例如，当您修改代码以修复 bug 且该修复不影响项目架构时，您可能希望跳过此阶段。

**Phase 2 - Run Instrumented Application(s)**（阶段 2 - 运行插桩应用程序）：此阶段运行上一阶段生成的插桩应用程序以及 Application Invocations 对话框中的其他应用程序。要在列表中添加新应用程序或编辑现有应用程序，请单击 **Applications Invocations**。

<!-- ==== PAGE 46 ==== -->
取消选中该复选框可跳过此阶段，以节省运行配置文件引导优化所需的时间。跳过此阶段时，运行配置文件引导优化将不会运行列表中的应用程序。例如，当您修改代码以修复 bug 且该修复不影响项目架构时，您可能希望跳过此阶段。

**Phase 3 - Optimize with Profile Data**（阶段 3 - 使用配置文件数据优化）：此阶段执行配置文件引导优化。

取消选中该复选框以跳过此阶段。

**Profile Directory**：包含配置文件的目录。单击 **Edit** 编辑配置文件目录，或单击 **Browse** 按钮浏览配置文件目录。

**Show this dialog next time**：取消选中此复选框可在不显示此对话框的情况下运行配置文件引导优化。配置文件引导优化将使用这些设置。

**Save Settings**：单击以保存您的设置。

**Run**：单击以启动配置文件引导优化。

**Cancel**：单击以关闭此对话框而不启动配置文件引导优化。

#### 应用程序调用（Application Invocations）对话框

要访问 Application Invocations 对话框，请单击 Profile Guided Optimization 对话框中的 **Application Invocations...**。使用 Profile Guided Optimization 对话框为您的应用程序配置应用程序选项，并在运行配置文件引导优化时添加其他应用程序。

应用程序列表来自 Startup Project 的调试设置。

**Merge Environment**：选中此复选框可将应用程序环境与操作系统定义的环境合并。

要添加、编辑或删除应用程序，请单击其中一个按钮。

- **Add**：单击以在 Add Command 对话框中添加新应用程序。
- **Duplicate**：选择应用程序后单击以复制其设置，从而可以使用不同的设置。
- **Edit**：选择应用程序后单击以在 Edit Command 对话框中更改其设置。
- **Delete**：单击以从列表中删除所选应用程序。
- **OK**：单击以保存设置并关闭此对话框。
- **Cancel**：单击以放弃设置并关闭此对话框。

#### 添加命令（Add Command）对话框

要访问 Add Command 对话框，请单击 Application Invocations 对话框中的 **Add**。使用 Add Command 对话框在 Application Invocations 对话框中添加新应用程序。

**Command**：添加新应用程序或编辑现有应用程序。单击 **Edit** 打开包含宏列表的 Command 对话框。单击 **Browse** 导航到包含该应用程序的其他目录。

**Command Arguments**：输入应用程序所需的参数。

**Working Directory**：输入新的或编辑应用程序的工作目录。单击 **Edit** 打开包含宏列表的 Working Directory 对话框。单击 **Browse** 导航到应用程序的工作目录。

**Environment**：输入此应用程序所需的环境变量。

**Merge Environment**：选中此复选框可将应用程序环境与操作系统定义的环境合并。

**Load from Debugging Settings**：单击以加载此应用程序的调试设置。

<!-- ==== PAGE 47 ==== -->
**OK**：单击以保存设置并关闭此对话框。

**Cancel**：单击以放弃设置并关闭此对话框。

> 注意：Edit Command 和 Add Command 对话框类似。要使用 Edit Command 对话框，请将上述选项中的 Add 替换为 Edit。

#### 命令（Command）对话框

要访问 Command 对话框，请单击 Edit Command 对话框中的 **Edit**，或单击 Add Command 对话框中的 **Add**。使用 Command 对话框指定或更改在配置文件引导优化中运行的应用程序所使用的宏。

从列表中选择一个宏，然后单击以下按钮之一。

- **Macro**：单击以显示或关闭可用宏的列表。
- **Insert**：单击以使用所选宏。
- **OK**：单击以保存设置并关闭此对话框。
- **Cancel**：单击以放弃设置并关闭此对话框。

#### 另请参阅

- 在 Microsoft Visual Studio 中使用配置文件引导优化（Use Profile Guided Optimization in Microsoft Visual Studio*）
- 选项：配置文件引导优化（Options: Profile Guided Optimization）

### 选项：代码覆盖率（Options: Code Coverage）对话框

要访问 Code Coverage 页面，请单击 **Tools > Options**，然后选择 **Intel Compilers and Libraries > Code Coverage**。

使用此页面指定代码覆盖率的设置。这些设置在运行分析时使用。

**Codecov Options**（Codecov 选项）：

使用可用选项：

- 选择用于显示已覆盖和未覆盖代码的颜色。
- 启用或禁用进度表。
- 设置网页所有者的电子邮件地址和名称。

**General**（常规）：

**Show Code Coverage Dialog**（显示代码覆盖率对话框）：指定开始代码覆盖率时是否显示 Code Coverage 对话框。

**Profmerge Options**（Profmerge 选项）：

**Suppress Startup Banner**（禁止显示启动横幅）：指定是否显示版本信息。

**Verbose**（详细）：指定是否显示附加的信息和警告消息。

#### 另请参阅

- 在 Microsoft Visual Studio* 中使用代码覆盖率（Use Code Coverage in Microsoft Visual Studio*）
- 代码覆盖率（Code Coverage）对话框

<!-- ==== PAGE 48 ==== -->
### 代码覆盖率（Code Coverage）对话框

要访问 Code Coverage 对话框，请选择 **Tools > Intel Compiler > Code Coverage...**。

使用 Code Coverage 对话框设置代码覆盖率功能。

**Phase 1 - Instrument**（阶段 1 - 插桩）：选中此复选框可将代码编译为插桩应用程序。选中 **Instrument with guards for threaded applications**（为线程应用程序使用守卫进行插桩）复选框以生成插桩目标文件，该文件包含在并行度较高的应用程序上收集 PGO 数据的功能。所使用的编译器选项显示在 **Compiler Options** 中。

取消选中 Phase 1 - Instrument 复选框以跳过此阶段。

**Phase 2 - Run Instrumented Application(s)**（阶段 2 - 运行插桩应用程序）：选中此复选框可运行插桩应用程序以及其他应用程序。

您可以通过选择 **Application Invocations...** 按钮访问 Application Invocations 对话框，以指定应用程序的运行选项。

取消选中 Phase 2 - Run Instrumented Application(s) 复选框以跳过此阶段。

**Phase 3 - Generate Report**（阶段 3 - 生成报告）：选中此复选框可生成包含插桩应用程序运行结果的报告。

选择 **Settings...** 按钮访问 Code Coverage Settings（代码覆盖率设置）对话框以配置设置。

**Profile Directory**：配置文件的存储位置。

**Browse**：用于浏览配置文件目录的按钮。

**Show this dialog next time**：选择此按钮可在运行配置文件引导优化时访问对话框。

**Save Settings**：选择此按钮以保存您的设置。

**Run**：选择此按钮以启动配置文件引导优化。

**Cancel**：选择此按钮以关闭此对话框而不启动配置文件引导优化。

#### 另请参阅

- 在 Microsoft Visual Studio* 中使用代码覆盖率（Use Code Coverage in Microsoft Visual Studio*）
- 代码覆盖率设置（Code Coverage Settings）对话框

### 代码覆盖率设置（Code Coverage Settings）对话框

要访问 Code Coverage Settings 对话框，请选择 Code Coverage 对话框中的 **Settings** 按钮。使用 Code Coverage Settings 对话框指定生成报告的设置。

**Codecov Options**：

**Additional Options**（附加选项）：您在编辑框中输入的任何命令都将传递给工具：Codecov.exe。

**Ignore Object Unwind Handlers**（忽略对象展开处理程序）：设置为 True 以忽略对象展开处理程序。

**Show Execution Counts**（显示执行计数）：设置为 True 以在报告中显示动态执行计数。

**Treat Partially-covered Code As Fully-covered**（将部分覆盖的代码视为完全覆盖）：设置为 True 以将部分覆盖的代码视为完全覆盖的代码。

**Profmerge Options**：

**Additional Options**：您在编辑框中输入的任何命令都将传递给工具：Profmerge.exe。

**Dump Profile Information**（转储配置文件信息）：设置为 True 以在报告中包含配置文件信息。

**Exclude Functions**（排除函数）：输入将从配置文件中排除的函数。函数必须以逗号（","）分隔。句点（"."）可用作函数名中的通配符。
