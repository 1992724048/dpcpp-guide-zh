<!-- ==== PAGE 622 ==== -->


错误与诊断（Errors）

| Pragma | 说明 |
| --- | --- |
| weak | 将您输入的符号声明为弱符号（weak）。这是与 GCC 兼容的 pragma。 |

**另请参阅**

- Intel-specific Pragmas（Intel 专用 pragma）
- Zc 编译器选项（Zc compiler option）

# 语法与语义错误（Syntactic and Semantic Errors）

编译器会将 C 或 C++ 语法与语义误用的消息连同出错的源代码行一起发送到 stderr。

这些错误消息会抑制包含错误的模块的目标代码生成，并阻止链接，但允许解析继续进行，以便检测其他可能的错误。

以下是部分有代表性的语法与语义消息：

```
expected ';' at end of declaration
unexpected type name 'b': expected expression
```

有关 Clang 诊断选项的列表，请参阅 Clang 中的 Diagnostic flags（诊断标志）。

# 编译（Compilation）

本节包含与可能影响编译的功能相关的信息，例如环境变量以及配置文件的使用。

## 编译概述（Compilation Overview）

### 编译环境（Compilation Environment）

您可以使用以下方式的组合来定制编译期间使用的环境：

- 配置文件（Configuration Files）
- 环境变量（Environment Variables）
- 响应文件（Response Files）

您还可以通过添加额外的包含目录来修改编译过程，供编译器在编译期间搜索。有关详细信息，请参阅 Specify Compiler Files（指定编译器文件）。

### 默认编译器行为（Default Compiler Behavior）

Intel® oneAPI DPC++/C++ 编译器处理 C/C++ 和 SYCL 源文件。编译可分为以下几个主要阶段：

- 预处理（Preprocessing）
- 语义解析（Semantic Parsing）
- 优化（Optimization）
- 代码生成（Code Generation）
- 链接（Linking）
