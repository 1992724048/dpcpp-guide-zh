# Intel C++ 类库（SIMD 运算）参考

## Ivec 比较运算符（Ivec Comparison Operators）

<!-- ==== PAGE 496 ==== -->

```cpp
I8vec8 C;
C = cmpneq(A,B);
```

- 对相等/不相等比较，若元素大小不同，需要进行类型转换：

```cpp
Iu8vec8 A, C;
Is16vec4 B;
C = cmpeq(A,(Iu8vec8)B);
```

- 对小于和大于比较，若符号或大小不同，需要进行类型转换：

```cpp
Iu16vec4 A;
Is16vec4 B, C;
C = cmpge((Is16vec4)A,B);
C = cmpgt(B,C);
```

### 不等式比较符号及对应内建函数（Inequality Comparison Symbols and Corresponding Intrinsics）

| 比较运算符 | 语法 | 内建函数 |
| --- | --- | --- |
| 相等（Equality） | cmpeq | `R = cmpeq(A, B)` |
|  |  | `_mm_cmpeq_pi32` |
|  |  | `_mm_cmpeq_pi16` |
|  |  | `_mm_cmpeq_pi8` |
| 不相等（Inequality） | cmpneq | `R = cmpneq(A, B)` |
|  |  | `_mm_cmpeq_pi32` |
|  |  | `_mm_cmpeq_pi16` |
|  |  | `_mm_cmpeq_pi8` |
|  |  | `_mm_andnot_si64` |
| 大于（Greater Than） | cmpgt | `R = cmpgt(A, B)` |
|  |  | `_mm_cmpgt_pi32` |
|  |  | `_mm_cmpgt_pi16` |
|  |  | `_mm_cmpgt_pi8` |
| 大于或等于（Greater Than or Equal To） | cmpge | `R = cmpge(A, B)` |
|  |  | `_mm_cmpgt_pi32` |
|  |  | `_mm_cmpgt_pi16` |
|  |  | `_mm_cmpgt_pi8` |
|  |  | `_mm_andnot_si64` |
| 小于（Less Than） | cmplt | `R = cmplt(A, B)` |
|  |  | `_mm_cmpgt_pi32` |
|  |  | `_mm_cmpgt_pi16` |
|  |  | `_mm_cmpgt_pi8` |
| 小于或等于（Less Than or Equal To） | cmple | `R = cmple(A, B)` |
|  |  | `_mm_cmpgt_pi32` |
|  |  | `_mm_cmpgt_pi16` |
|  |  | `_mm_cmpgt_pi8` |
|  |  | `_mm_andnot_si64` |

### 比较运算符重载（Compare Operator Overloading）

比较运算符有一个限制：操作数必须与下表列出的尺寸和符号一致。

<!-- ==== PAGE 497 ==== -->

| R | 比较运算符 | 操作数 A | 操作数 B |
| --- | --- | --- | --- |
| I32vec2 R | cmpeq | I[s\|u]32vec2 B | I[s\|u]32vec2 B |
| I16vec4 R | cmpne | I[s\|u]16vec4 B | I[s\|u]16vec4 B |
| I8vec8 R |  | I[s\|u]8vec8 B | I[s\|u]8vec8 B |
| I32vec2 R | cmpgt | Is32vec2 B | Is32vec2 B |
| I16vec4 R | cmpge | Is16vec4 B | Is16vec4 B |
| I8vec8 R | cmplt | Is8vec8 B | Is8vec8 B |
|  | cmple |  |  |

### 条件选择运算符（Conditional Select Operators）

对于条件选择操作数，第三个和第四个操作数决定返回的类型。若第三、第四个操作数大小相同但符号不同，则返回最近公共祖先数据类型。例如：

- 若第三、第四个操作数大小相同但符号不同，则返回最近公共祖先数据类型：

```cpp
I16vec4 R = select_neq(Is16vec4, Is16vec4, Is16vec4, Iu16vec4);
```

- 相等条件选择：

```cpp
R0 := (A0 == B0) ? C0 : D0;
R1 := (A1 == B1) ? C1 : D1;
R2 := (A2 == B2) ? C2 : D2;
R3 := (A3 == B3) ? C3 : D3;
```

- 不相等条件选择：

```cpp
R0 := (A0 != B0) ? C0 : D0;
R1 := (A1 != B1) ? C1 : D1;
R2 := (A2 != B2) ? C2 : D2;
R3 := (A3 != B3) ? C3 : D3;
```

### 条件选择符号及对应内建函数（Conditional Select Symbols and Corresponding Intrinsics）

下表列出了条件选择符号及其对应的内建函数：

| 条件选择运算符 | 语法 | 对应内建函数 | 附加内建函数（适用于所有） |
| --- | --- | --- | --- |
| 相等（Equality） | select_eq | `R = select_eq(A, B, C, D)` | `_mm_cmpeq_pi32` | `_mm_and_si64` |
|  |  |  | `_mm_cmpeq_pi16` | `_mm_or_si64` |
|  |  |  | `_mm_cmpeq_pi8` | `_mm_andnot_si64` |
| 不相等（Inequality） | select_neq | `R = select_neq(A, B, C, D)` | `_mm_cmpeq_pi32` |  |
|  |  |  | `_mm_cmpeq_pi16` |  |
|  |  |  | `_mm_cmpeq_pi8` |  |

<!-- ==== PAGE 498 ==== -->

| 条件选择运算符 | 语法 | 对应内建函数 | 附加内建函数（适用于所有） |
| --- | --- | --- | --- |
| 大于（Greater Than） | select_gt | `R = select_gt(A, B, C, D)` | `_mm_cmpgt_pi32` |  |
|  |  |  | `_mm_cmpgt_pi16` |  |
|  |  |  | `_mm_cmpgt_pi8` |  |
| 大于或等于（Greater Than or Equal To） | select_ge | `R = select_gt(A, B, C, D)` | `_mm_cmpge_pi32` |  |
|  |  |  | `_mm_cmpge_pi16` |  |
|  |  |  | `_mm_cmpge_pi8` |  |
| 小于（Less Than） | select_lt | `R = select_lt(A, B, C, D)` | `_mm_cmplt_pi32` |  |
|  |  |  | `_mm_cmplt_pi16` |  |
|  |  |  | `_mm_cmplt_pi8` |  |
| 小于或等于（Less Than or Equal To） | select_le | `R = select_le(A, B, C, D)` | `_mm_cmple_pi32` |  |
|  |  |  | `_mm_cmple_pi16` |  |
|  |  |  | `_mm_cmple_pi8` |  |

### 条件选择运算符重载（Conditional Select Operator Overloading）

所有条件选择操作数必须具有相同大小。返回数据类型是操作数 C 和 D 的最近公共祖先。对于使用大于或小于运算的条件选择操作，第一和第二个操作数必须按下表列为有符号类型：

| R | 比较运算符 | A 和 B | C | D |
| --- | --- | --- | --- | --- |
| I32vec2 R | select_eq | I[s\|u]32vec2 | I[s\|u]32vec2 | I[s\|u]32vec2 |
| I16vec4 R | select_ne | I[s\|u]16vec4 | I[s\|u]16vec4 | I[s\|u]16vec4 |
| I8vec8 R |  | I[s\|u]8vec8 | I[s\|u]8vec8 | I[s\|u]8vec8 |
| I32vec2 R | select_gt | Is32vec2 | Is32vec2 | Is32vec2 |
| I16vec4 R | select_ge | Is16vec4 | Is16vec4 | Is16vec4 |
| I8vec8 R | select_lt | Is8vec8 | Is8vec8 | Is8vec8 |
|  | select_le |  |  |  |

### 条件选择运算符返回值映射（Conditional Select Operator Return Value Mapping）

下表列出了任意元素数量下从 R0 到 R7 的返回值映射。当返回值少于四个时，同样适用相同的返回值映射。

| 返回值 | A 操作数 | 可用运算符 | B 操作数 | C 和 D 操作数 |
| --- | --- | --- | --- | --- |
| R0:= | A0 | == != > >= < <= | B0 | C0 : D0; |
| R1:= | A0 | == != > >= < <= | B0 | C1 : D1; |

<!-- ==== PAGE 499 ==== -->

