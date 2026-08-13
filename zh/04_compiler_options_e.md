<!-- ==== PAGE 228 ==== -->
**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `qopt-report`、`Qopt-report` 编译器选项

## 浮点选项（Floating-Point Options）

本节包含与浮点计算相关的编译器选项说明。选项按字母顺序排列。

### ffp-accuracy, Qfp-accuracy

允许您指定浮点运算和库调用所需的准确度（精度）。

**语法**

Linux 系统：
`-ffp-accuracy=value`

Windows 系统：
`/Qfp-accuracy:value`

**参数**

`value` 是编译器应使用的准确度。可能的值有：

- `high`：将最大误差设置为 1 ULP（末位单位，units-in-the-last-place）。
- `medium`：将最大误差设置为 4 ULP。
- `low`：将单精度函数的最大误差设置为 11 位准确度（约 8192 ULP），将双精度函数的最大误差设置为 26 位准确度。
- `sycl`：由 OpenCL 规范针对数学函数准确度的规定决定，请参阅 Relative Error as ULPs。
- `cuda`：由 CUDA 标准决定，请参阅 Mathematical Functions。

**默认**

OFF（关闭）

如果未指定 `ffp-accuracy` 或 `Qfp-accuracy` 选项：

- 在主机上，浮点运算和库调用的准确度由选项 `-fp-model`（Linux*）和选项 `/fp`（Windows*）的设置决定。
- 在设备卸载（offload）设备上，默认准确度取决于设备。

<!-- ==== PAGE 229 ==== -->
**说明**

此选项允许您指定浮点运算和库调用所需的准确度（精度）。准确度要求应用于主机代码，如果使用了 OpenMP 和 SYCL 设备代码，也应用于这些代码。此选项仅支持使用 SYCL 和 OpenMP 的 CPU 提前编译（AOT，Ahead of Time）。

**警告：** 此选项与 `fimf-*` 和 `Qimf-*` 选项不兼容。如果将此选项与其中任何选项一起使用，将报告错误。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fp-model`、`fp` 编译器选项

### ffp-contract

控制编译器何时允许形成融合浮点运算，例如融合乘加（FMA，fused multiply-add）。融合运算可以产生比分别执行各个运算更精确的结果。

**语法**

Linux 系统：
`-ffp-contract=keyword`

Windows 系统：
无

**参数**

`keyword` 可能的值有：

- `fast`：跨语句融合浮点运算。
- `on`：在同一语句内融合浮点运算。
- `off`：不融合浮点运算。

**默认**

`-ffp-contract=fast`

跨语句融合浮点运算。但是，如果指定了选项 `-fp-model=strict`，默认值为 `-ffp-contract=off`。

<!-- ==== PAGE 230 ==== -->
**说明**

此选项控制编译器何时允许形成融合浮点运算，例如融合乘加（FMA）。融合运算可以产生比分别执行各个运算更精确的结果。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fp-model`、`fp` 编译器选项

### fimf-absolute-error, Qimf-absolute-error

定义数学库函数结果的最大允许绝对误差。

**语法**

Linux 系统：
`-fimf-absolute-error=value[:funclist]`

Windows 系统：
`/Qimf-absolute-error:value[:funclist]`

**参数**

`value` 是一个正的浮点数。如果绝对误差小于或等于 `value`，则数学库函数结果的误差可以超过最大相对误差（max-error）设置。

数字格式为 `[digits] [.digits] [ { e | E }[sign]digits]`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-absolute-error=0.00001:sin,sinf`（或 `/Qimf-absolute-error:0.00001:sin,sinf`）来同时指定单精度和双精度正弦函数的最大允许绝对误差。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-absolute-error=0.00001:/` 或 `/Qimf-absolute-error: 0.00001:/`。

**默认**

零（"0"）

绝对误差设置为 0 意味着函数受相对误差设置约束。这是默认行为。

**说明**

此选项定义数学库函数结果的最大允许绝对误差。

<!-- ==== PAGE 231 ==== -->
此选项可以提高运行时性能，但可能会降低结果的准确度。

此选项仅影响可能返回值为零的函数，例如 `log`、`sin`、`asin` 等。

特定函数的相对误差要求由设置最大相对误差（max-error）和精度的选项决定。函数的返回值必须具有小于 `max-error` 值的相对误差，或小于 `absolute-error` 值的绝对误差。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-absolute-error=0.00001:sin` 或 `/Qimf-absolute-error:0.00001:sin`，或 `-fimf-absolute-error=0.00001:sqrtf` 或 `/Qimf-absolute-error:0.00001:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

**注意：** 库 LIBM（数学库，Math Library）和 SVML（短向量数学库，Short Vector Math Library）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-accuracy-bits, Qimf-accuracy-bits

定义数学库函数结果（包括除法和平方根）的相对误差。

<!-- ==== PAGE 232 ==== -->
**语法**

Linux 系统：
`-fimf-accuracy-bits=bits[:funclist]`

Windows 系统：
`/Qimf-accuracy-bits:bits[:funclist]`

**参数**

`bits` 是一个正的浮点数，表示编译器应使用的正确位数。

数字格式为 `[digits] [.digits] [ { e | E }[sign]digits]`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-accuracy-bits=23:sin,sinf`（或 `/Qimf-accuracy-bits:23:sin,sinf`）来同时指定单精度和双精度正弦函数的相对误差。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-accuracy-bits=10.0:/f` 或 `/Qimf-accuracy-bits:10.0:/f`。

**默认**

`-fimf-precision=medium` 或 `/Qimf-precision:medium`

编译器在调用数学库函数时使用中等精度。请注意，其他选项可能会影响精度；详见下文。

**说明**

此选项以正确位数衡量，定义数学库函数结果的相对误差。

以下公式用于将位数转换为 ulps：`ulps = 2p-1-bits`，其中 p 是目标格式的尾数位数（单精度、双精度和长双精度分别为 24、53 和 64）。

此选项可能会影响运行时性能和结果的准确度。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如下所示：

Linux

- `-fimf-accuracy-bits=23:sinf,cosf,logf`
- `-fimf-accuracy-bits=52:sqrt,/,trunc`
- `-fimf-accuracy-bits=10:powf`

Windows

- `/Qimf-accuracy-bits:23:sinf,cosf,logf`
- `/Qimf-accuracy-bits:52:sqrt,/,trunc`
- `/Qimf-accuracy-bits:10:powf`

<!-- ==== PAGE 233 ==== -->
如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

您可以使用三个选项来表示最大相对误差。如下所示：

Linux

- `-fimf-precision`
- `-fimf-max-error`
- `-fimf-accuracy-bits`

Windows

- `/Qimf-precision`
- `/Qimf-max-error`
- `/Qimf-accuracy-bits`

如果指定了这些选项中的多个，则最大相对误差的默认值由命令行上最后指定的一个决定。

如果未指定上述任何选项，则最大相对误差的默认值由以下选项的设置决定：

- `-fp-model`（Linux）或 `/fp`（Windows）

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-arch-consistency, Qimf-arch-consistency

确保数学库函数在同一架构的不同微架构实现上产生一致的结果。

<!-- ==== PAGE 234 ==== -->
**语法**

Linux 系统：
`-fimf-arch-consistency=value[:funclist]`

