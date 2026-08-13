<!-- ==== PAGE 814 ==== -->


优化报告（Optimization Reports）

**补充信息：**

- 视代码特性而定，此选项有时会增加二进制文件的大小。

## 避免引用编译器专属库

虽然编译器专属库旨在提升应用程序的性能，但它们会增加二进制文件的大小。

某些编译器选项可以改善代码大小。

- **优点：** 编译器不会假定存在编译器专属库。它只会生成源代码中出现的调用。
- **缺点：** 如果库代码位于热点中，此方法可能会牺牲性能。此外，由于无法假定存在任何库，某些编译器优化将被抑制。

**Linux**

使用选项 `ffreestanding`

**Windows**

使用选项 `Qfreestanding-`

**注意：** 此 Windows 选项不适用于 SYCL。

**补充信息：**

- 此选项隐含选项 `fno-builtin`。您可以通过显式指定选项 `fbuiltin` 来覆盖该默认设置。
- 视代码特性而定，此选项有时会增加二进制文件的大小。

## 使用过程间优化

使用过程间优化（IPO）可以减少代码大小。它支持死代码消除，并抑制为始终内联或在执行期间被证明永远不会被调用的函数生成代码。

- **优点：** 视代码特性而定，此优化可以减小可执行文件的大小并提升性能。
- **缺点：** 视代码/应用程序而定，二进制文件的大小可能会增加。

**Linux**

使用选项 `ipo`

**Windows**

使用选项 `Qipo`

**注意：** 如果您计划将目标文件作为最终产品的一部分交付，不建议使用此方法。

## 优化报告

编译器选项 `qopt-report`（Linux*）和 `[Q]opt-report`（Windows*）可生成不同详细程度的优化报告。列于「优化报告选项（Optimization Report Options）」之下的相关编译器选项，允许您指定优化阶段、将输出定向到文件（而非 stderr），以及指定函数和方法以 mangled（修饰）名称还是 demangled（反修饰）名称显示。

<!-- ==== PAGE 815 ==== -->


某些选项允许您请求在编译步骤或链接步骤期间生成优化报告。

**注意：** 许多过程间优化（IPO）既可以在编译时执行，也可以在链接时执行，因此您可能会看到不同的信息。优化级别的差异以及配置文件引导优化（PGO）工具的使用，也会产生不同的结果。

下表列出了可用的优化报告选项：

| Linux | Windows | 说明 |
| --- | --- | --- |
| `-qopt-report[=n]` | `/Qopt-report[:n]` | 启用不同详细程度的优化报告生成。n 的有效值为 0 到 3。默认情况下，指定此选项而不传递值时，编译器将生成中等详细程度的报告。数值越大，详细程度越高。 |
| `-qopt-report-file=file` | `/Qopt-report-file:file` | 生成优化报告，并将报告输出定向到指定的文件名。如果省略路径，文件将在当前目录中创建。要在其他目录中创建文件，请指定输出文件的完整路径及其文件名。 |
| `-qopt-report-stdout` | `/Qopt-report-stdout` | 等效于 `-qopt-report-file=stdout` 或 `/Qopt-report-file:stdout`。 |
| `-qopt-report-phase[=list]` | `/Qopt-report-phase[:list]` | 指定生成报告时要使用的优化阶段列表（以逗号分隔）。如果未指定阶段，编译器默认为全部。您可以使用 `[Q]opt-report-help` 选项请求所有可用阶段的列表。 |
| `-qopt-report-names` | `/Qopt-report-names` | 指定优化报告中显示 mangled（修饰）名称还是 demangled（反修饰）名称。如果未指定此选项，默认使用 demangled（反修饰）名称。如果指定 mangled，则会向优化报告中的名称添加编码（encoding，也称为修饰 decoration）。当您希望将注释与汇编列表对应起来时，此选项很适用。如果指定 demangled，则不会向优化报告中的名称添加编码（或修饰）。当您希望将注释与源代码列表对应起来时，此选项很适用。如果使用此选项，则无需指定 `-qopt-report`（Linux）或 `/Qopt-report`（Windows）选项。 |

## 另请参阅

- `qopt-report`、`Qopt-report` 编译器选项
- `qopt-report-file`、`Qopt-report-file` 编译器选项
- `qopt-report-names`、`Qopt-report-names` 编译器选项
- `qopt-report-phase`、`Qopt-report-phase` 编译器选项
- `qopt-report-stdout`、`Qopt-report-stdout` 编译器选项