| 返回值 | A 操作数 | 可用运算符 | B 操作数 | C 和 D 操作数 |
| --- | --- | --- | --- | --- |
| R2:= | A0 | == != > >= < <= | B0 | C2 : D2; |
| R3:= | A0 | == != > >= < <= | B0 | C3 : D3; |
| R4:= | A0 | == != > >= < <= | B0 | C4 : D4; |
| R5:= | A0 | == != > >= < <= | B0 | C5 : D5; |
| R6:= | A0 | == != > >= < <= | B0 | C6 : D6; |
| R7:= | A0 | == != > >= < <= | B0 | C7 : D7; |

### 调试运算（Debug Operations）

调试运算不映射到任何 MMX™ 指令的编译器内建函数（intrinsics）。它们仅用于调试程序。使用这些运算可能导致性能损失，因此除调试外不应使用。

### 输出示例（Output Examples）

- A 的四个 32 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is32vec4 A;
cout << Iu32vec4 A;
cout << hex << Iu32vec4 A; /* 以十六进制格式打印 */
"[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的两个 32 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is32vec2 A;
cout << Iu32vec2 A;
cout << hex << Iu32vec2 A; /* 以十六进制格式打印 */
"[1]:A1 [0]:A0"
```

对应内建函数：无

- A 的八个 16 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is16vec8 A;
cout << Iu16vec8 A;
cout << hex << Iu16vec8 A; /* 以十六进制格式打印 */
"[7]:A7 [6]:A6 [5]:A5 [4]:A4 [3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

<!-- ==== PAGE 500 ==== -->

对应内建函数：无

- A 的四个 16 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is16vec4 A;
cout << Iu16vec4 A;
cout << hex << Iu16vec4 A; /* 以十六进制格式打印 */
"[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的十六个 8 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is8vec16 A; cout << Iu8vec16 A; cout << hex << Iu8vec8 A;
/* 以十六进制格式而非十进制格式打印 */
"[15]:A15 [14]:A14 [13]:A13 [12]:A12 [11]:A11 [10]:A10 [9]:A9 [8]:A8 [7]:A7 [6]:A6 [5]:A5 [4]:A4
[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的八个 8 位值被放入输出缓冲区并按以下格式打印（默认为十进制）：

```cpp
cout << Is8vec8 A; cout << Iu8vec8 A;cout << hex << Iu8vec8 A;
/* 以十六进制格式而非十进制格式打印 */
"[7]:A7 [6]:A6 [5]:A5 [4]:A4 [3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

### 元素访问运算符（Element Access Operators）

访问并读取 A 的第 i 个元素。如果启用了 DEBUG 且用户试图访问 A 之外的元素，将打印一条诊断信息并中止程序。

对应内建函数：无

示例：

```cpp
int R = Is64vec2 A[i];
unsigned int R = Iu64vec2 A[i];
int R = Is32vec4 A[i];
unsigned int R = Iu32vec4 A[i];
int R = Is32vec2 A[i];
unsigned int R = Iu32vec2 A[i];
short R = Is16vec8 A[i];
unsigned short R = Iu16vec8 A[i];
short R = Is16vec4 A[i];
unsigned short R = Iu16vec4 A[i];
signed char R = Is8vec16 A[i];
unsigned char R = Iu8vec16 A[i];
signed char R = Is8vec8 A[i];
unsigned char R = Iu8vec8 A[i];
```

### 元素赋值运算符（Element Assignment Operators）

将 R 赋值给 A 的第 i 个元素。如果启用了 DEBUG 且用户试图将值赋给 A 之外的元素，将打印一条诊断信息并中止程序。

对应内建函数：无

<!-- ==== PAGE 501 ==== -->

示例：

```cpp
Is64vec2 A[i] = int R;
Is32vec4 A[i] = int R;
Iu32vec4 A[i] = unsigned int R;
Is32vec2 A[i] = int R;
Iu32vec2 A[i] = unsigned int R;
Is16vec8 A[i] = short R;
Iu16vec8 A[i] = unsigned short R;
Is16vec4 A[i] = short R;
Iu16vec4 A[i] = unsigned short R;
Is8vec16 A[i] = signed char R;
Iu8vec16 A[i] = unsigned char R;
Is8vec8 A[i] = signed char R;
Iu8vec8 A[i] = unsigned char R;
```

### 解包运算符（Unpack Operators）

- 将 A 高半部分的 64 位值与 B 高半部分的 64 位值交错：

```cpp
I64vec2 unpack_high(I64vec2 A, I64vec2 B);
Is64vec2 unpack_high(Is64vec2 A, Is64vec2 B);
Iu64vec2 unpack_high(Iu64vec2 A, Iu64vec2 B);
R0 = A1;
R1 = B1;
```

对应内建函数：`_mm_unpackhi_epi64`

- 将 A 高半部分的两个 32 位值与 B 高半部分的两个 32 位值交错：

```cpp
I32vec4 unpack_high(I32vec4 A, I32vec4 B);
Is32vec4 unpack_high(Is32vec4 A, Is32vec4 B);
Iu32vec4 unpack_high(Iu32vec4 A, Iu32vec4 B);
R0 = A1;
R1 = B1;
R2 = A2;
R3 = B2;
```

对应内建函数：`_mm_unpackhi_epi32`

- 将 A 高半部分的 32 位值与 B 高半部分的 32 位值交错：

```cpp
I32vec2 unpack_high(I32vec2 A, I32vec2 B);
Is32vec2 unpack_high(Is32vec2 A, Is32vec2 B);
Iu32vec2 unpack_high(Iu32vec2 A, Iu32vec2 B);
R0 = A1;
R1 = B1;
```

对应内建函数：`_mm_unpackhi_pi32`

- 将 A 高半部分的四个 16 位值与 B 高半部分的两个 16 位值交错：

```cpp
I16vec8 unpack_high(I16vec8 A, I16vec8 B);
Is16vec8 unpack_high(Is16vec8 A, Is16vec8 B);
Iu16vec8 unpack_high(Iu16vec8 A, Iu16vec8 B);
R0 = A2;
R1 = B2;
R2 = A3;
R3 = B3;
```

<!-- ==== PAGE 502 ==== -->

对应内建函数：`_mm_unpackhi_epi16`

- 将 A 高半部分的两个 16 位值与 B 高半部分的两个 16 位值交错：

```cpp
I16vec4 unpack_high(I16vec4 A, I16vec4 B);
Is16vec4 unpack_high(Is16vec4 A, Is16vec4 B);
Iu16vec4 unpack_high(Iu16vec4 A, Iu16vec4 B);
R0 = A2;R1 = B2;
R2 = A3;R3 = B3;
```

对应内建函数：`_mm_unpackhi_pi16`

- 将 A 高半部分的四个 8 位值与 B 高半部分的四个 8 位值交错：

```cpp
I8vec8 unpack_high(I8vec8 A, I8vec8 B);
Is8vec8 unpack_high(Is8vec8 A, Is8vec8 B);
Iu8vec8 unpack_high(Iu8vec8 A, Iu8vec8 B);
R0 = A4;
R1 = B4;
R2 = A5;
R3 = B5;
R4 = A6;
R5 = B6;
R6 = A7;
R7 = B7;
```

对应内建函数：`_mm_unpackhi_pi8`

- 将 A 高半部分的十六个 8 位值与 B 高半部分的四个 8 位值交错：

```cpp
I8vec16 unpack_high(I8vec16 A, I8vec16 B);
Is8vec16 unpack_high(Is8vec16 A, Is8vec16 B);
Iu8vec16 unpack_high(Iu8vec16 A, Iu8vec16 B);
R0 = A8;
R1 = B8;
R2 = A9;
R3 = B9;
R4 = A10;
R5 = B10;
R6 = A11;
R7 = B11;
R8 = A12;
R8 = B12;
R2 = A13;
R3 = B13;
R4 = A14;
R5 = B14;
R6 = A15;
R7 = B15;
```

对应内建函数：`_mm_unpackhi_epi16`

- 将 A 低半部分的 32 位值与 B 低半部分的 32 位值交错：

```cpp
R0 = A0;
R1 = B0;
```

对应内建函数：`_mm_unpacklo_epi32`

