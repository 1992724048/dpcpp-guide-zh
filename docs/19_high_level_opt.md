<!-- ==== PAGE 803 ==== -->

高级优化（High-Level Optimization）

注意：频率配置文件与分支预测错误（mispredict）配置文件不应合并。

5. 重新编译，并将配置文件信息指定给编译器。

```
icx -xCORE-AVX512 -Ofast app.c -o app -fprofile-sample-use=app.freq.prof -mllvm -unpredictable-hints-file=app.misp.prof
```

如需额外的反馈迭代，可在此命令中添加 `-fprofile-sample-generate` 选项。

6. 可选：跳回步骤 2 重复上述过程。

关于 Windows 支持的说明

Intel® oneAPI DPC++/C++ Compiler 提供了 llvm-profgen 工具，用于理解带有关联调试属性记录格式（DWARF）调试信息的通用对象文件格式（COFF）二进制文件。`-fprofile-sample-generate` 选项可确保生成这些调试信息。Linux 的 perf 工具在 Windows 上不可用，但 Intel® VTune™ 包含一个 sep 工具，可在 Windows 和 Linux 上对硬件事件执行相关的分支记录（LBR）采样。

关于 llvm-profgen 和 llvm-profdata 工具的说明

为确保使用与产品编译器版本对应的工具版本，可通过以下命令定位这些工具：

```
icx --print-prog-name=llvm-profgen
```

在 Windows 上，icx 是命令行风格的驱动程序，因此必须使用：

```
icx /nologo /clang:--print-prog-name=llvm-profgen
```

或者，`setvars` 脚本的 `--include-intel-llvm` 选项可将这些工具加入 PATH。

# 高级优化（High-Level Optimization，HLO）

高级优化（High-Level Optimizations，HLO）利用以高级编程语言开发的应用中源代码结构（例如循环和数组）的特性。虽然默认优化级别选项 O2 会执行一些高级优化，但指定 O3 选项能为执行循环变换以优化内存访问提供最佳机会。

注意：
循环优化可能会产生对库例程的调用，这些调用在 Intel® 微处理器上可能比在非 Intel 微处理器上带来额外的性能提升。对于 Intel® 微处理器，可能会执行比非 Intel 微处理器更多的高级优化（HLO）变换。

在高级优化（HLO）中，循环变换技术包括：

- 循环置换（Loop Permutation）或互换（Interchange）
- 循环分布（Loop Distribution）
- 循环融合（Loop Fusion）
- 循环展开（Loop Unrolling）
- 数据预取（Data Prefetching）
- 标量替换（Scalar Replacement）
- 展开并交织（Unroll and Jam）
- 循环分块（Loop Blocking）或平铺（Tiling）
- 部分和优化（Partial-Sum Optimization）
- 谓词优化（Predicate Optimization）
