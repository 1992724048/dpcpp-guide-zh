<!-- ==== PAGE 799 ==== -->

配置文件引导优化（Profile-Guided Optimization）

```cpp
sycl::sub_group sg = it.get_sub_group();
float x = ...;
float n = ...;
// Invoke SIMD function:
// `x` values from each work-item are grouped into a simd<float, N>.
// `n` is passed as a uniform scalar.
// The vector result simd<float, N> is split into N scalar elements,
// then assigned to each `y` of each corresponding N work-items.
float y = seoe::invoke_simd(sg, esimd_scale, x, seoe::uniform(n));
});
```
目前，编译带有 invoke_simd 调用的程序需要一些额外的编译选项。此外，运行此类程序可能需要对 GPU 驱动程序设置附加参数：

```sh
# compile: pass -fsycl-allow-func-ptr because by default the function pointers
# are not allowed in SYCL/ESIMD programs;
# also pass -fno-sycl-device-code-split-esimd to keep invoke_simd() caller
# and callee in the same module.
clang++ -fsycl -fno-sycl-device-code-split-esimd -Xclang -fsycl-allow-func-ptr -o invoke_simd
# run the program:
IGC_VCSaveStackCallLinkage=1 IGC_VCDirectCallsOnly=1 ./invoke_simd
```

## 限制

本节列出了使用 ESIMD 扩展时的主要限制。

注意：编译器不会强制实施某些扩展，这可能导致未定义的程序行为。

- ESIMD 不支持的功能：
  - C 和 C++ 标准库支持。
  - 设备库扩展。
  - 主机设备（host device）。
- 不支持的标准 SYCL API：
  - 2D 和 3D 访问器（accessor）。
  - 常量访问器。
  - `sycl::accessor::get_pointer()` 和 `sycl::accessor::operator[]` 仅在指定 `-fsycl-esimd-force-stateless-mem` 时才受支持。否则，通过访问器进行的所有内存访问都通过显式 API 完成，例如：`sycl::ext::intel::esimd::block_store(acc, offset)`
  - 指定了偏移量和/或访问范围的访问器。
  - `sycl::sampler` 和 `sycl::stream` 类。
- 其他限制：
  - 仅支持 Intel GPU 设备。
  - 常规 SYCL 与 ESIMD 内核（kernel）之间的互操作性仅支持单向。常规 SYCL 内核可以调用 ESIMD 函数，反之则不行。

# 插桩式配置文件引导优化（IPGO）

本节介绍传统的插桩式配置文件引导优化（Instrumented Profile-Guided Optimization，IPGO）。使用此方法时，配置文件收集通过软件完成，且步骤在所有平台上基本相同。

<!-- ==== PAGE 800 ==== -->

插桩具有显著的开销，这可能限制可执行配置文件收集的场景。

当配置文件收集开销成为问题，或需要基于性能监控单元（Performance Monitoring Unit，PMU）的反馈时，硬件配置文件引导优化（HWPGO）可能是更好的替代方案。

有关更多详细信息以及其他软件反馈机制，请参阅 LLVM 项目的 Clang 编译器用户手册。

## 用法

1. 使用优化选项加上 `-fprofile-generate=app.profraw` 进行编译。

   此选项会生成跟踪可执行文件执行配置文件的附加代码。这种插桩预计会显著降低执行速度：

   ```sh
   icx -xCORE-AVX512 -Ofast -fprofile-generate=app.profraw app.c -o app
   ```

   对链接器没有特定要求：在 Linux 上，如果直接调用链接器，则必须将 `libclang_rt.profile.a` 库作为输入文件添加，并指定 `-u__llvm_profile_runtime` 作为命令行标志：

   ```sh
   ./app
   ```

2. 通过执行插桩后的可执行文件来创建配置文件。

   根据 `-fprofile-generate` 选项，这会在磁盘上留下原始配置文件数据。可以通过设置 `LLVM_PROFILE_FILE` 环境变量来覆盖 `app.profraw` 文件名。

   注意：此选项支持特殊说明符，例如 `%m`（有关说明符和 `%m` 的更多信息，请参阅「使用插桩进行性能分析」（Profiling with Instrumentation）），这有助于在多个进程使用同一文件系统时确保文件或目录名称唯一。此外还有一个 icx 特有的扩展 `%e`。`%e` 表示自纪元（Epoch，1970-01-01 00:00:00 +0000 (UTC)）以来的秒数时间戳值。