<!-- ==== PAGE 503 ==== -->

- 将 A 低半部分的 64 位值与 B 低半部分的 64 位值交错：

```cpp
I64vec2 unpack_low(I64vec2 A, I64vec2 B);
Is64vec2 unpack_low(Is64vec2 A, Is64vec2 B);
Iu64vec2 unpack_low(Iu64vec2 A, Iu64vec2 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
```

对应内建函数：`_mm_unpacklo_epi32`

- 将 A 低半部分的两个 32 位值与 B 低半部分的两个 32 位值交错：

```cpp
I32vec4 unpack_low(I32vec4 A, I32vec4 B);
Is32vec4 unpack_low(Is32vec4 A, Is32vec4 B);
Iu32vec4 unpack_low(Iu32vec4 A, Iu32vec4 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
```

对应内建函数：`_mm_unpacklo_epi32`

- 将 A 低半部分的 32 位值与 B 低半部分的 32 位值交错：

```cpp
I32vec2 unpack_low(I32vec2 A, I32vec2 B);
Is32vec2 unpack_low(Is32vec2 A, Is32vec2 B);
Iu32vec2 unpack_low(Iu32vec2 A, Iu32vec2 B);
R0 = A0;
R1 = B0;
```

对应内建函数：`_mm_unpacklo_pi32`

- 将 A 低半部分的两个 16 位值与 B 低半部分的两个 16 位值交错：

```cpp
I16vec8 unpack_low(I16vec8 A, I16vec8 B);
Is16vec8 unpack_low(Is16vec8 A, Is16vec8 B);
Iu16vec8 unpack_low(Iu16vec8 A, Iu16vec8 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
R4 = A2;
R5 = B2;
R6 = A3;
R7 = B3;
```

对应内建函数：`_mm_unpacklo_epi16`

- 将 A 低半部分的两个 16 位值与 B 低半部分的两个 16 位值交错：

```cpp
I16vec4 unpack_low(I16vec4 A, I16vec4 B);
Is16vec4 unpack_low(Is16vec4 A, Is16vec4 B);
Iu16vec4 unpack_low(Iu16vec4 A, Iu16vec4 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
```

<!-- ==== PAGE 504 ==== -->

对应内建函数：`_mm_unpacklo_pi16`

- 将 A 低半部分的四个 8 位值与 B 低半部分的四个 8 位值交错：

```cpp
I8vec16 unpack_low(I8vec16 A, I8vec16 B);
Is8vec16 unpack_low(Is8vec16 A, Is8vec16 B);
Iu8vec16 unpack_low(Iu8vec16 A, Iu8vec16 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
R4 = A2;
R5 = B2;
R6 = A3;
R7 = B3;
R8 = A4;
R9 = B4;
R10 = A5;
R11 = B5;
R12 = A6;
R13 = B6;
R14 = A7;
R15 = B7;
```

对应内建函数：`_mm_unpacklo_epi8`

- 将 A 低半部分的四个 8 位值与 B 低半部分的四个 8 位值交错：

```cpp
I8vec8 unpack_low(I8vec8 A, I8vec8 B);
Is8vec8 unpack_low(Is8vec8 A, Is8vec8 B);
Iu8vec8 unpack_low(Iu8vec8 A, Iu8vec8 B);
R0 = A0;
R1 = B0;
R2 = A1;
R3 = B1;
R4 = A2;
R5 = B2;
R6 = A3;
R7 = B3;
```

对应内建函数：`_mm_unpacklo_pi8`

### 打包运算符（Pack Operators）

- 将 A 和 B 中的八个 32 位值以有符号饱和方式打包为八个 16 位值：

```cpp
Is16vec8 pack_sat(Is32vec2 A,Is32vec2 B);
```

对应内建函数：`_mm_packs_epi32`

- 将 A 和 B 中的四个 32 位值以有符号饱和方式打包为八个 16 位值：

```cpp
Is16vec4 pack_sat(Is32vec2 A,Is32vec2 B);
```

对应内建函数：`_mm_packs_pi32`

- 将 A 和 B 中的十六个 16 位值以有符号饱和方式打包为十六个 8 位值：

```cpp
Is8vec16 pack_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packs_epi16`

<!-- ==== PAGE 505 ==== -->

- 将 A 和 B 中的八个 16 位值以有符号饱和方式打包为八个 8 位值：

```cpp
Is8vec8 pack_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packs_pi16`

- 将 A 和 B 中的十六个 16 位值以无符号饱和方式打包为十六个 8 位值：

```cpp
Iu8vec16 packu_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packus_epi16`

- 将 A 和 B 中的八个 16 位值以无符号饱和方式打包为八个 8 位值：

```cpp
Iu8vec8 packu_sat(Is16vec4 A,Is16vec4 B);
```

对应内建函数：`_mm_packs_pu16`

### 清除 MMX™ 状态运算符（Clear MMX™ State Operator）

清空 MMX™ 寄存器并清除 MMX 状态。请阅读使用 EMMS 指令内建函数的指南。

```cpp
void empty(void);
```

对应内建函数：`_mm_empty`

## Intel® 流式 SIMD 扩展的整数函数（Integer Functions for Intel® Streaming SIMD Extensions）

本主题包含有关 Intel® 流式 SIMD 扩展（Intel® SSE）整数函数的信息。

注意：您必须包含 fvec.h 头文件。

- 计算 A 和 B 中相应有符号整数字的逐元素最大值：

```cpp
Is16vec4 simd_max(Is16vec4 A, Is16vec4 B);
```

对应内建函数为：`_mm_max_pi16`

- 计算 A 和 B 中相应有符号整数字的逐元素最小值：

```cpp
Is16vec4 simd_min(Is16vec4 A, Is16vec4 B);
```

对应内建函数为：`_mm_min_pi16`

- 计算 A 和 B 中相应无符号字节的逐元素最大值：

```cpp
Iu8vec8 simd_max(Iu8vec8 A, Iu8vec8 B);
```

对应内建函数为：`_mm_max_pu8`

- 计算 A 和 B 中相应无符号字节的逐元素最小值：

```cpp
Iu8vec8 simd_min(Iu8vec8 A, Iu8vec8 B);
```

对应内建函数为：`_mm_min_pu8`

- 从 A 中各字节的最高有效位创建一个 8 位掩码：

```cpp
int move_mask(I8vec8 A);
```

对应内建函数为：`_mm_movemask_pi8`

- 将 A 的字节元素有条件地存储到地址 p。选择器 B 中每个字节的最高位决定 A 中相应字节是否会被存储：

```cpp
void mask_move(I8vec8 A, I8vec8 B, signed char *p);
```

对应内建函数为：`_mm_maskmove_si64`

<!-- ==== PAGE 506 ==== -->

- 将 A 中的数据存储到地址 p，而不污染缓存。A 可以是任意 Ivec 类型：

```cpp
void store_nta(__m64 *p, M64 A);
```

对应内建函数为：`_mm_stream_pi`

- 计算 A 和 B 中相应无符号 8 位整数的逐元素平均值：

```cpp
Iu8vec8 simd_avg(Iu8vec8 A, Iu8vec8 B);
```

对应内建函数为：`_mm_avg_pu8`

- 计算 A 和 B 中相应无符号 16 位整数的逐元素平均值：

```cpp
Iu16vec4 simd_avg(Iu16vec4 A, Iu16vec4 B)
```

对应内建函数为：`_mm_avg_pu16`

## Fvec 与 Ivec 之间的转换（Conversions between Fvec and Ivec）

- 将 A 的低位双精度浮点值截断转换为 32 位整数：

```cpp
int F64vec2ToInt(F64vec42 A);
r := (int)A0;
```

- 将 A 的四个浮点值转换为两个最低有效双精度浮点值：

```cpp
F64vec2 F32vec4ToF64vec2(F32vec4 A);
r0 := (double)A0;
r1 := (double)A1;
```

- 将 A 的两个双精度浮点值转换为两个单精度浮点值：

```cpp
F32vec4 F64vec2ToF32vec4(F64vec2 A);
r0 := (float)A0;
r1 := (float)A1;
```

- 将 B 中的有符号整数转换为双精度浮点值，并将 A 的上部双精度值透传到结果中：