Windows 系统：
`/Qimf-arch-consistency:value[:funclist]`

**参数**

`value` 是逻辑值 "true" 或 "false" 之一。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-arch-consistency=true:sin,sinf`（或 `/Qimf-arch-consistency:true:sin,sinf`）来同时指定单精度和双精度正弦函数的一致结果。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-arch-consistency=true:/` 或 `/Qimf-arch-consistency:true:/`。

**默认**

false

某些数学库函数的实现在同一架构的不同实现上可能产生略有不同的结果。

**说明**

此选项确保数学库函数在同一架构的不同微架构实现（例如，Intel® 64 架构的不同微架构实现）上产生一致的结果。一致性仅对单个二进制文件有保证。一致性不跨不同架构保证。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如：

Linux

如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-arch-consistency=true:sin` 或 `-fimf-arch-consistency=false:sqrtf`。

Windows

<!-- ==== PAGE 235 ==== -->
如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `/Qimf-arch-consistency:true:sin` 或 `/Qimf-arch-consistency:false:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

`-fimf-arch-consistency`（Linux*）和 `/Qimf-arch-consistency`（Windows*）选项可能会降低运行时性能，但该选项将在所有 Intel® 处理器以及兼容的非 Intel 处理器上提供逐位一致的结果，无论微架构如何。此选项可能无法在不同架构之间提供逐位一致的结果。

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-domain-exclusion, Qimf-domain-exclusion

指示数学函数必须在其上提供正确结果的输入参数定义域。

<!-- ==== PAGE 236 ==== -->
**语法**

Linux 系统：
`-fimf-domain-exclusion=classlist[:funclist]`

Windows 系统：
`/Qimf-domain-exclusion:classlist[:funclist]`

**参数**

`classlist` 是以下内容之一：

- 您可以将其从函数定义域中排除的以下一个或多个浮点值类别，而不会影响程序的正确性。支持的类别名称有：

  - `extremes`：此类用于不在给定函数参数的通常定义域内的值。
  - `nans`：表示 "x=NaN"。
  - `infinities`：表示 "x=无穷大"。
  - `denormals`：表示 "x=非规格化（denormal）"。
  - `zeros`：表示 "x=0"。

  每个 `classlist` 元素对应一个 2 的幂。排除属性是相关 2 的幂的逻辑或（即一个位掩码（bitmask））。

  以下显示从 classlist 助记符到数值的当前映射：

| 类别 | 数值 |
| --- | --- |
| extremes | 1 |
| nans | 2 |
| infinities | 4 |
| denormals | 8 |
| zeros | 16 |
| none | 0 |
| all | 31 |
| common | 15 |
| other combinations | 所使用值的按位或 |

  您必须指定与要排除的类别对应的整数值。

  请注意，对于被排除的值，可能会发生意外结果。

- 以下短记号（short-hand token）之一：

  - `none`：表示没有任何支持的类别从定义域中排除。要指示此记号，请指定 0，如 `-fimf-domain-exclusion=0`（或 `/Qimf-domain-exclusion:0`）。
  - `all`：表示所有支持的类别都从定义域中排除。要指示此记号，请指定 31，如 `-fimf-domain-exclusion=31`（或 `/Qimf-domain-exclusion:31`）。

<!-- ==== PAGE 237 ==== -->
  - `common`：与指定 `extremes,nans,infinities,denormals` 相同。要指示此记号，请指定 15（1 + 2 + 4 + 8），如 `-fimf-domain-exclusion=15`（或 `/Qimf-domain-exclusion:15`）。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-domain-exclusion=4:sin,sinf`（或 `/Qimf-domain-exclusion:4:sin,sinf`）来同时指定单精度和双精度正弦函数的无穷大。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定：

`-fimf-domain-exclusion=4` 或 `/Qimf-domain-exclusion:4`

`-fimf-domain-exclusion=5:/,powf` 或 `/Qimf-domain-exclusion:5:/,powf`

`-fimf-domain-exclusion=23:log,logf,/,sin,cosf` 或 `/Qimf-domain-exclusion:23:log,logf,/,sin,cosf`

如果您不指定 `funclist` 参数，则定义域限制适用于所有数学库函数。

**默认**

零（"0"）

编译器在调用数学库函数时使用默认启发式方法。

**说明**

此选项指示数学函数必须在其上提供正确结果的输入参数定义域。它指定，如果 `funclist` 中指定的函数在数值类别上不产生符合标准的结果，您的程序仍将正常运行。

此选项可能会影响运行时性能和结果的准确度。排除的类别越多，可以使用越快的代码序列。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-domain-exclusion=denormals:sin` 或 `/Qimf-domain-exclusion:denormals:sin`，或 `-fimf-domain-exclusion=extremes:sqrtf` 或 `/Qimf-domain-exclusion:extremes:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

<!-- ==== PAGE 238 ==== -->
**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**示例**

考虑函数 `exp2f` 的以下单精度序列：

运算：
`y = exp2f(x)`

准确度：
1.014 ulp

指令数：
4（无修正为 2）

以下显示没有修正的 2 指令序列：

```
vcvtfxpntps2dq  zmm1 {k1}, zmm0, 0x50      // zmm1 <-- rndToInt(2^24 * x)
vexp223ps       zmm1 {k1}, zmm1            // zmm1 <-- exp2(x)
```

但是，上述 2 指令序列无法正确处理 NaN。要正确处理 NaN，必须在上述指令序列之后包含以下修正：

```
vpxord          zmm2, zmm2, zmm2             // zmm2 <-- 0
vfixupnanps     zmm1 {k1}, zmm0, zmm2 {aaaa} // zmm1 <-- QNaN(x) if x is NaN <F>
```

如果未包含 `vfixupnanps` 指令，则该序列正确处理除 NaN 值以外的任何参数。例如，以下选项生成 2 指令序列：

```
-fimf-domain-exclusion=2:exp2f      <- NaNs are excluded (2 corresponds to NaNs)
-fimf-domain-exclusion=6:exp2f      <- NaNs and infinities are excluded (4 corresponds to infinities; 2 + 4 = 6)
-fimf-domain-exclusion=7:exp2f      <- NaNs, infinities, and extremes are excluded (1 corresponds to extremes; 2 + 4 + 1 = 7)
-fimf-domain-exclusion=15:exp2f     <- NaNs, infinities, extremes, and denormals are excluded (8 corresponds to denormals; 2 + 4 + 1 + 8 = 15)
```

如果包含 `vfixupnanps` 指令，则该序列正确处理包括 NaN 值在内的任何参数。例如，以下选项生成 4 指令序列：

```
-fimf-domain-exclusion=1:exp2f      <- only extremes are excluded (1 corresponds to extremes)
-fimf-domain-exclusion=4:exp2f      <- only infinities are excluded (4 corresponds to infinities)
-fimf-domain-exclusion=8:exp2f      <- only denormals are excluded (8 corresponds to denormals)
-fimf-domain-exclusion=13:exp2f     <- only extremes, infinities and denormals are excluded (1 + 4 + 8 = 13)
```

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项

<!-- ==== PAGE 239 ==== -->
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-max-error, Qimf-max-error

定义数学库函数结果（包括除法和平方根）的最大允许相对误差。

**语法**

Linux 系统：
`-fimf-max-error=ulps[:funclist]`

Windows 系统：
`/Qimf-max-error:ulps[:funclist]`

**参数**

`ulps` 是一个正的浮点数，表示编译器应使用的最大允许相对误差。

数字格式为 `[digits] [.digits] [ { e | E }[sign]digits]`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-max-error=4.0:sin,sinf`（或 `/Qimf-max-error=4.0:sin,sinf`）来同时指定单精度和双精度正弦函数的最大允许相对误差。