3. 使用原始插桩配置文件创建 LLVM 配置文件：

   ```sh
   llvm-profdata merge app.profraw --output app.prof
   ```

   如果涉及进程的多次调用，可以指定多个 profraw 文件。

   注意：此合并操作还会将原始配置文件转换为编译器可识别的格式，因此即使只有一个 profraw 文件，此步骤也是必需的。

4. 重新编译，并向编译器指定配置文件信息：

   ```sh
   icx -xCORE-AVX512 -Ofast -fprofile-use=app.prof -o app
   ```

# 硬件配置文件引导优化（HWPGO）

硬件配置文件引导优化（Hardware Profile-Guided Optimization，HWPGO）是传统插桩式配置文件引导优化（IPGO）的替代方案。

传统 IPGO 需要第一个编译阶段来生成带有插桩的二进制文件，以便基于训练运行跟踪执行计数。

使用 HWPGO 则不需要这种插桩。取而代之的是，使用 Linux perf 或 SEP 等工具，基于性能监控单元（PMU）事件对优化后的二进制文件的执行进行采样，并根据基于 PMU 的数据和调试信息生成配置文件。

HWPGO 相对于 IPGO 的一个主要优势在于，用于训练的二进制文件可以进行高度优化，并且可以在生产环境中进行收集。

<!-- ==== PAGE 801 ==== -->

另一个优势是 PMU 可以提供软件插桩无法实现的硬件内省（hardware introspection）新类型。例如，2024.0 编译器支持不可预测分支配置文件。编译器有时可以利用此类配置文件，优先使用条件移动指令（Conditional Move，CMOV）而不是条件分支。

## 执行频率反馈

1. 使用完整优化加上 `-fprofile-sample-generate` 进行编译。

   虽然 HWPGO 不需要插桩，但它在 Linux 和 Windows 上都需要 DWARF 调试信息。在 Windows 上必须特别小心，才能生成带有可用 DWARF 调试信息的二进制文件。具体而言，编译必须包含 DWARF 行号信息，并且必须使用带启用 DWARF 标志的 `lld-link` 链接器来保留这些信息。在 Linux 和 Windows 上，`-fprofile-sample-generate` 还会启用额外的调试信息，这可以提高配置文件质量。为简化此过程，建议使用 `-fprofile-sample-generate`。

   在本示例中，`-fprofile-sample-generate` 被添加到应用程序现有的优化标志 `-xCORE-AVX512 -Ofast` 中：

   ```sh
   icx -xCORE-AVX512 -Ofast -fprofile-sample-generate app.c -o app
   ```

   默认情况下，`-fprofile-sample-generate` 不影响优化，也不应影响执行速度。更多详细信息请参阅 `-fprofile-sample-generate`。

   默认情况下，调试信息嵌入在目标文件/可执行文件中。要将调试信息从这些文件中分离出来，可以将 `-fprofile-sample-generate` 与 `-gsplit-dwarf fprofile-dwo-dir=<dir>` 一起使用，以指定分离出的 `.dwo` 文件的存储位置。

   在 Windows 上，必须使用 lld 链接器。指定 `-fprofile-sample-generate` 时，icx 驱动程序会确保这一点。直接调用链接器时，请使用 `lld-link /profile-sample-generate`。

2. 使用 SEP 或 Perf 创建基于 PMU 的配置文件。

   Linux：

   ```sh
   perf record -o app.perf.data -b -c 1000003 -e br_inst_retired.near_taken:uppp -- ./app
   ```

   Windows：

   ```sh
   sep -start -out app.tb7 -ec BR_INST_RETIRED.NEAR_TAKEN:PRECISE=YES:SA=1000003:pdir:lbr:USR=YES -lbr no_filter:usr -perf-script ip,brstack -app .\app.exe
   ```

   注意：sep 工具在 `-perf-script` 输出中只包含由 `-app` 直接启动的可执行文件的样本。这意味着，例如，通过包装脚本或批处理文件调用 app.exe 将不会包含 app.exe 的样本。此问题将在未来改进。

   基于 PMU 的配置文件数据现在位于 `app.perf.data` 或 `app.tb7` 中；在 Windows 上，还可以通过 `app.perf.data.script` 获得部分文本表示形式。

   上面显示的采样周期（1000003）可能需要根据应用程序的特征和执行时长进行调整。必须使用 `--sample-period` 选项将每种事件类型所选择的周期指定给 llvm-profgen。