```cpp
F64vec2 InttoF64vec2(F64vec2 A, int B);
r0 := (double)B;
r1 := A1;
```

- 将 A 的低位浮点值截断转换为 32 位整数：

```cpp
int F32vec4ToInt(F32vec4 A);
r := (int)A0;
```

- 将 A 的两个低位浮点值截断转换为两个 32 位整数，并以打包形式返回这些整数：

```cpp
Is32vec2 F32vec4ToIs32vec2 (F32vec4 A);
r0 := (int)A0;
r1 := (int)A1;
```

- 将 32 位整数值 B 转换为浮点值；上部三个浮点值从 A 透传：

```cpp
F32vec4 IntToF32vec4(F32vec4 A, int B);
r0 := (float)B;
```

<!-- ==== PAGE 507 ==== -->

```cpp
r1 := A1;
r2 := A2;
r3 := A3;
```

- 将 B 中打包形式的两个 32 位整数值转换为两个浮点值；上部两个浮点值从 A 透传：

```cpp
F32vec4 Is32vec2ToF32vec4(F32vec4 A, Is32vec2 B);
r0 := (float)B0;
r1 := (float)B1;
r2 := A2;
r3 := A3;
```

## 浮点向量类（Floating-Point Vector Classes）

浮点向量类 F64vec2、F32vec4 和 F32vec1 提供了对 SIMD 运算的接口。类规范如下：

- `F64vec2 A(double x, double y);`
- `F32vec4 A(float z, float y, float x, float w);`
- `F32vec1 B(float w);`

打包的浮点输入值按如下表所示，最右侧的值最低。

### 单精度浮点元素

### Fvec 语法与记法（Fvec Syntax and Notation）

本参考对语法和返回值使用以下约定。

#### Fvec 类语法记法（Fvec Classes Syntax Notation）

Fvec 类使用以下语法约定之一，其中：

- `[operator]` 是一个运算符（例如 &、| 或 ^）
- `[Fvec_Class]` 是任意 Fvec 类（F64vec2、F32vec4 或 F32vec1）
- R、A、B 是指示类型的已声明 Fvec 变量

##### 语法约定一（Syntax Convention One）

<!-- ==== PAGE 508 ==== -->

语法：

```cpp
[Fvec_Class] R = [Fvec_Class] A [operator][Ivec_Class] B;
```

示例：

```cpp
F64vec2 R = F64vec2 A & F64vec2 B;
```

##### 语法约定二（Syntax Convention Two）

语法：

```cpp
[Fvec_Class] R = [operator]([Fvec_Class] A,[Fvec_Class] B);
```

示例：

```cpp
F64vec2 R = andnot(F64vec2 A, F64vec2 B);
```

##### 语法约定三（Syntax Convention Three）

语法：

```cpp
[Fvec_Class] R [operator]= [Fvec_Class] A;
```

示例：

```cpp
F64vec2 R &= F64vec2 A;
```

#### 返回值记法（Return Value Notation）

由于 Fvec 类具有打包元素，返回值通常遵循下表所列的约定。F32vec4 返回四个单精度浮点值（R0、R1、R2 和 R3）；F64vec2 返回两个双精度浮点值，F32vec1 返回最低的单精度浮点值（R0）。

| 语法约定一示例 | 语法约定二示例 | 语法约定三示例 | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- |
| `R0 := A0 & B0;` | `R0 := A0 andnot B0;` | `R0 &= A0;` | x | x | x |
| `R1 := A1 & B1;` | `R1 := A1 andnot B1;` | `R1 &= A1;` | x | x | N/A |
| `R2 := A2 & B2;` | `R2 := A2 andnot B2;` | `R2 &= A2;` | x | N/A | N/A |
| `R3 := A3 & B3` | `R3 := A3 andnot B3;` | `R3 &= A3;` | x | N/A | N/A |

### 数据对齐（Data Alignment）

使用 Intel® 流式 SIMD 扩展的内存运算应尽可能在 16 字节对齐的数据上执行。使用 Intel® 高级矢量扩展的内存运算应尽可能在 32 字节对齐的数据上执行。

F32vec4 和 F64vec2 对象变量默认正确对齐。请注意，浮点数组不会自动对齐。要获得 16 字节对齐，可以使用 alignment __declspec：

```cpp
__declspec( align(16) ) float A[4];
```

<!-- ==== PAGE 509 ==== -->

### 转换（Conversions）

所有 Fvec 对象变量都可以隐式转换为 __m128 数据类型。例如，对 F32vec4 或 F32vec1 对象变量执行的计算结果可以赋值给 __m128 数据类型：

```cpp
__m128d mm = A & B; /* 其中 A,B 是 F64vec2 对象变量 */
__m128 mm = A & B; /* 其中 A,B 是 F32vec4 对象变量 */
__m128 mm = A & B; /* 其中 A,B 是 F32vec1 对象变量 */
```

### 构造函数与初始化（Constructors and Initialization）

下表显示了如何使用 Fvec 类创建和初始化 F32vec 对象。

#### 构造函数声明（Constructor Declaration）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `F64vec2 A;` | N/A | N/A |
| `F32vec4 B;` | N/A | N/A |
| `F32vec1 C;` | N/A | N/A |

#### __m128 对象初始化（__m128 Object Initialization）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `F64vec2 A(__m128d mm);` | N/A | N/A |
| `F32vec4 B(__m128 mm);` | N/A | N/A |
| `F32vec1 C(__m128 mm);` | N/A | N/A |

#### 双精度初始化（Double Initialization）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `/* 初始化两个双精度值。 */` | `_mm_set_pd` | `A0 := d0;` |
| `F64vec2 A(double d0, double d1);` |  | `A1 := d1;` |
| `F64vec2 A = F64vec2(double d0, double d1);` |  |  |
| `F64vec2 A(double d0);` | `_mm_set1_pd` | `A0 := d0;` |
| `/* 用同一个双精度值初始化两个返回值。 */` |  | `A1 := d0;` |

#### 浮点初始化（Float Initialization）

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `F32vec4 A(float f3, float f2, float f1, float f0);` | `_mm_set_ps` | `A0 := f0;` |
| `F32vec4 A = F32vec4(float f3, float f2, float f1, float f0);` |  | `A1 := f1;` |
|  |  | `A2 := f2;` |
|  |  | `A3 := f3;` |
| `F32vec4 A(float f0);` | `_mm_set1_ps` | `A0 := f0;` |
|  |  | `A1 := f0;` |

<!-- ==== PAGE 510 ==== -->

| 示例 | 内建函数 | 返回值 |
| --- | --- | --- |
| `/* 用同一个浮点值初始化所有返回值。 */` |  | `A2 := f0;` |
|  |  | `A3 := f0;` |
| `F32vec4 A(double d0);` | `_mm_set1_ps(d)` | `A0 := d0;` |
| `/* 用同一个双精度值初始化所有返回值。 */` |  | `A1 := d0;` |
|  |  | `A2 := d0;` |
|  |  | `A3 := d0;` |
| `F32vec1 A(double d0);` | `_mm_set_ss(d)` | `A0 := d0;` |
| `/* 用 d0 初始化 A 的最低值，其他值初始化为 0。 */` |  | `A1 := 0;` |
|  |  | `A2 := 0;` |
|  |  | `A3 := 0;` |
| `F32vec1 B(float f0);` | `_mm_set_ss` | `B0 := f0;` |
| `/* 用 f0 初始化 B 的最低值，其他值初始化为 0。 */` |  | `B1 := 0;` |
|  |  | `B2 := 0;` |
|  |  | `B3 := 0;` |
| `F32vec1 B(int I);` | `_mm_cvtsi32_ss` | `B0 := f0;` |
| `/* 用 f0 初始化 B 的最低值，其他值未定义。 */` |  | `B1 := {}` |
|  |  | `B2 := {}` |
|  |  | `B3 := {}` |

### 算术运算符（Arithmetic Operators）

下表列出了 Fvec 类的算术运算符及通用语法。这些运算符分为标准运算和高级运算，将在本节后面更详细地介绍。

#### 标准算术运算符（Standard Arithmetic Operators）