您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-max-error=4.0:/` 或 `/Qimf-max-error:4.0:/`。

**默认**

`-fimf-precision=medium` 或 `/Qimf-precision:medium`

编译器在调用数学库函数时使用中等精度。请注意，其他选项可能会影响精度；详见下文。

**说明**

此选项以 ulps 衡量，定义数学库函数结果的最大允许相对误差。

此选项可能会影响运行时性能和结果的准确度。

<!-- ==== PAGE 240 ==== -->
如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-max-error=4.0:sin` 或 `/Qimf-max-error:4.0:sin`，或 `-fimf-max-error=4.0:sqrtf` 或 `/Qimf-max-error:4.0:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

您可以使用三个选项来表示最大相对误差。如下所示：

Linux

- `-fimf-precision`
- `-fimf-max-error`
- `-fimf-accuracy-bits`

Windows

- `/Qimf-precision`
- `/Qimf-max-error`
- `/Qimf-accuracy-bits`

如果指定了这些选项中的多个，则最大相对误差的默认值由命令行上最后指定的一个决定。

如果未指定上述任何选项，则最大相对误差的默认值由以下选项的设置决定：

- `-fp-model`（Linux）或 `/fp`（Windows）

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
<!-- ==== PAGE 241 ==== -->
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-precision, Qimf-precision

允许您指定编译器在确定使用哪些数学库函数时应使用的准确度（精度）级别。

**语法**

Linux 系统：
`-fimf-precision[=value[:funclist]]`

Windows 系统：
`/Qimf-precision[:value[:funclist]]`

**参数**

`value` 是表示所需准确度的以下值之一：

- `high`：等效于 max-error = 1.0。
- `medium`：等效于 max-error = 4；如果指定了该选项但省略了 `value`，这是默认设置。
- `low`：对于单精度函数，等效于 accuracy-bits = 11；对于双精度函数，等效于 accuracy-bits = 26。

Linux

在上述说明中，max-error 指选项 `-fimf-max-error`；accuracy-bits 指选项 `-fimf-accuracy-bits`。

Windows

在上述说明中，max-error 指选项 `/Qimf-max-error`（Windows*）；accuracy-bits 指选项 `/Qimf-accuracy-bits`。

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。

如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-precision=high:sin,sinf`（或 `/Qimf-precision:high:sin,sinf`）来同时指定单精度和双精度正弦函数的高精度。

<!-- ==== PAGE 242 ==== -->
您还可以指定符号 `/f` 表示单精度除法、符号 `/` 表示双精度除法、符号 `/l` 表示扩展精度除法、符号 `/q` 表示四精度除法。例如，您可以指定 `-fimf-precision=low:/` 或 `/Qimf-precision:low:/`，以及 `-fimf-precision=low:/f` 或 `/Qimf-precision:low:/f`。

**默认**

medium

编译器在调用数学库函数时使用中等精度。请注意，其他选项可能会影响精度；详见下文。

**说明**

此选项允许您指定编译器在确定使用哪些数学库函数时应使用的准确度（精度）级别。

如果应用程序可以接受降低的准确度，则可以使用此选项来提高运行时性能；或者可以使用它来提高编译器选定的数学库函数的准确度。

一般来说，使用较低的精度可以提高运行时性能，而使用较高的精度可能会降低运行时性能。

如果您需要为特定精度的数学函数定义准确度，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sinf`，如 `-fimf-precision=low:sin` 或 `/Qimf-precision:low:sin`，或 `-fimf-precision=high:sqrtf` 或 `/Qimf-precision:high:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

您可以使用三个选项来表示最大相对误差。如下所示：

Linux

- `-fimf-precision`
- `-fimf-max-error`
- `-fimf-accuracy-bits`

Windows

- `/Qimf-precision`
- `/Qimf-max-error`
- `/Qimf-accuracy-bits`

如果指定了这些选项中的多个，则最大相对误差的默认值由命令行上最后指定的一个决定。

如果未指定上述任何选项，则最大相对误差的默认值由以下选项的设置决定：

- `-fp-model`（Linux）或 `/fp`（Windows）

**注意：** 库 LIBM（数学库）和 SVML（短向量数学库）中的许多例程在 Intel® 微处理器上的优化程度高于在非 Intel 微处理器上。

<!-- ==== PAGE 243 ==== -->
**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-arch-consistency`、`Qimf-arch-consistency` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fp-model`、`fp` 编译器选项
- `fimf-use-svml_Qimf-use-svml` 编译器选项

### fimf-use-svml, Qimf-use-svml

指示编译器使用短向量数学库（SVML，Short Vector Math Library）而非 Intel® oneAPI DPC++/C++ Compiler 数学库（LIBM）来实现数学库函数。

**语法**

Linux 系统：
`-fimf-use-svml=value[:funclist]`

Windows 系统：
`/Qimf-use-svml:value[:funclist]`

**参数**

`funclist` 是要应用该属性的一个或多个数学库函数的可选列表。如果指定多个函数，必须用逗号分隔。

精度特定的变体（如 `sin` 和 `sinf`）被视为不同函数，因此您需要使用 `-fimf-use-svmlt=true:sin,sinf`（或 `/Qimf-use-svml:true:sin,sinf`）来指定单精度和双精度正弦函数都应使用 SVML。

<!-- ==== PAGE 244 ==== -->
**默认**

false

数学库函数使用 Intel® oneAPI DPC++/C++ Compiler 数学库实现，尽管其他编译器选项可能赋予编译器使用 LIBM 或 SVML 实现数学库函数的灵活性。

**说明**

此选项指示编译器使用短向量数学库（SVML）实现数学库函数。

Linux

当您指定选项 `-fimf-use-svml=true` 时，所选择的特定 SVML 变体受其他编译器选项（如 `-fimf-precision` 和 `-fp-model`）的影响。

Windows

当您指定选项 `/Qimf-use-svml:true` 时，所选择的特定 SVML 变体受其他编译器选项（如 `/Qimf-precision` 和 `/fp`）的影响。

此选项对在 LIBM 中实现但不在 SVML 中实现的数学库函数没有影响。

在选项 `-fp-model`（Linux）或 `/fp`（Windows）的值安全（value-safe）设置（如 precise）下，此选项会导致数学库函数的准确度略有下降，因为即使高精度的 SVML 函数也不如 LIBM 中的对应函数精确。此外，SVML 函数可能无法准确地引发浮点异常，不维护 errno，并且设计为仅在舍入到最接近偶数（round-to-nearest-even）舍入模式下正确工作。

在 `-fp-model`（Linux）或 `/fp`（Windows）的值安全设置下使用 `-fimf-use-svml=true` 或 `/Qimf-use-svml:true` 的好处是，它可以通过使编译器高效地向量化包含数学库函数调用的循环来显著提高性能。