3. 使用 PMU 配置文件创建 LLVM 配置文件。该配置文件描述的是源代码级代码位置被观察到执行的频率。

   Linux：

   ```sh
   llvm-profgen --perfdata app.perf.data --binary app --output app.freq.prof
   ```

   Windows 上的过程相同，只是要使用文本形式的 `app.perf.data.script` 配置文件：

   ```sh
   llvm-profgen --perfscript app.perf.data.script --binary app.exe --output app.freq.prof
   ```

<!-- ==== PAGE 802 ==== -->

4. 如果步骤 2-3 执行了多次，请使用类似以下命令合并配置文件：`llvm-profdata merge --sample run1.freq.prof run2.freq.prof run3.freq.prof --output app.freq.prof`。这对于针对多个数据集进行训练很有用。

5. 重新编译，并向编译器指定配置文件信息：

   ```sh
   icx -xCORE-AVX512 -Ofast app.c -o app -fprofile-sample-use=app.freq.prof
   ```

   如果需要额外的反馈迭代，可以在上述命令中添加 `-fprofile-sample-generate`。

6. 可选：跳回步骤 2 重复执行。

## 执行频率与分支预测错误反馈

1. 使用完整优化加上 `-fprofile-sample-generate` 进行编译：

   ```sh
   icx -xCORE-AVX512 -Ofast -fprofile-sample-generate app.c -o app
   ```

2. 使用 SEP 或 Perf 创建基于 PMU 的配置文件。

   编译器可以利用指令执行配置文件和分支预测错误配置文件。这两种配置文件可以同时收集。

   Linux：

   ```sh
   perf record -o app.perf.data -b -c 1000003 -e br_inst_retired.near_taken:uppp,br_misp_retired.all_branches:upp -- ./app
   ```

   Windows：

   ```sh
   sep -start -out app.tb7 -ec BR_INST_RETIRED.NEAR_TAKEN:PRECISE=YES:SA=1000003:pdir:lbr:USR=YES,BR_MISP_RETIRED.ALL_BRANCHES:PRECISE=YES:SA=1000003:lbr:USR=YES -lbr no_filter:usr -perf-script event,ip,brstack -app .\app.exe
   ```

   基于 PMU 的配置文件数据现在位于 `app.perf.data` 或 `app.tb7` 中；在 Windows 上，还可以通过 `app.perf.data.script` 获得部分文本表示形式。

   注意：要求 sep 提供额外的事件字段——此事件名称字段是必需的，以便 llvm-profgen 能够区分不同的 PMU 事件。

3. 使用单个 PMU 配置文件创建两种类型的 LLVM 配置文件。一种是传统的执行频率配置文件，另一种是预测错误分支的配置文件。

   Linux：

   ```sh
   llvm-profgen --perfdata app.perf.data --binary app --output app.freq.prof --sample-period 1000003 --perf-event br_inst_retired.near_taken:uppp
   llvm-profgen --perfdata app.perf.data --binary app --output app.misp.prof --sample-period 1000003 --perf-event mr_misp_retired.all_branches:upp --leading-ip-only
   ```

   Windows 上的过程相同，只是要使用 SEP 事件名称和文本形式的 `app.perf.data.script` 配置文件：

   ```sh
   llvm-profgen --perfscript app.perf.data.script --binary app.exe --output app.freq.prof --sample-period 1000003 --perf-event BR_INST_RETIRED.NEAR_TAKEN:pdir
   llvm-profgen --perfscript app.perf.data.script --binary app.exe --output app.misp.prof --sample-period 1000003 --perf-event BR_MISP_RETIRED.ALL_BRANCHES --leading-ip-only
   ```

   现在您应该拥有两个源代码级配置文件：`app.freq.prof` 和 `app.misp.prof`。

4. 如果步骤 2-3 执行了多次，请使用类似以下命令合并配置文件：`llvm-profdata merge --sample run1.freq.prof run2.freq.prof run3.freq.prof --output app.freq.prof`。这对于针对多个数据集进行训练很有用。