| 运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| 加法（Addition） | + | `R = A + B;` |
|  | += | `R += A;` |
| 减法（Subtraction） | - | `R = A - B;` |
|  | -= | `R -= A;` |
| 乘法（Multiplication） | * | `R = A * B;` |
|  | *= | `R *= A;` |
| 除法（Division） | / | `R = A / B;` |
|  | /= | `R /= A;` |

#### 高级算术运算符（Advanced Arithmetic Operators）

| 运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| 平方根（Square Root） | sqrt | `R = sqrt(A);` |
| 倒数（牛顿-拉弗森法）（Reciprocal (Newton-Raphson)） | rcp | `R = rcp(A);` |
|  | rcp_nr | `R = rcp_nr(A);` |

<!-- ==== PAGE 511 ==== -->

| 运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| 平方根倒数（牛顿-拉弗森法）（Reciprocal Square Root (Newton-Raphson)） | rsqrt | `R = rsqrt(A);` |
|  | rsqrt_nr | `R = rsqrt_nr(A);` |

### 标准算术运算符用法（Standard Arithmetic Operator Usage）

以下两个表显示每个类别的标准算术运算符的返回值，这些运算符使用前面「返回值记法」一节中描述的语法风格。

#### 标准算术返回值映射（Standard Arithmetic Return Value Mapping）

| R | A | 运算符 | B | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- |
| R0:= | A0 | + - * / | B0 | X | X | X |
| R1:= | A1 | + - * / | B1 | X | X | N/A |
| R2:= | A2 | + - * / | B2 | X | N/A | N/A |
| R3:= | A3 | + - * / | B3 | X | N/A | N/A |

#### 带赋值的算术返回值映射（Arithmetic with Assignment Return Value Mapping）

| R | 运算符 | A | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- |
| R0:= | += -= *= /= | A0 | X | X | X |
| R1:= | += -= *= /= | A1 | X | X | N/A |
| R2:= | += -= *= /= | A2 | X | N/A | N/A |
| R3:= | += -= *= /= | A3 | X | N/A | N/A |

#### Fvec 类的标准算术运算（Standard Arithmetic Operations for Fvec Classes）

此表列出了标准算术运算符的语法和内建函数。

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 加法 | 4 个浮点值 | `F32vec4 R = F32vec4 A + F32vec4 B;` | `_mm_add_ps` |
|  |  | `F32vec4 R += F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A + F32vec2 B;` | `_mm_add_pd` |
|  |  | `F64vec2 R += F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A + F32vec1 B;` | `_mm_add_ss` |
|  |  | `F32vec1 R += F32vec1 A;` |  |

<!-- ==== PAGE 512 ==== -->

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 减法 | 4 个浮点值 | `F32vec4 R = F32vec4 A - F32vec4 B;` | `_mm_sub_ps` |
|  |  | `F32vec4 R -= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R - F64vec2 A + F32vec2 B;` | `_mm_sub_pd` |
|  |  | `F64vec2 R -= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A - F32vec1 B;` | `_mm_sub_ss` |
|  |  | `F32vec1 R -= F32vec1 A;` |  |
| 乘法 | 4 个浮点值 | `F32vec4 R = F32vec4 A * F32vec4 B;` | `_mm_mul_ps` |
|  |  | `F32vec4 R *= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A * F364vec2 B;` | `_mm_mul_pd` |
|  |  | `F64vec2 R *= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A * F32vec1 B;` | `_mm_mul_ss` |
|  |  | `F32vec1 R *= F32vec1 A;` |  |
| 除法 | 4 个浮点值 | `F32vec4 R = F32vec4 A / F32vec4 B;` | `_mm_div_ps` |
|  |  | `F32vec4 R /= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A / F64vec2 B;` | `_mm_div_pd` |
|  |  | `F64vec2 R /= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A / F32vec1 B;` | `_mm_div_ss` |
|  |  | `F32vec1 R /= F32vec1 A;` |  |

### 高级算术运算符用法（Advanced Arithmetic Operator Usage）

#### 高级算术返回值映射（Advanced Arithmetic Return Value Mapping）

下表显示了高级算术运算符的返回值类别，这些运算符使用前面「返回值记法」一节中描述的语法风格。

<!-- ==== PAGE 513 ==== -->

| R | 运算符 | A | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- |
| R0:= | sqrt | A0 | X | X | X |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| R1:= | sqrt | A1 | X | X | N/A |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| R2:= | sqrt | A2 | X | N/A | N/A |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| R3:= | sqrt | A3 | X | N/A | N/A |
|  | rcp |  |  |  |  |
|  | rsqrt |  |  |  |  |
|  | rcp_nr |  |  |  |  |
|  | rsqrt_nr |  |  |  |  |
| f := | add_horizontal (A0 + A1 + A2 + A3) |  | X | N/A | N/A |
| d := | add_horizontal (A0 + A1) |  | N/A | X | N/A |

#### Fvec 类的高级算术运算（Advanced Arithmetic Operations for Fvec Classes）

下表展示了高级算术运算符的示例。

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 平方根 | 4 个浮点值 | `F32vec4 R = sqrt(F32vec4 A);` | `_mm_sqrt_ps` |
|  | 2 个双精度值 | `F64vec2 R = sqrt(F64vec2 A);` | `_mm_sqrt_pd` |
|  | 1 个浮点值 | `F32vec1 R = sqrt(F32vec1 A);` | `_mm_sqrt_ss` |
| 倒数 | 4 个浮点值 | `F32vec4 R = rcp(F32vec4 A);` | `_mm_rcp_ps` |
|  | 2 个双精度值 | `F64vec2 R = rcp(F64vec2 A);` | `_mm_rcp_pd` |
|  | 1 个浮点值 | `F32vec1 R = rcp(F32vec1 A);` | `_mm_rcp_ss` |
| 平方根倒数 | 4 个浮点值 | `F32vec4 R = rsqrt(F32vec4 A);` | `_mm_rsqrt_ps` |
|  | 2 个双精度值 | `F64vec2 R = rsqrt(F64vec2 A);` | `_mm_rsqrt_pd` |
|  | 1 个浮点值 | `F32vec1 R = rsqrt(F32vec1 A);` | `_mm_rsqrt_ss` |

<!-- ==== PAGE 514 ==== -->

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 倒数牛顿-拉弗森法 | 4 个浮点值 | `F32vec4 R = rcp_nr(F32vec4 A);` | `_mm_sub_ps` |
|  |  |  | `_mm_add_ps` |
|  |  |  | `_mm_mul_ps` |
|  |  |  | `_mm_rcp_ps` |
|  | 2 个双精度值 | `F64vec2 R = rcp_nr(F64vec2 A);` | `_mm_sub_pd` |
|  |  |  | `_mm_add_pd` |
|  |  |  | `_mm_mul_pd` |
|  |  |  | `_mm_rcp_pd` |
|  | 1 个浮点值 | `F32vec1 R = rcp_nr(F32vec1 A);` | `_mm_sub_ss` |
|  |  |  | `_mm_add_ss` |
|  |  |  | `_mm_mul_ss` |
|  |  |  | `_mm_rcp_ss` |
| 平方根倒数牛顿-拉弗森法 | 4 个浮点值 | `F32vec4 R = rsqrt_nr(F32vec4 A);` | `_mm_sub_pd` |
|  |  |  | `_mm_mul_pd` |
|  |  |  | `_mm_rsqrt_ps` |
|  | 2 个双精度值 | `F64vec2 R = rsqrt_nr(F64vec2 A);` | `_mm_sub_pd` |
|  |  |  | `_mm_mul_pd` |
|  |  |  | `_mm_rsqrt_pd` |
|  | 1 个浮点值 | `F32vec1 R = rsqrt_nr(F32vec1 A);` | `_mm_sub_ss` |
|  |  |  | `_mm_mul_ss` |
|  |  |  | `_mm_rsqrt_ss` |
| 水平相加 | 1 个浮点值 | `float f = add_horizontal(F32vec4 A);` | `_mm_add_ss` |
|  |  |  | `_mm_shuffle_ss` |
|  | 1 个双精度值 | `double d = add_horizontal(F64vec2 A);` | `_mm_add_sd` |
|  |  |  | `_mm_shuffle_sd` |