如果您需要对特定精度的特定数学函数使用 SVML，请指定所需精度的函数名称。例如，如果需要双精度，可以指定 `:sin`；如果需要单精度，可以指定 `:sqrtf`，如 `-fimf-use-svml=true:sin` 或 `/Qimf-use-svml:true:sin`，或 `-fimf-use-svml =false:sqrtf` 或 `/Qimf-use-svml:false:sqrtf`。

如果不指定任何函数名称，则该设置适用于所有函数（以及所有精度）。但是，一旦您指定了单个函数名称，该设置仅适用于对应精度的函数。因此，例如 `sinf` 仅适用于单精度正弦函数，`sin` 仅适用于双精度正弦函数，`sinl` 仅适用于扩展精度正弦函数，依此类推。

**注意：** 由于 SVML 函数可能引发意外的浮点异常，请谨慎使用在浮点异常上启用捕获（trapping）的功能。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

<!-- ==== PAGE 245 ==== -->
**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `fp-model`、`fp` 编译器选项

### fma, Qfma

确定如果目标处理器上存在融合乘加（FMA）指令，编译器是否生成此类指令。

**语法**

Linux 系统：
`-fma`
`-no-fma`

Windows 系统：
`/Qfma`
`/Qfma-`

**参数**

无

**默认**

`-fma` 或 `/Qfma`

如果目标处理器上存在相关指令，编译器会生成融合乘加（FMA）指令。

但是，如果您指定 `-fp-model strict`（Linux*）或 `/fp:strict`（Windows*），但未显式指定 `-fma` 或 `/Qfma`，则默认值为 `-no-fma` 或 `/Qfma-`。

**说明**

此选项确定如果目标处理器上存在融合乘加（FMA）指令，编译器是否生成此类指令。指定 `[Q]fma` 选项时，编译器可以生成 FMA 指令来组合乘法和加法运算。指定 `[Q]fma` 选项的否定形式时，编译器必须生成单独的乘法和加法指令，并进行中间舍入。

除非为选项 `[Q]x`、`-march`（Linux）或 `/arch`（Windows）指定了 CORE-AVX2 或更高设置，否则此选项无效。

**IDE 等效：** 无

**备选选项：** 无

<!-- ==== PAGE 246 ==== -->
**另请参阅**

- `fp-model`、`fp` 编译器选项
- `x`、`Qx` 编译器选项
- `ax`、`Qax` 编译器选项
- `march` 编译器选项
- `arch` 编译器选项

### fp-model, fp

控制浮点计算的语义。

**语法**

Linux 系统：
`-fp-model=keyword`

Windows 系统：
`/fp:keyword`

**参数**

`keyword` 指定要使用的语义。可能的值有：

- `precise`：禁用对浮点数据不是值安全（value-safe）的优化。
- `fast[=1|2]`：启用对浮点数据更激进的优化。如果指定 `fast` 而不带数字，则等效于 `fast=1`。
- `consistent`：禁用对浮点数据不是值安全的优化，禁用收缩（contraction，FMA），并选择在同一架构的不同微架构实现上产生一致结果的数学库函数。
- `strict`：启用 `precise`，禁用收缩（contraction），并启用 `pragma stdc fenv_access`。

**默认**

`-fp-model=fast` 或 `/fp:fast`

编译器对浮点计算使用更激进的优化。

**说明**

此选项控制浮点计算的语义。

浮点（FP）环境是一组控制 FP 机器指令行为并指示当前 FP 状态的寄存器。浮点环境可能包括舍入模式（rounding-mode）控制、异常掩码、清零（flush-to-zero）控制、异常状态标志以及其他与浮点相关的功能。

<!-- ==== PAGE 247 ==== -->
| 选项 | 说明 |
| --- | --- |
| `-fp-model=precise` 或 `/fp:precise` | 指示编译器在实现浮点计算时严格遵守值安全优化。它禁用可能改变浮点计算结果的优化，这是严格符合 ANSI 一致性所必需的。这些语义确保串行代码（包括编译器向量化或自动并行化的代码）浮点计算的可重现性，但可能会降低性能。它们不能确保其他并行代码的值安全性或逐次运行的可重现性。对于固定数量的线程，可以通过 `KMP_DETERMINISTIC_REDUCTION` 环境变量获得 OpenMP* 代码中浮点归约的逐次运行可重现性。有关此环境变量的更多信息，请参阅主题「支持的環境变量」（Supported Environment Variables）。编译器假定默认的浮点环境；您不允许修改它。 |
| `-fp-model=fast[=1|2]` 或 `/fp:fast[=1|2]` | 指示编译器在实现浮点计算时使用更激进的优化。这些优化提高了速度，但可能会影响浮点计算的准确度或可重现性。指定 `fast` 与指定 `fast=1` 相同。设置 `fast=1`（默认值）会识别并支持 NaN 和无穷大值。设置 `fast=2` 则不会；不会使用或产生 NaN 或无穷大值。 |
| `-fp-model=consistent` 或 `/fp:consistent` | 禁用对浮点数据不是值安全的优化，禁用收缩（FMA），并选择在同一架构的不同微架构实现上产生一致结果的数学库函数。有关更多信息，请参阅题为「使用 Intel® 编译器实现浮点结果的一致性」（Consistency of Floating-Point Results using the Intel® Compiler）的文章。 |
| `-fp-model=strict` 或 `/fp:strict` | 指示编译器在实现浮点计算时严格遵守值安全优化，并启用浮点异常语义。这是最严格的浮点模型。编译器不假定默认的浮点环境；您允许修改它。 |

<!-- ==== PAGE 248 ==== -->
如果未指定以下任何选项，`-fp-model` 和 `/fp` 选项决定数学库函数结果（max-error）的最大允许相对误差设置：

- `-fimf-accuracy-bits`（Linux*）或 `/Qimf-accuracy-bits`（Windows*）
- `-fimf-max-error`（Linux）或 `/Qimf-max-error`（Windows）
- `-fimf-precision`（Linux）或 `/Qimf-precision`（Windows）

选项 `-fp-model=fast`（以及 `/fp:fast`）设置选项 `-fimf-precision=medium`（`/Qimf-precision:medium`），而选项 `-fp-model=precise`（以及 `/fp:precise`）则隐含 `-fimf-precision=high`（`/Qimf-precision:high`）。

**注意：** 在 Microsoft* Visual Studio 中，当您创建 Microsoft* Visual C++ 项目时，默认设置选项 `/fp:precise`。它通过禁用某些可能降低性能的优化来设置浮点模型，以提高浮点运算的一致性。要将选项恢复为常规默认值 `/fp:fast`，请将 IDE 项目属性「浮点模型」（Floating Point Model）更改为 Fast。

**IDE 等效：**

Visual Studio
Visual Studio: Code Generation>Floating Point Model
Code Generation>Enable Floating Point Exceptions
Code Generation> Floating Point Expression Evaluation

Eclipse
Eclipse: Floating Point > Floating Point Model

**备选选项：** 无

**另请参阅**

- `O` 编译器选项（特指 `O0`）
- `Od` 编译器选项
- `fimf-absolute-error`、`Qimf-absolute-error` 编译器选项
- `fimf-accuracy-bits`、`Qimf-accuracy-bits` 编译器选项
- `fimf-max-error`、`Qimf-max-error` 编译器选项
- `fimf-precision`、`Qimf-precision` 编译器选项
- `fimf-domain-exclusion`、`Qimf-domain-exclusion` 编译器选项
- 支持的環境变量（Supported Environment Variables）
- 题为「使用 Intel® 编译器实现浮点结果的一致性」（Consistency of Floating-Point Results using the Intel® Compiler）的文章

<!-- ==== PAGE 249 ==== -->
### fp-speculation, Qfp-speculation

指示编译器在浮点运算上以何种模式进行推测（speculate）。

**语法**

Linux 系统：
`-fp-speculation=mode`

Windows 系统：
`/Qfp-speculation:mode`

**参数**

`mode` 是浮点运算的模式。可能的值有：

- `fast`：指示编译器对浮点运算进行推测。
- `safe`：如果推测可能导致浮点异常，则指示编译器禁用推测。
- `strict`：指示编译器禁用对浮点运算的推测。

**默认**

`-fp-speculation=fast` 或 `/Qfp-speculation:fast`

编译器对浮点运算进行推测。这也是启用优化时的行为。

但是，如果您指定不优化（`-O0`），默认值将更改为 `-fp-speculation=safe`（Linux）和 `/Qfp-speculation:safe`（Windows）。

**说明**

此选项指示编译器在浮点运算上以何种模式进行推测。

禁用推测可能会阻止某些包含条件语句的循环被向量化。

**IDE 等效：**

Visual Studio
Visual Studio: Optimization > Floating-Point Speculation

Eclipse
Eclipse: Floating Point > Floating-Point Speculation

**备选选项：** 无

### ftz, Qftz

将非规格化（denormal）结果清零。

<!-- ==== PAGE 250 ==== -->
**语法**

Linux 系统：
`-ftz`
`-no-ftz`

Windows 系统：
`/Qftz`
`/Qftz-`

**参数**

无

**默认**

`-ftz` 或 `/Qftz`

非规格化结果被清零。

除 `O0` 外的每个优化选项 O 级别都会设置 `[Q]ftz`。

**说明**

此选项在应用程序处于渐进下溢（gradual underflow）模式时，将非规格化结果清零。如果非规格化值对应用程序的行为不关键，它可能会提高性能。

`[Q]ftz` 选项在编译时优化期间无效。

`[Q]ftz` 选项设置或重置 FTZ 和 DAZ 硬件标志。如果 FTZ 为 ON，浮点计算产生的非规格化结果将被设置为值零。如果 FTZ 为 OFF，非规格化结果保持不变。如果 DAZ 为 ON，用作浮点指令输入的非规格化值将被视为零。如果 DAZ 为 OFF，非规格化指令输入保持不变。使用 Intel® 64 架构的系统同时具有 FTZ 和 DAZ。

如果您指定选项 `-no-ftz`（Linux）或选项 `/Qftz-`（Windows），则会阻止编译器插入任何可能设置 FTZ 或 DAZ 的代码。

`[Q]ftz` 选项仅在编译主程序时生效。它为进程设置 FTZ/DAZ 模式。初始线程以及该进程随后创建的任何线程将在 FTZ/DAZ 模式下运行。

如果此选项对您程序的数值行为产生不良结果，您可以在命令行中指定 `-no-ftz` 或 `/Qftz-` 关闭 FTZ/DAZ 模式，同时仍然受益于 `O3` 优化。

**注意：** 选项 `[Q]ftz` 是一个性能选项。设置此选项并不保证程序中的所有非规格化数都被清零。该选项仅导致运行时生成的非规格化数被清零。

**IDE 等效：**

Windows
Visual Studio: Optimization > Flush Denormal Results to Zero

<!-- ==== PAGE 251 ==== -->
Linux
Eclipse: Floating-Point > Flush Denormal Results to Zero

**备选选项：** 无

**另请参阅**

- `x`、`Qx` 编译器选项
- 设置 FTZ 和 DAZ 标志（Set the FTZ and DAZ Flags）

### pc, Qpc

启用对浮点有效数字（significand）精度的控制。

**语法**

Linux 系统：
`-pcn`

Windows 系统：
`/Qpcn`

**参数**

`n` 是浮点有效数字精度。可能的值有：

- `32`：将有效数字舍入到 24 位（单精度）。
- `64`：将有效数字舍入到 53 位（双精度）。
- `80`：将有效数字舍入到 64 位（扩展精度）。

**默认**

`-pc80` 或 `/Qpc64`

在 Linux* 系统上，浮点有效数字被舍入到 64 位。

在 Windows* 系统上，浮点有效数字被舍入到 53 位。

**说明**

此选项启用对浮点有效数字精度的控制。

某些浮点算法对有效数字（即浮点值的分数部分）的精度很敏感。例如，像除法和求平方根这样的迭代运算，如果使用此选项降低精度，可以运行得更快。

请注意，更改默认精度控制或舍入模式（例如，通过使用 `[Q]pc32` 选项或由用户干预）可能会影响某些数学函数返回的结果。

**IDE 等效：** 无

**备选选项：** 无

<!-- ==== PAGE 252 ==== -->
## 内联选项（Inlining Options）

本节包含与内联（inlining）相关的编译器选项说明。选项按字母顺序排列。

### fgnu89-inline

指示编译器在 C99 模式下对内联函数使用 C89 语义。

**语法**

Linux 系统：
`-fgnu89-inline`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

**说明**

此选项指示编译器在 C99 模式下对内联函数使用 C89 语义。

**IDE 等效：** 无

**备选选项：** 无

### finline

指示编译器内联使用 `__inline` 声明的函数，并执行 C++ 内联。

**语法**

Linux 系统：
`-finline`
`-fno-inline`

Windows 系统：
无

**参数**

无

<!-- ==== PAGE 253 ==== -->
**默认**

`-fno-inline`

编译器不内联使用 `__inline` 声明的函数。

**说明**

此选项指示编译器内联使用 `__inline` 声明的函数，并执行 C++ 内联。

**IDE 等效：** 无

**备选选项：** 无

### finline-functions

为单文件编译启用函数内联。

**语法**

Linux 系统：
`-finline-functions`
`-fno-inline-functions`

Windows 系统：
无

**参数**

无

**默认**

`-finline-functions`

会发生过程间优化（interprocedural optimizations）。但是，如果您指定 `-O0`，默认值为 OFF（关闭）。

**说明**

此选项为单文件编译启用函数内联。

它使编译器能够对当前源文件内定义的函数的调用执行内联函数展开。

编译器应用启发式方法（heuristic）来执行函数展开。

**IDE 等效：** 无

**备选选项：** 无

### inline-forceinline, Qinline-forceinline

指示编译器将内联例程视为 forceinline。

<!-- ==== PAGE 254 ==== -->
**语法**

Linux 系统：
`-inline-forceinline`

Windows 系统：
`/Qinline-forceinline`

**默认**

OFF（关闭）

编译器对内联例程展开使用默认启发式方法。

**说明**

此选项指示编译器将内联例程视为 forceinline。它强制内联建议内联的函数。

**警告：** 当您使用此选项将 `inline` 的含义更改为 "forceinline" 时，编译器将激进地内联这些函数，因此它可能会耗尽内存并以 "out of memory"（内存不足）消息终止。