### 最小值和最大值运算符（Minimum and Maximum Operators）

- 计算 A 和 B 的两个双精度浮点值的最小值。

```cpp
F64vec2 R = simd_min(F64vec2 A, F64vec2 B)
R0 := min(A0,B0);
R1 := min(A1,B1);
```

对应内建函数：`_mm_min_pd`

- 计算 A 和 B 的四个单精度浮点值的最小值。

```cpp
F32vec4 R = simd_min(F32vec4 A, F32vec4 B)
R0 := min(A0,B0);
R1 := min(A1,B1);
R2 := min(A2,B2);
R3 := min(A3,B3);
```

对应内建函数：`_mm_min_ps`

<!-- ==== PAGE 515 ==== -->

- 计算 A 和 B 的最低单精度浮点值的最小值。

```cpp
F32vec1 R = simd_min(F32vec1 A, F32vec1 B)
R0 := min(A0,B0);
```

对应内建函数：`_mm_min_ss`

- 计算 A 和 B 的两个双精度浮点值的最大值。

```cpp
F64vec2 simd_max(F64vec2 A, F64vec2 B)
R0 := max(A0,B0);
R1 := max(A1,B1);
```

对应内建函数：`_mm_max_pd`

- 计算 A 和 B 的四个单精度浮点值的最大值。

```cpp
F32vec4 R = simd_man(F32vec4 A, F32vec4 B)
R0 := max(A0,B0);
R1 := max(A1,B1);
R2 := max(A2,B2);
R3 := max(A3,B3);
```

对应内建函数：`_mm_max_ps`

- 计算 A 和 B 的最低单精度浮点值的最大值。

```cpp
F32vec1 simd_max(F32vec1 A, F32vec1 B)
R0 := max(A0,B0);
```

对应内建函数：`_mm_max_ss`

### 逻辑运算符（Logical Operators）

下表列出了 Fvec 类的逻辑运算符及通用语法。F32vec1 类的逻辑运算符仅使用较低的 32 位。

| 位运算 | 运算符 | 通用语法 |
| --- | --- | --- |
| AND | & | `R = A & B;` |
|  | &= | `R &= A;` |
| OR | \| | `R = A \| B;` |
|  | \|= | `R \|= A;` |
| XOR | ^ | `R = A ^ B;` |
|  | ^= | `R ^= A;` |
| andnot | andnot | `R = andnot(A);` |

下表列出了标准逻辑运算符的语法及相应内建函数。请注意，F32vec1 类没有对应的标量内建函数，该类访问打包向量内建函数的较低 32 位。

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| AND | 4 个浮点值 | `F32vec4 & = F32vec4 A & F32vec4 B;` | `_mm_and_ps` |
|  |  | `F32vec4 & &= F32vec4 A;` |  |

<!-- ==== PAGE 516 ==== -->