**IDE 等效：** 无

**备选选项：** 无

## 输出、调试和预编译头文件选项（Output, Debug, and Precompiled Header Options）

本节包含与输出、调试或预编译头文件（PCH，precompiled headers）相关的编译器选项说明。选项按字母顺序排列。

### c

使编译器仅生成目标文件（object file）而不进行链接。

**语法**

Linux 系统：
`-c`

Windows 系统：
`/c`

**参数**

无

**默认**

OFF（关闭）

会执行链接。

<!-- ==== PAGE 255 ==== -->
**说明**

此选项使编译器仅生成目标文件而不进行链接。生成目标文件后编译停止。

编译器为每个 C 或 C++ 源文件或预处理源文件生成一个目标文件。它还会获取汇编文件并调用汇编器来生成目标文件。

**IDE 等效：** 无

**备选选项：** 无

### debug (Linux*)

启用或禁用调试信息的生成。

**语法**

Linux 系统：
`-debug[=keyword]`

Windows 系统：
无

**参数**

`keyword` 是要生成的调试信息的类型。可能的值有：

- `none`：禁用调试信息的生成。
- `full` 或 `all`：生成完整的调试信息。与指定不带关键字的 `-debug` 相同。
- `minimal`：生成用于调试的行号信息。
- `[no]emit-column`：确定编译器是否生成用于调试的列号信息。
- `extended`：生成完整的调试信息，并同时设置关键字值 `semantic-stepping` 和 `variable-locations`。
- `[no]parallel`：确定编译器是否生成并行调试代码插桩（instrumentations），这些插桩对线程数据共享和可重入调用检测很有用。此关键字只能在 Linux 系统上指定。

有关这些关键字的非默认设置的信息，请参阅「说明」部分。

**默认**

`-debug none`

不生成调试信息。

**说明**

此选项启用或禁用调试信息的生成。

<!-- ==== PAGE 256 ==== -->
默认情况下，启用调试会禁用优化。要同时启用调试和优化，请将 `-debug` 选项与其中一个优化级别选项（`-O3`、`-O2` 或 `-O3`）一起使用。

关键字 `inline-debug-info`、`variable-locations` 和 `extended` 可以相互组合使用。如果组合使用冲突的关键字，命令行上最后指定的一个具有优先权。

| 选项 | 说明 |
| --- | --- |
| `-debug none` | 禁用调试信息的生成。 |
| `-debug full` 或 `-debug all` | 生成完整的调试信息。与指定不带关键字的 `-debug` 相同。 |
| `-debug minimal` | 生成用于调试的行号信息。 |
| `-debug emit-column` | 生成用于调试的列号信息。 |
| `-debug extended` | 设置关键字 `variable-locations`。它还指示编译器在行信息中包含列号。生成完整的调试信息。这是比 `-debug full` 或 `-debug all` 更强大的设置。 |
| `-debug parallel` | 生成线程数据共享和可重入调用检测所需的并行调试代码插桩。对于共享数据和可重入性检测，必须设置选项 `-qopenmp`。 |

在 Linux* 系统上，调试器从可执行文件映像中读取调试信息。因此，信息被写入目标文件，然后由链接器添加到可执行文件中。

**IDE 等效：**

Windows
Visual Studio: None

Linux
Eclipse: Advanced Debugging > Enable Parallel Debug Checks (-debug parallel)
Debug > Enable Expanded Line Number Information (-debug expr-source-pos)

**备选选项：**

对于 `-debug full`、`-debug all` 或 `-debug`：

Linux: `-g`
Windows: `/debug:full`、`/debug:all` 或 `/debug`

**另请参阅**

- `debug`（Windows*）编译器选项
- `qopenmp`、`Qopenmp` 编译器选项

### debug (Windows*)

启用或禁用调试信息的生成。

<!-- ==== PAGE 257 ==== -->
**语法**

Linux 系统：
无

Windows 系统：
`/debug[:keyword]`

**参数**

`keyword` 是要生成的调试信息的类型。可能的值有：

- `none`：禁用调试信息的生成。
- `full` 或 `all`：生成完整的调试信息。
- `minimal`：生成用于调试的行号信息。
- `partial`：已弃用（Deprecated）。生成链接所需的全局符号表信息。
- `[no]expr-source-pos`：确定编译器是否在表达式粒度级别生成源位置信息。
- `[no]inline-debug-info`：确定编译器是否为内联代码生成增强的调试信息。

有关这些关键字的非默认设置的信息，请参阅「说明」部分。

**默认**

`/debug:none`

这是命令行和 IDE 中 release（发布）配置的默认设置。

`/debug:all`

这是 IDE 中 debug（调试）配置的默认设置。

**说明**

此选项启用或禁用调试信息的生成。它被传递给链接器。

默认情况下，启用调试会禁用优化。要同时启用调试和优化，请将 `/debug` 选项与其中一个优化级别选项（`/O3`、`/O2` 或 `/O3`）一起使用。

如果组合使用冲突的关键字，命令行上最后指定的一个具有优先权。

| 选项 | 说明 |
| --- | --- |
| `/debug:none` | 禁用调试信息的生成。 |
| `/debug:full` 或 `/debug:all` | 生成完整的调试信息。它生成对未优化代码进行完整符号化调试所需的符号表信息，以及链接所需的全局符号信息。与指定不带关键字的 `/debug` 相同。 |
| `/debug:minimal` | 生成用于调试的行号信息。 |
| `/debug:partial` | 生成链接所需的全局符号表信息，但不生成调试所需的局部符号表信息。此选项已弃用（deprecated），在 IDE 中不可用。 |

<!-- ==== PAGE 258 ==== -->
| 选项 | 说明 |
| --- | --- |
| `/debug:expr-source-pos` | 在语句粒度级别生成源位置信息。 |
| `/debug:inline-debug-info` | 为内联代码生成增强的调试信息。在内联函数上，（默认情况下）符号与调用方相关联。此选项使内联函数的符号与所调用函数的源代码相关联。 |

**IDE 等效：**

Windows
Visual Studio: Debugging > Enable Expanded Line Number Information (/debug:expr-source-pos)

Linux
Eclipse: None

**备选选项：**

对于 `/debug:all` 或 `/debug`：

Linux: None
Windows: `/Zi`

**另请参阅**

- `debug`（Linux*）编译器选项

### Fa

指定应生成汇编列表文件（assembly listing file）。

**语法**

Linux 系统：
无

Windows 系统：
`/Fa[filename|dir]`

**参数**

`filename` 是汇编列表文件的名称。

`dir` 是文件应放置的目录。它可以包含 `filename`。

**默认**

OFF（关闭）

不生成汇编列表文件。

**说明**

此选项指定应生成汇编列表文件（可选地命名为 `filename`）。

<!-- ==== PAGE 259 ==== -->
**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Output Files > ASM List Location

Linux
Eclipse: Output > Generate Assembler Source and Binary Files

**备选选项：**

Linux: `-S`
Windows: `/S`

### fasm-blocks

启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

**语法**

Linux 系统：
`-fasm-blocks`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

编译器允许 GNU*-风格的内联汇编格式。

**说明**

此选项启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

它允许 Microsoft* MASM 风格的内联汇编块，而非 GNU*-风格的内联汇编块。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：**

- `-use-msasm`

<!-- ==== PAGE 260 ==== -->
### Fe

指定构建的程序或动态链接库（dynamic-link library）的名称。

**语法**

Linux 系统：
无

Windows 系统：
`/Fe[[:]filename|dir]`

**参数**

`filename` 是构建的程序或动态链接库的名称。

`dir` 是构建的程序或动态链接库应放置的目录。它可以包含 `file`。

**默认**

OFF（关闭）

文件名称是命令行上第一个带有 .exe 文件扩展名的源文件的名称，因此 `file.f` 变为 `file.exe`。

**说明**

此选项指定构建的程序（.EXE）或动态链接库（.DLL）的名称。

您可以使用此选项为可执行文件指定备用名称。这在编译和链接一组输入文件时特别有用。您可以使用该选项为生成的文件指定一个不同于命令行上第一个输入文件（源文件或目标文件）的名称。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：**

Linux: `-o`
Windows: None

**示例**

在以下示例中，该命令编译并链接三个文件（一个目标文件和两个 C++ 源文件），生成名为 outfile.exe 的可执行文件。

```
prompt> icx /Feoutfile.exe file1.obj file2.cpp file3.cpp
```

未使用 `/Fe` 选项时，此命令生成名为 file1.exe 的可执行文件。

**另请参阅**

- `o` 编译器选项

<!-- ==== PAGE 261 ==== -->
### Fo

指定目标文件的名称。

**语法**

Linux 系统：
请参阅选项 `o`。

Windows 系统：
`/Fo[[:]filename|dir]`

**参数**

`filename` 是目标文件的名称。

`dir` 是目标文件应放置的目录。它可以包含 `filename`。

**默认**

OFF（关闭）

目标文件与第一个源文件同名，文件扩展名为 .obj。

**说明**

此选项指定目标文件的名称。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Output Files > Object File Name

**备选选项：** 无

**另请参阅**

- `o` 编译器选项

### Fp

允许您为预编译头文件（precompiled header file）指定备用路径或文件名。

**语法**

Linux 系统：
无

Windows 系统：
`/Fp{filename|dir}`

<!-- ==== PAGE 262 ==== -->
**参数**

`filename` 是预编译头文件的名称。

`dir` 是预编译头文件应放置的目录。它可以包含 `filename`。

**默认**

OFF（关闭）

除非您指示编译器创建或使用预编译头文件，否则编译器不会创建或使用它们。

**说明**

此选项允许您为预编译头文件指定备用路径或文件名。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Precompiled Headers > Precompiled Header Output File

Linux
Eclipse: None

**备选选项：** 无

### fsystem-debug

启用或禁用系统头文件中声明的调试信息的生成。

**语法**

Linux 系统：
`-fsystem-debug`
`-fno-system-debug`

Windows 系统：
`-fsystem-debug`
`-fno-system-debug`

**参数**

无

**默认**

`-fsystem-debug`

为系统头文件中的声明生成调试信息。

<!-- ==== PAGE 263 ==== -->
**说明**

此选项启用或禁用系统头文件中声明的调试信息的生成。

指定选项 `-fno-system-debug` 可禁用系统头文件中声明的调试信息的生成。此选项可用于减少由 Linux 调试选项 `-g` 或 MSVC 调试选项（如 `/Z7`）生成的调试信息量。

**备选选项：** 无

**示例**

以下显示了如何指定此选项的示例：

```
icpx -fsycl -fsystem-debug test.cpp
icpx -fsycl -g -fno-system-debug test.cpp
```

### fverbose-asm

生成带有编译器注释的汇编列表，包括选项和版本信息。

**语法**

Linux 系统：
`-fverbose-asm`
`-fno-verbose-asm`

Windows 系统：
无

**参数**

无

**默认**

`-fno-verbose-asm`

如果生成了汇编列表文件，其中不出现源代码注释。

**说明**

此选项生成带有编译器注释的汇编列表文件，包括选项和版本信息。

要使用此选项，您还必须指定 `-S`，它会设置 `-fverbose-asm`。

如果您在指定 `-S` 时不想要此默认行为，请指定 `-fno-verbose-asm`。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

<!-- ==== PAGE 264 ==== -->
**备选选项：** 无

**另请参阅**

- `S` 编译器选项

### g

指示编译器在目标文件中生成一定级别的调试信息。

**语法**

Linux 系统：
`-g[n]`

Windows 系统：
请参阅选项 `Zi`、`Z7`、`ZI`。

**参数**

`n` 是要生成的调试信息的级别。可能的值有：

- `0`：禁用符号化调试信息的生成。
- `1`：生成执行堆栈跟踪（stack trace）所需的最少调试信息。
- `2`：生成完整的调试信息。与指定不带 `n` 的 `-g` 相同。
- `3`：生成可能对某些工具有用的额外信息。

**默认**

`-g` 或 `-g2`

编译器生成完整的调试信息。

**说明**

选项 `-g` 指示编译器在目标文件中生成符号化调试信息，这会增加目标文件的大小。

编译器不支持在可汇编文件中生成调试信息。如果您指定此选项，生成的目标文件将包含调试信息，但可汇编文件不会包含。

此选项关闭选项 `-O2`，并使 `-O0` 成为默认值，除非在同一个命令行中显式指定了选项 `-O2`（或更高）。

指定 `-g` 或 `-O0` 选项会设置 `-fno-omit-frame-pointer` 选项。

Linux

对于 C++，如果您使用优化（选项 `-O2` 或更高）编译，并且使用选项 `-g` 启用了调试，则默认启用 `-debug inline-debug-info` 选项。

<!-- ==== PAGE 265 ==== -->
**注意：** 指定选项 `-g` 时，调试信息以 DWARF Version 4 格式生成。某些分析工具的旧版本可能要求使用 `-gdwarf-2` 选项构建应用程序，以确保正确运行。

**IDE 等效：**

Visual Studio
Visual Studio: None

Eclipse
Eclipse: General > Include Debug Information

**备选选项：**

Linux: None
Windows: `/Zi`、`/Z7`、`/ZI`

**另请参阅**

- `gdwarf` 编译器选项
- `Zi`、`Z7`、`ZI` 编译器选项
- `debug`（Linux*）编译器选项

### gdwarf

允许您在生成调试信息时指定 DWARF Version 格式。

**语法**

Linux 系统：
`-gdwarf-n`

Windows 系统：
无

**参数**

`n` 是表示要使用的 DWARF Version 格式的值。可能的值有：

- `2`：使用 DWARF Version 2 格式生成调试信息。
- `3`：使用 DWARF Version 3 格式生成调试信息。
- `4`：使用 DWARF Version 4 格式生成调试信息。
- `5`：使用 DWARF Version 5 格式生成调试信息。

<!-- ==== PAGE 266 ==== -->
**默认**

OFF（关闭）

不生成调试信息。但是，如果指定了编译器选项 `-g`，调试信息将以 DWARF Version 4 格式生成。

**说明**

此选项允许您在生成调试信息时指定 DWARF Version 格式。

请注意，某些分析工具的旧版本可能要求使用 `-gdwarf-2` 选项构建应用程序，以确保正确运行。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `g` 编译器选项