| 运算 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A & F64vec2 B;` | `_mm_and_pd` |
|  |  | `F64vec2 R &= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A & F32vec1 B;` | `_mm_and_ps` |
|  |  | `F32vec1 R &= F32vec1 A;` |  |
| OR | 4 个浮点值 | `F32vec4 R = F32vec4 A \| F32vec4 B;` | `_mm_or_ps` |
|  |  | `F32vec4 R \|= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A \| F64vec2 B;` | `_mm_or_pd` |
|  |  | `F64vec2 R \|= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A \| F32vec1 B;` | `_mm_or_ps` |
|  |  | `F32vec1 R \|= F32vec1 A;` |  |
| XOR | 4 个浮点值 | `F32vec4 R = F32vec4 A ^ F32vec4 B;` | `_mm_xor_ps` |
|  |  | `F32vec4 R ^= F32vec4 A;` |  |
|  | 2 个双精度值 | `F64vec2 R = F64vec2 A ^ F64vec2 B;` | `_mm_xor_pd` |
|  |  | `F64vec2 R ^= F64vec2 A;` |  |
|  | 1 个浮点值 | `F32vec1 R = F32vec1 A ^ F32vec1 B;` | `_mm_xor_ps` |
|  |  | `F32vec1 R ^= F32vec1 A;` |  |
| ANDNOT | 2 个双精度值 | `F64vec2 R = andnot(F64vec2 A, F64vec2 B);` | `_mm_andnot_pd` |

### 比较运算符（Compare Operators）

本节中描述的运算符比较 A 和 B 的单精度浮点值。任意 Fvec 类的对象之间的比较返回被比较的相同类。

下表列出了 Fvec 类的比较运算符：

| 比较运算符 | 语法 |
| --- | --- |
| 相等（Equality） | cmpeq | `R = cmpeq(A, B)` |
| 不相等（Inequality） | cmpneq | `R = cmpneq(A, B)` |

<!-- ==== PAGE 517 ==== -->

| 比较运算符 | 语法 |
| --- | --- |
| 大于（Greater Than） | cmpgt | `R = cmpgt(A, B)` |
| 大于或等于（Greater Than or Equal To） | cmpge | `R = cmpge(A, B)` |
| 不大于（Not Greater Than） | cmpngt | `R = cmpngt(A, B)` |
| 不大于或等于（Not Greater Than or Equal To） | cmpnge | `R = cmpnge(A, B)` |
| 小于（Less Than） | cmplt | `R = cmplt(A, B)` |
| 小于或等于（Less Than or Equal To） | cmple | `R = cmple(A, B)` |
| 不小于（Not Less Than） | cmpnlt | `R = cmpnlt(A, B)` |
| 不小于或等于（Not Less Than or Equal To） | cmpnle | `R = cmpnle(A, B)` |

对于每个比较为真（true）的浮点值，掩码设置为 0xffffffff；比较为假（false）时设置为 0x00000000。下表显示了每个类别的比较运算符的返回值，这些运算符使用前面「返回值记法」一节中描述的语法：

| R | A | 运算符 | B | 若为真 | 若为假 | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0:= | A1 | cmp[eq \| lt \| le \| gt \| ge] | B1 | 0xffffffff | 0x000000 | X | X | X |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R1:= | A1 | cmp[eq \| lt \| le \| gt \| ge] | B2 | 0xffffffff | 0x000000 | X | X | N/A |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R2:= | A1 | cmp[eq \| lt \| le \| gt \| ge] | B3 | 0xffffffff | 0x000000 | X | N/A | N/A |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R3:= | A3 | cmp[eq \| lt \| le \| gt \| ge] | B3 | 0xffffffff | 0x000000 | X | N/A | N/A |
|  |  | cmp[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |

下表显示了比较运算符和内建函数的示例：

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 相等 | 4 个浮点值 | `F32vec4 R = cmpeq(F32vec4 A);` | `_mm_cmpeq_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpeq(F64vec2 A);` | `_mm_cmpeq_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpeq(F32vec1 A);` | `_mm_cmpeq_ss` |

<!-- ==== PAGE 518 ==== -->

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 不相等 | 4 个浮点值 | `F32vec4 R = cmpneq(F32vec4 A);` | `_mm_cmpneq_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpneq(F64vec2 A);` | `_mm_cmpneq_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpneq(F32vec1 A);` | `_mm_cmpneq_ss` |
| 大于 | 4 个浮点值 | `F32vec4 R = cmpgt(F32vec4 A);` | `_mm_cmpgt_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpgt(F64vec42 A);` | `_mm_cmpgt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpgt(F32vec1 A);` | `_mm_cmpgt_ss` |
| 大于或等于 | 4 个浮点值 | `F32vec4 R = cmpge(F32vec4 A);` | `_mm_cmpge_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpge(F64vec2 A);` | `_mm_cmpge_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpge(F32vec1 A);` | `_mm_cmpge_ss` |
| 不大于 | 4 个浮点值 | `F32vec4 R = cmpngt(F32vec4 A);` | `_mm_cmpngt_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpngt(F64vec2 A);` | `_mm_cmpngt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpngt(F32vec1 A);` | `_mm_cmpngt_ss` |
| 不大于或等于 | 4 个浮点值 | `F32vec4 R = cmpnge(F32vec4 A);` | `_mm_cmpnge_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpnge(F64vec2 A);` | `_mm_cmpnge_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpnge(F32vec1 A);` | `_mm_cmpnge_ss` |
| 小于 | 4 个浮点值 | `F32vec4 R = cmplt(F32vec4 A);` | `_mm_cmplt_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmplt(F64vec2 A);` | `_mm_cmplt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmplt(F32vec1 A);` | `_mm_cmplt_ss` |
| 小于或等于 | 4 个浮点值 | `F32vec4 R = cmple(F32vec4 A);` | `_mm_cmple_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmple(F64vec2 A);` | `_mm_cmple_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmple(F32vec1 A);` | `_mm_cmple_pd` |
| 不小于 | 4 个浮点值 | `F32vec4 R = cmpnlt(F32vec4 A);` | `_mm_cmpnlt_ps` |

<!-- ==== PAGE 519 ==== -->

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 2 个双精度值 | `F64vec2 R = cmpnlt(F64vec2 A);` | `_mm_cmpnlt_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpnlt(F32vec1 A);` | `_mm_cmpnlt_ss` |
| 不小于或等于 | 4 个浮点值 | `F32vec4 R = cmpnle(F32vec4 A);` | `_mm_cmpnle_ps` |
|  | 2 个双精度值 | `F64vec2 R = cmpnle(F64vec2 A);` | `_mm_cmpnle_pd` |
|  | 1 个浮点值 | `F32vec1 R = cmpnle(F32vec1 A);` | `_mm_cmpnle_ss` |

### Fvec 类的条件选择运算符（Conditional Select Operators for Fvec Classes）

每个条件函数都比较 A 和 B 的单精度浮点值。C 和 D 参数用于返回值。任意 Fvec 类的对象之间的比较返回相同的类。

| 条件选择运算符 | 语法 |
| --- | --- |
| 相等（Equality） | select_eq | `R = select_eq(A, B)` |
| 不相等（Inequality） | select_neq | `R = select_neq(A, B)` |
| 大于（Greater Than） | select_gt | `R = select_gt(A, B)` |
| 大于或等于（Greater Than or Equal To） | select_ge | `R = select_ge(A, B)` |
| 不大于（Not Greater Than） | select_gt | `R = select_gt(A, B)` |
| 不大于或等于（Not Greater Than or Equal To） | select_ge | `R = select_ge(A, B)` |
| 小于（Less Than） | select_lt | `R = select_lt(A, B)` |
| 小于或等于（Less Than or Equal To） | select_le | `R = select_le(A, B)` |
| 不小于（Not Less Than） | select_nlt | `R = select_nlt(A, B)` |
| 不小于或等于（Not Less Than or Equal To） | select_nle | `R = select_nle(A, B)` |

#### 条件选择运算符用法（Conditional Select Operator Usage）

对于条件选择运算符，如果比较为真，返回值存储在 C 中；如果为假，则存储在 D 中。下表使用「返回值记法」显示了每个类别的条件选择运算符的返回值映射。

| R | A | 运算符 | B | C | D | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0:= | A1 | select_[eq \| lt \| le \| gt \| ge] | B0 | C0 | D0 | X | X | X |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |

<!-- ==== PAGE 520 ==== -->

| R | A | 运算符 | B | C | D | F32vec4 | F64vec2 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1:= | A2 | select_[eq \| lt \| le \| gt \| ge] | B1 | C1 | D1 | X | X | N/A |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R2:= | A2 | select_[eq \| lt \| le \| gt \| ge] | B2 | C2 | D2 | X | N/A | N/A |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |
| R3:= | A3 | select_[eq \| lt \| le \| gt \| ge] | B3 | C3 | D3 | X | N/A | N/A |
|  |  | select_[ne \| nlt \| nle \| ngt \| nge] |  |  |  |  |  |  |

下表显示了条件选择运算及相应内建函数的示例：

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
| 相等 | 4 个浮点值 | `F32vec4 R = select_eq(F32vec4 A);` | `_mm_cmpeq_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_eq(F64vec2 A);` | `_mm_cmpeq_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_eq(F32vec1 A);` | `_mm_cmpeq_ss` |
| 不相等 | 4 个浮点值 | `F32vec4 R = select_neq(F32vec4 A);` | `_mm_cmpneq_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_neq(F64vec2 A);` | `_mm_cmpneq_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_neq(F32vec1 A);` | `_mm_cmpneq_ss` |
| 大于 | 4 个浮点值 | `F32vec4 R = select_gt(F32vec4 A);` | `_mm_cmpgt_ps` |

<!-- ==== PAGE 521 ==== -->

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 2 个双精度值 | `F64vec2 R = select_gt(F64vec2 A);` | `_mm_cmpgt_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_gt(F32vec1 A);` | `_mm_cmpgt_ss` |
| 大于或等于 | 4 个浮点值 | `F32vec1 R = select_ge(F32vec4 A);` | `_mm_cmpge_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_ge(F64vec2 A);` | `_mm_cmpge_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_ge(F32vec1 A);` | `_mm_cmpge_ss` |
| 不大于 | 4 个浮点值 | `F32vec1 R = select_ngt(F32vec4 A);` | `_mm_cmpngt_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_ngt(F64vec2 A);` | `_mm_cmpngt_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_ngt(F32vec1 A);` | `_mm_cmpngt_ss` |
| 不大于或等于 | 4 个浮点值 | `F32vec1 R = select_nge(F32vec4 A);` | `_mm_cmpnge_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_nge(F64vec2 A);` | `_mm_cmpnge_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_nge(F32vec1 A);` | `_mm_cmpnge_ss` |
| 小于 | 4 个浮点值 | `F32vec4 R = select_lt(F32vec4 A);` | `_mm_cmplt_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_lt(F64vec2 A);` | `_mm_cmplt_pd` |

<!-- ==== PAGE 522 ==== -->

| 比较 | 返回值 | 示例语法用法 | 内建函数 |
| --- | --- | --- | --- |
|  | 1 个浮点值 | `F32vec1 R = select_lt(F32vec1 A);` | `_mm_cmplt_ss` |
| 小于或等于 | 4 个浮点值 | `F32vec4 R = select_le(F32vec4 A);` | `_mm_cmple_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_le(F64vec2 A);` | `_mm_cmple_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_le(F32vec1 A);` | `_mm_cmple_ps` |
| 不小于 | 4 个浮点值 | `F32vec1 R = select_nlt(F32vec4 A);` | `_mm_cmpnlt_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_nlt(F64vec2 A);` | `_mm_cmpnlt_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_nlt(F32vec1 A);` | `_mm_cmpnlt_ss` |
| 不小于或等于 | 4 个浮点值 | `F32vec1 R = select_nle(F32vec4 A);` | `_mm_cmpnle_ps` |
|  | 2 个双精度值 | `F64vec2 R = select_nle(F64vec2 A);` | `_mm_cmpnle_pd` |
|  | 1 个浮点值 | `F32vec1 R = select_nle(F32vec1 A);` | `_mm_cmpnle_ss` |

### 缓存性支持运算符（Cacheability Support Operators）

- （非临时）存储 A 的两个双精度浮点值。需要 16 字节对齐的地址。

```cpp
void store_nta(double *p, F64vec2 A);
```

对应内建函数：`_mm_stream_pd`

- （非临时）存储 A 的四个单精度浮点值。需要 16 字节对齐的地址。

```cpp
void store_nta(float *p, F32vec4 A);
```

对应内建函数：`_mm_stream_ps`

<!-- ==== PAGE 523 ==== -->

### 调试运算（Debug Operations）

调试运算不映射到 MMX™ 技术或 Intel® 流式 SIMD 扩展的任何编译器内建函数。它们仅用于调试程序。使用这些运算可能导致性能损失，因此除调试外不应使用。

#### 输出运算（Output Operations）

- A 的两个单/双精度浮点值被放入输出缓冲区，并按以下十进制格式打印：

```cpp
cout << F64vec2 A;
"[1]:A1 [0]:A0"
```

对应内建函数：无

- A 的四个单精度浮点值被放入输出缓冲区，并按以下十进制格式打印：

```cpp
cout << F32vec4 A;
"[3]:A3 [2]:A2 [1]:A1 [0]:A0"
```

对应内建函数：无

- A 的最低单精度浮点值被放入输出缓冲区并打印。

```cpp
cout << F32vec1 A;
```

对应内建函数：无

#### 元素访问运算（Element Access Operations）

- `double d = F64vec2 A[int i]`

在不修改相应浮点值的情况下读取 A 的两个双精度浮点值之一。i 的允许值为 0 和 1。例如：

```cpp
double d = F64vec2 A[1];
```

如果启用了 DEBUG 且 i 不是允许值（0 或 1）之一，将打印一条诊断信息并中止程序。对应内建函数：无

- `float f = F32vec4 A[int i]`

在不修改相应浮点值的情况下读取 A 的四个单精度浮点值之一。i 的允许值为 0、1、2 和 3。例如：

```cpp
float f = F32vec4 A[2];
```

如果启用了 DEBUG 且 i 不是允许值（0-3）之一，将打印一条诊断信息并中止程序。

对应内建函数：无

#### 元素赋值运算（Element Assignment Operations）

- `F64vec4 A[int i] = double d;`

修改 A 的两个双精度浮点值之一。int i 的允许值为 0 和 1。例如：

```cpp
F32vec4 A[1] = double d;
F32vec4 A[int i] = float f;
```

<!-- ==== PAGE 524 ==== -->

- 修改 A 的四个单精度浮点值之一。int i 的允许值为 0、1、2 和 3。例如：

```cpp
F32vec4 A[3] = float f;
```

如果启用了 DEBUG 且 int i 不是允许值（0-3）之一，将打印一条诊断信息并中止程序。

对应内建函数：无。

#### 加载和存储运算符（Load and Store Operators）

- 加载两个双精度浮点值，将其复制到 A 的两个浮点值中。不假定对齐。

```cpp
void loadu(F64vec2 A, double *p)
```

对应内建函数：`_mm_loadu_pd`

- 存储 A 的两个双精度浮点值。不假定对齐。

```cpp
void storeu(float *p, F64vec2 A);
```

对应内建函数：`_mm_storeu_pd`

- 加载四个单精度浮点值，将其复制到 A 的四个浮点值中。不假定对齐。

```cpp
void loadu(F32vec4 A, double *p)
```

对应内建函数：`_mm_loadu_ps`

- 存储 A 的四个单精度浮点值。不假定对齐。

```cpp
void storeu(float *p, F32vec4 A);
```

对应内建函数：`_mm_storeu_ps`

#### 解包运算符（Unpack Operators）

- 选择并交错 A 和 B 中较低的双精度浮点值。

```cpp
F64vec2 R = unpack_low(F64vec2 A, F64vec2 B);
```

对应内建函数：`_mm_unpacklo_pd(a, b)`

- 选择并交错 A 和 B 中较高的双精度浮点值。

```cpp
F64vec2 R = unpack_high(F64vec2 A, F64vec2 B);
```

对应内建函数：`_mm_unpackhi_pd(a, b)`

- 选择并交错 A 和 B 中较低的两个单精度浮点值。

```cpp
F32vec4 R = unpack_low(F32vec4 A, F32vec4 B);
```

对应内建函数：`_mm_unpacklo_ps(a, b)`

- 选择并交错 A 和 B 中较高的两个单精度浮点值。

```cpp
F32vec4 R = unpack_high(F32vec4 A F32vec4 B);
```

对应内建函数：`_mm_unpackhi_ps(a, b)`

<!-- ==== PAGE 525 ==== -->

#### 移动掩码运算符（Move Mask Operators）

- 从 A 的两个双精度浮点值的最高有效位创建一个 2 位掩码，如下所示：

```cpp
int i = move_mask(F64vec2 A)
i := sign(a1)<<1 | sign(a0)<<0
```

对应内建函数：`_mm_movemask_pd`

- 从 A 的四个单精度浮点值的最高有效位创建一个 4 位掩码，如下所示：

```cpp
int i = move_mask(F32vec4 A)
i := sign(a3)<<3 | sign(a2)<<2 | sign(a1)<<1 | sign(a0)<<0
```

对应内建函数：`_mm_movemask_ps`

## 类快速参考（Classes Quick Reference）

本附录包含列出执行各种 SIMD 运算的运算符、执行这些运算的相应内建函数以及实现这些运算的类的表格。此处列出的类属于 Intel® C++ 类库的 SIMD 运算部分。

在下表中：

- N/A 表示该运算符未在特定类中实现。例如，在「逻辑运算」表中，Andnot 运算符未在 F32vec4 和 F32vec1 类中实现。
- Classes（类）列下的所有其他条目表示这些运算符已在那些特定类中实现，且 Classes 列下的条目提供了相应内建函数的后缀。例如，考虑「算术运算：第 1 部分」表，其中相应的内建函数为 `_mm_add_[x]`，条目 epi16 位于 I16vec8 列下。这意味着 I16vec8 类实现了加法运算符，且相应内建函数为 `_mm_add_epi16`。

### 逻辑运算（Logical Operations）

| 运算符 | 对应内建函数 | I128vec1, I64vec2, I32vec4, I16vec8, I8vec16 | I64vec1, I32vec2, I16vec4, I8vec8 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- |
| &, &= | `_mm_and_[x]` | si128 | si64 | pd | ps | ps |
| \|, \|= | `_mm_or_[x]` | si128 | si64 | pd | ps | ps |
| ^, ^= | `_mm_xor_[x]` | si128 | si64 | pd | ps | ps |
| Andnot | `_mm_andnot_[x]` | si128 | si64 | pd | N/A | N/A |

### 算术运算：第 1 部分（Arithmetic Operations Part 1）

<!-- ==== PAGE 526 ==== -->

| 运算符 | 对应内建函数 | I64vec2 | I32vec4 | I16vec8 | I8vec16 |
| --- | --- | --- | --- | --- | --- |
| +, += | `_mm_add_[x]` | epi64 | epi32 | epi16 | epi8 |
| -, -= | `_mm_sub_[x]` | epi64 | epi32 | epi16 | epi8 |
| *, *= | `_mm_mullo_[x]` | N/A | N/A | epi16 | N/A |
| /, /= | `_mm_div_[x]` | N/A | N/A | N/A | N/A |
| mul_high | `_mm_mulhi_[x]` | N/A | N/A | epi16 | N/A |
| mul_add | `_mm_madd_[x]` | N/A | N/A | epi16 | N/A |
| sqrt | `_mm_sqrt_[x]` | N/A | N/A | N/A | N/A |
| rcp | `_mm_rcp_[x]` | N/A | N/A | N/A | N/A |
| rcp_nr | `_mm_rcp_[x]` `_mm_add_[x]` `_mm_sub_[x]` `_mm_mul_[x]` | N/A | N/A | N/A | N/A |
| rsqrt | `_mm_rsqrt_[x]` | N/A | N/A | N/A | N/A |
| rsqrt_nr | `_mm_rsqrt_[x]` `_mm_sub_[x]` `_mm_mul_[x]` | N/A | N/A | N/A | N/A |

### 第 2 部分（Part 2）

| 运算符 | 对应内建函数 | I32vec2 | I16vec4 | I8vec8 | F64vec2 | F32vec4 | F32vec1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| +, += | `_mm_add_[x]` | pi32 | pi16 | pi8 | pd | ps | ss |
| -, -= | `_mm_sub_[x]` | pi32 | pi16 | pi8 | pd | ps | ss |
| *, *= | `_mm_mullo_[x]` | N/A | pi16 | N/A | pd | ps | ss |
| /, /= | `_mm_div_[x]` | N/A | N/A | N/A | pd | ps | ss |
| mul_high | `_mm_mulhi_[x]` | N/A | pi16 | N/A | N/A | N/A | N/A |
| mul_add | `_mm_madd_[x]` | N/A | pi16 | N/A | N/A | N/A | N/A |
| sqrt | `_mm_sqrt_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rcp | `_mm_rcp_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rcp_nr | `_mm_rcp_[x]` `_mm_add_[x]` `_mm_sub_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rsqrt | `_mm_rsqrt_[x]` | N/A | N/A | N/A | pd | ps | ss |
| rsqrt_nr | `_mm_rsqrt_[x]` `_mm_sub_[x]` `_mm_mul_[x]` | N/A | N/A | N/A | pd | ps | ss |