### grecord-gcc-switches

使调用编译器时使用的命令行选项被追加到 DWARF 调试信息中的 DW_AT_producer 属性。

**语法**

Linux 系统：
`-grecord-gcc-switches`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

调用编译器时使用的命令行选项不会被追加到 DWARF 调试信息中的 DW_AT_producer 属性。

**说明**

此选项使调用编译器时使用的命令行选项被追加到 DWARF 调试信息中的 DW_AT_producer 属性。

这些选项以空白分隔彼此以及与编译器版本连接。

**IDE 等效：** 无

<!-- ==== PAGE 267 ==== -->
**备选选项：** 无

### gsplit-dwarf

创建包含 DWARF 调试信息的单独目标文件。

**语法**

Linux 系统：
`-gsplit-dwarf`

Windows 系统：
`-gsplit-dwarf`

**参数**

无

**默认**

OFF（关闭）

不创建包含 DWARF 调试信息的单独目标文件。

**说明**

此选项创建包含 DWARF 调试信息的单独目标文件。它使调试信息在生成的目标（.o）文件和新 DWARF 目标（.dwo）文件之间拆分。

DWARF 目标文件不被链接器使用，因此这减少了链接器必须处理的调试信息量，并产生更小的可执行文件。

要使此选项正确运行，您必须使用 binutils-2.24 或更高版本。要调试生成的可执行文件，您必须使用 gdb-7.6.1 或更高版本。

**注意：** 如果您将拆分后的可执行文件与不支持拆分 DWARF 格式的工具一起使用，则其行为将如同 DWARF 调试信息不存在一样。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

### o

指定输出文件的名称。

<!-- ==== PAGE 268 ==== -->
**语法**

Linux 系统：
`-o filename`

Windows 系统：
请参阅选项 `Fo`。

**参数**

`filename` 是输出文件的名称。`filename` 前的空格是可选的。

**默认**

OFF（关闭）

编译器为输出文件使用默认文件名。

**说明**

此选项按如下方式指定输出文件的名称：

- 如果指定了 `-c`，则指定生成的目标文件的名称。
- 如果指定了 `-S`，则指定生成的汇编列表文件的名称。
- 如果指定了 `-P`，则指定生成的预处理文件的名称。

否则，它指定可执行文件的名称。

**IDE 等效：** 无

**备选选项：**

Linux: None
Windows: `/Fe`

**另请参阅**

- `Fo` 编译器选项
- `Fe` 编译器选项

### S

使编译器仅编译为汇编文件而不进行链接。

**语法**

Linux 系统：
`-S`

Windows 系统：
`/S`

**参数**

无

<!-- ==== PAGE 269 ==== -->
**默认**

OFF（关闭）

执行正常的编译和链接。

**说明**

此选项使编译器仅编译为汇编文件而不进行链接。

在 Linux* 系统上，汇编文件名称具有 .s 后缀。在 Windows* 系统上，汇编文件名称具有 .asm 后缀。

**IDE 等效：**

Windows
Visual Studio: None

Linux
Eclipse: Output Files > Generate Assembler Source File

**备选选项：**

Linux: None
Windows: `/Fa`

**另请参阅**

- `Fa` 编译器选项

### use-msasm

启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

**语法**

Linux 系统：
`-use-msasm`

Windows 系统：
无

**参数**

无

**默认**

OFF（关闭）

编译器允许 GNU*-风格的内联汇编格式。

**说明**

此选项启用 C 或 C++ 文件中程序集代码块和整个函数的程序集代码的使用。

它允许 Microsoft* MASM 风格的内联汇编块，而非 GNU*-风格的内联汇编块。

**IDE 等效：** 无

<!-- ==== PAGE 270 ==== -->
**备选选项：**

- `-fasm-blocks`

### Y-

指示编译器忽略所有其他预编译头文件。

**语法**

Linux 系统：
无

Windows 系统：
`/Y-`

**参数**

无

**默认**

OFF（关闭）

当指定某些编译器选项时，编译器会识别预编译头文件。

**说明**

此选项指示编译器忽略所有其他预编译头文件。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：** 无

**备选选项：** 无

**另请参阅**

- `Yc` 编译器选项
- `Yu` 编译器选项

### Yc

指示编译器创建预编译头文件。

**语法**

Linux 系统：
无

Windows 系统：
`/Yc[filename]`

<!-- ==== PAGE 271 ==== -->
**参数**

`filename` 是 C/C++ 头文件的名称，该头文件通过 `#include` 预处理指令包含在源文件中。

**默认**

OFF（关闭）

除非您指示编译器创建或使用预编译头文件，否则编译器不会创建或使用它们。

**说明**

此选项指示编译器创建预编译头文件（PCH）。它仅支持单源文件编译。

指定 `filename` 时，编译器从 C/C++ 程序中包含到（并包括）指定 C/C++ 头文件的头文件创建预编译头文件。

如果您不指定 `filename`，编译器将编译所有代码，直到源文件末尾，或源文件中出现 `hdrstop` 的位置。生成文件的默认名称是源文件名加上 .pch 扩展名。

此选项不能与 `/Yu` 选项在同一编译中使用。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Precompiled Headers > Precompiled Header File

Linux
Eclipse: None

**备选选项：** 无

**示例**

如果使用了选项 `/Fp`，它将为 PCH 文件命名。考虑以下示例命令：

```
icx /c /Ycheader.h /Fpprecomp foo.cpp
icx /c /Yc /Fpprecomp foo.cpp
```

PCH 文件的名称是 precomp.pch。

如果指定了头文件名称，文件名基于头文件名称。例如：

```
icx /c /Ycheader.h foo.cpp
```

PCH 文件的名称是 header.pch。

如果未指定头文件名称，文件名基于源文件名称。例如：

```
icx /c /Yc foo.cpp
```

PCH 文件的名称是 foo.pch。

<!-- ==== PAGE 272 ==== -->
**另请参阅**

- `Yu` 编译器选项
- `Fp` 编译器选项

### Yu

指示编译器使用预编译头文件。

**语法**

Linux 系统：
无

Windows 系统：
`/Yu[filename]`

**参数**

`filename` 是 C/C++ 头文件的名称，该头文件通过 `#include` 预处理指令包含在源文件中。

**默认**

OFF（关闭）

除非指示编译器使用预编译头文件，否则编译器不会使用它们。

**说明**

此选项指示编译器使用预编译头文件（PCH）。

当所有源文件使用相同的 .pch 文件时，它支持多个源文件。

编译器将头文件之前的所有代码视为已预编译。它跳转到与头文件关联的 `#include` 指令之后，使用 PCH 文件中包含的代码，然后编译 `filename` 之后的所有代码。

如果您不指定 `filename`，编译器将使用名称基于源文件名的 PCH。如果您指定选项 `/Fp`，它将使用该选项指定的 PCH。

指定此选项时，编译器忽略指定文件的 `#include` 语句之前的所有文本，包括声明。

此选项不能与 `/Yc` 选项在同一编译中使用。

**注意：** 此选项仅适用于主机编译。启用设备卸载（offload）后，它不会影响设备专用编译。

**IDE 等效：**

Windows
Visual Studio: Precompiled Headers > Precompiled Header

Linux
Eclipse: None

