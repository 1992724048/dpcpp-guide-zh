<!-- ==== PAGE 917 ==== -->

**sinh**

特殊值：

| 参数 x | 结果 sinh(x) |
| --- | --- |
| x > +OVFL | +∞ |
| x < -OVFL | -∞ |
| +/-∞ | +/-∞ |

注意：OVFL 为上溢阈值，OVFL = log(MAX) + log(2)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

sinh(x) = ( exp(x) - exp(-x) ) / 2

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::sinh ( float x );
double      sycl::ext::intel::math::sinh ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::sinh ( float x );
double      sycl::ext::intel::math::ha::sinh ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::sinh ( float x );
double      sycl::ext::intel::math::la::sinh ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::sinh ( float x );
```

**tanh**

说明：tanh(x) 函数返回 x 的双曲正切值。

特殊值：

| 参数 x | 结果 tanh(x) |
| --- | --- |
| +/-0 | +/-0 |
| +/-∞ | +/-1 |

有用的恒等式：

tanh(x) = ( exp(x) - exp(-x) ) / ( exp(x) + exp(-x) )

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::tanh ( float x );
double      sycl::ext::intel::math::tanh ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::tanh ( float x );
double      sycl::ext::intel::math::ha::tanh ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::tanh ( float x );
double      sycl::ext::intel::math::la::tanh ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::tanh ( float x );
```

<!-- ==== PAGE 918 ==== -->

## IMF 设备库指数函数

IMF 设备库支持以下指数函数：

**exp**

说明：exp(x) 函数返回以 e（欧拉数，约等于 2.7182818）为底、x 为指数的幂：e^x。

特殊值：

| 参数 x | 结果 exp(x) |
| --- | --- |
| -∞ | +0 |
| x < -OVFL | +0 |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为溢出/下溢阈值。OVFL = log(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

exp(x) = 2 · tanh( x/2 )/(1 - tanh( x/2 )) + 1

exp(x) = cosh(x) + sinh(x)

exp(x) = exp2( log2(e)·x )>

exp(x) = exp10( log10(e)·x )>

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::exp ( sycl::half x );
float       sycl::ext::intel::math::exp ( float x );
double      sycl::ext::intel::math::exp ( double x );
```
- **高精度（HA）：**
```c
sycl::half  sycl::ext::intel::math::ha::exp ( sycl::half x );
float       sycl::ext::intel::math::ha::exp ( float x );
double      sycl::ext::intel::math::ha::exp ( double x );
```
- **低精度（LA）：**
```c
sycl::half  sycl::ext::intel::math::la::exp ( sycl::half x );
double      sycl::ext::intel::math::la::exp ( double x );
```
- **增强性能：**
```c
sycl::half  sycl::ext::intel::math::ep::exp ( sycl::half x );
double      sycl::ext::intel::math::ep::exp ( double x );
```

**exp10**

说明：exp10(x) 函数返回以 10 为底、x 为指数的幂：10^x。

特殊值：

| 参数 x | 结果 exp10(x) |
| --- | --- |
| -∞ | +0 |
| x < -OVFL | +0 |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

<!-- ==== PAGE 919 ==== -->

注意：OVFL 为溢出/下溢阈值。OVFL = log10(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

exp10(x) = exp( log(10)·x )

exp10(x) = exp2( log2(10)·x )

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::exp10 ( float x );
double      sycl::ext::intel::math::exp10 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::exp10 ( float x );
double      sycl::ext::intel::math::ha::exp10 ( double x );
```
- **低精度（LA）：**
```c
double      sycl::ext::intel::math::la::exp10 ( double x );
```
- **增强性能：**
```c
double      sycl::ext::intel::math::ep::exp10 ( double x );
```

**exp2**

说明：exp2(x) 函数返回以 2 为底、x 为指数的幂：2^x。

特殊值：

| 参数 x | 结果 exp2(x) |
| --- | --- |
| -∞ | +0 |
| x < -OVFL | +0 |
| +/-0 | +1 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为溢出/下溢阈值。OVFL = log2(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

exp2(x) = exp( log(2)·x )

exp2(x) = exp10( log10(2)·x )

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::exp2 ( sycl::half x );
float       sycl::ext::intel::math::exp2 ( float x );
double      sycl::ext::intel::math::exp2 ( double x );
```

<!-- ==== PAGE 920 ==== -->

- **高精度（HA）：**

```c
float       sycl::ext::intel::math::ha::exp2 ( float x );
double      sycl::ext::intel::math::ha::exp2 ( double x );
```
- **低精度（LA）：**
```c
double      sycl::ext::intel::math::la::exp2 ( double x );
```
- **增强性能：**
```c
double      sycl::ext::intel::math::ep::exp2 ( double x );
```

**expm1**

说明：expm1(x) 函数返回以 e（欧拉数，约等于 2.7182818）为底、x 为指数再减 1 的幂：e^x-1。

expm1(x) 的值在小 x 情况下比 exp(x)-1.0 更精确，并且不会产生下溢。该函数在金融计算中特别有用，例如小额日利率场景，其中 (1+x)^n-1 可通过 expm1( n·log1p(x) ) 计算。

特殊值：

| 参数 x | 结果 expm1(x) |
| --- | --- |
| -∞ | -1 |
| +/-0 | +0 |
| x > +OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为上溢阈值。OVFL = log(MAX)，其中 MAX 为给定精度下的最大浮点规格化数。

有用的恒等式：

expm1(x) = exp(x) - 1

expm1(x) = 2 · tanh( x/2 )/(1 - tanh( x/2 ))

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::expm1 ( float x );
double      sycl::ext::intel::math::expm1 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::expm1 ( float x );
double      sycl::ext::intel::math::ha::expm1 ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::expm1 ( float x );
double      sycl::ext::intel::math::la::expm1 ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::expm1 ( float x );
double      sycl::ext::intel::math::ep::expm1 ( double x );
```

## IMF 设备库对数函数

IMF 设备库支持以下对数函数：

<!-- ==== PAGE 921 ==== -->

**ilogb**

说明：ilogb(x) 函数以有符号整数值的形式返回 x 的以 2 为底的无偏指数。

特殊值：

| 参数 x | 结果 ilogb(x) |
| --- | --- |
| +/-0 | INT_MIN |
| +/-∞ | INT_MAX |
| S/QNAN | INT_MIN |

注意：INT_MIN 和 INT_MAX 分别为有符号整数的最小值和最大值。

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::ilogb ( float x );
int       sycl::ext::intel::math::ilogb ( double x );
```

**log**

说明：log(x) 函数返回 x 的自然对数。

特殊值：

| 参数 x | 结果 log(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +∞ |

有用的恒等式：

log(x) = log2(x) / log2(e)

log(x) = log10(x) / log10(e)

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::log ( sycl::half x );
float       sycl::ext::intel::math::log ( float x );
double      sycl::ext::intel::math::log ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log ( float x );
double      sycl::ext::intel::math::ha::log ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log ( float x );
double      sycl::ext::intel::math::la::log ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log ( float x );
double      sycl::ext::intel::math::ep::log ( double x );
```

**log10**

说明：log10(x) 函数返回 x 的以 10 为底的对数。

<!-- ==== PAGE 922 ==== -->

特殊值：

| 参数 x | 结果 log10(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +∞ |

有用的恒等式：

log10(x) = log2(x) / log2(10)

log10(x) = log(x) / log(10)

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::log10 ( sycl::half x );
float       sycl::ext::intel::math::log10 ( float x );
double      sycl::ext::intel::math::log10 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log10 ( float x );
double      sycl::ext::intel::math::ha::log10 ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log10 ( float x );
double      sycl::ext::intel::math::la::log10 ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log10 ( float x );
```

**log1p**

说明：log1p(x) 函数返回 x+1 的自然对数：log(x + 1)。

如果 x 接近零，当 (x + 1) 的结果在目标浮点精度下可能被舍入为 1 时，该函数比表达式 log(x + 1) 更精确。log1p(x) 函数在金融计算中特别有用，例如小额日利率场景，其中 (1+x)^n-1 可通过 expm1( n·log1p(x) ) 计算。

特殊值：

| 参数 x | 结果 log1p(x) |
| --- | --- |
| -∞ | QNAN |
| x < -1 | QNAN |
| -1 | -∞ |
| +/-0 | +/-0 |
| +∞ | +∞ |

有用的恒等式：

log1p(x) = log(x+1)，但 |x| 接近零时除外

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::log1p ( float x );
double      sycl::ext::intel::math::log1p ( double x );
```

<!-- ==== PAGE 923 ==== -->

- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log1p ( float x );
double      sycl::ext::intel::math::ha::log1p ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log1p ( float x );
double      sycl::ext::intel::math::la::log1p ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log1p ( float x );
```

**log2**

说明：log2(x) 函数返回 x 的以 2 为底的对数。

特殊值：

| 参数 x | 结果 log2(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +∞ |

有用的恒等式：

log2(x) = log10(x) / log10(2)

log2(x) = log(x) / log(2)

调用接口：

- **默认精度：**
```c
sycl::half  sycl::ext::intel::math::log2 ( sycl::half x );
float       sycl::ext::intel::math::log2 ( float x );
double      sycl::ext::intel::math::log2 ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::log2 ( float x );
double      sycl::ext::intel::math::ha::log2 ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::log2 ( float x );
double      sycl::ext::intel::math::la::log2 ( double x );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::log2 ( float x );
```

**logb**

说明：logb(x) 函数以浮点值的形式返回 x 的无偏、与基数无关的有符号指数。

特殊值：

| 参数 x | 结果 logb(x) |
| --- | --- |
| -∞ | +∞ |
| +/-0 | -∞ |
| +∞ | +∞ |

<!-- ==== PAGE 924 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::logb ( float x );
double      sycl::ext::intel::math::logb ( double x );
```

## IMF 设备库幂函数

IMF 设备库支持以下幂函数和逆幂函数：

**cbrt**

说明：cbrt(x) 内联函数返回 x 的立方根：x^(1/3)。

该函数不等价于 pow(x, 1.0/3.0)，因为有理数 1/3 不等于浮点数 1.0/3.0。cbrt(x) 通常比 pow(x, 1.0/3.0) 给出的结果更精确。

特殊值：

| 参数 x | 结果 cbrt(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| +/-0 | +/-0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cbrt ( float x );
double      sycl::ext::intel::math::cbrt ( double x );
```

**hypot**

说明：hypot(y, x) 返回两个元素平方和的平方根：sqrt( x^2 + y^2 )。

该函数计算两条边长度分别为 x 和 y 的直角三角形斜边的长度，且不会产生不当的溢出或下溢。

特殊值：

| 参数 x | 参数 y | 结果 hypot(x,y) |
| --- | --- | --- |
| +/-0 | +/-0 | +0 |
| +/-∞ | 任意 y | +∞ |
| 任意 x | +/-∞ | +∞ |

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::hypot ( float x, float y );
double      sycl::ext::intel::math::hypot ( double x, double y );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::hypot ( float x, float y );
double      sycl::ext::intel::math::ha::hypot ( double x, double y );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::hypot ( float x, float y );
double      sycl::ext::intel::math::la::hypot ( double x, double y );
```

**inv**

说明：inv(x) 内联函数返回 x 的倒数：1/x。

<!-- ==== PAGE 925 ==== -->

特殊值：

| 参数 x | 结果 inv(x) |
| --- | --- |
| +/-0 | +/-∞ |
| +/-∞ | +/-0 |

注意：内联函数 inv 的特殊值处理规则可能受 -f[no-]fast-math 编译器开关的影响。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::inv ( float x );
double      sycl::ext::intel::math::inv ( double x );
```

**norm**

说明：norm(dim, x) 函数返回任意数量坐标平方和的平方根：sqrt( x[0]^2 + x[1]^2 + ... + x[dim-1]^2 )。

该函数计算 dim 维向量的长度，其维度作为参数传入，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x[i] | 结果 norm(dim, x) |
| --- | --- |
| +/-∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::norm ( int dim, float* x );
double      sycl::ext::intel::math::norm ( int dim, double* x );
```

**norm3d**

说明：norm3d(x, y, z) 函数返回三个坐标平方和的平方根：sqrt( x^2 + y^2 + z^2 )。

该函数计算 3 维向量的长度，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x,y,z | 结果 norm3d(x,y,z) |
| --- | --- |
| +/-∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::norm3d ( float x, float y, float z );
double      sycl::ext::intel::math::norm3d ( double x, double y, double z );
```

**norm4d**

说明：norm4d(w, x, y, z) 函数返回四个坐标平方和的平方根：sqrt( x^2 + x^2 + y^2 + z^2 )。

该函数计算 4 维向量的长度，且不会产生不当的溢出或下溢。

<!-- ==== PAGE 926 ==== -->

特殊值：

| 任意 w,x,y,z | 结果 norm4d(w,x,y,z) |
| --- | --- |
| +/-∞ | +∞ |

| +/-∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::norm4d ( float w, float x, float y, float z );
double      sycl::ext::intel::math::norm4d ( double w, double x, double y, double z );
```

**pow**

说明：pow(x, y) 返回 x 的 y 次幂：x^y。

特殊值：

| 参数 x | 参数 y | 结果 pow(x,y) |
| --- | --- | --- |
| -∞ | +∞ | +∞ |
| -∞ | -∞ | +0 |
| -∞ | 负奇数 | -0 |
| -∞ | 负偶数 | +0 |
| -∞ | 负非整数 | +0 |
| -∞ | 正奇数 | -∞ |
| -∞ | 正偶数 | +∞ |
| -∞ | 正非整数 | +∞ |
| -∞ | +/-0 | +1 |
| -1 | +/-∞ | +1 |
| x < +0 | 非整数 | QNAN |
| -0 | 负非整数 | +∞ |
| +/-0 | 负奇数 | +/-∞ |
| +/-0 | 负偶数 | +∞ |
| +/-0 | 正偶数 | +0 |
| +/-0 | 正非整数 | +0 |
| +/-0 | +∞ | +0 |
| +/-0 | 正奇数 | +/-0 |
| +/-0 | -∞ | +∞ |
| +/-0 | -0 | +1 |
| +/-0 | +0 | +1 |
| \|x\| < 1 | -∞ | +∞ |
| \|x\| < 1 | +∞ | +0 |
| +1 | 任意 y | +1 |
| +1 | +/-0 | +1 |
| +1 | +/-∞ | +1 |
| +1 | S/QNAN | +1 |
| \|x\| > 1 | -∞ | +0 |
| \|x\| > 1 | +∞ | +∞ |
| +∞ | +/-0 | +1 |
| +∞ | y < +0 | +0 |
| +∞ | y > +0 | +∞ |
| +∞ | -∞ | +0 |
| +∞ | +∞ | +∞ |

<!-- ==== PAGE 927 ==== -->

有用的恒等式：

pow(x, y) = exp( y·log(x) )，该式在低精度下使用，且特殊值处理可能不完全合规。

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::pow ( float x, float y );
double      sycl::ext::intel::math::pow ( double x, double y );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::pow ( float x, float y );
double      sycl::ext::intel::math::ha::pow ( double x, double y );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::pow ( float x, float y );
double      sycl::ext::intel::math::la::pow ( double x, double y );
```
- **增强性能：**
```c
float       sycl::ext::intel::math::ep::pow ( float x, float y );
```

**powi**

说明：powi(y, n) 返回 x 的 n 次整数幂：x^n。

特殊值：

| 参数 x | 参数 n | 结果 powi(x,n) |
| --- | --- | --- |
| -∞ | 负奇数 | -0 |
| -∞ | 负偶数 | +0 |
| -∞ | 正奇数 | -∞ |
| -∞ | 正偶数 | +∞ |
| -∞ | 0 | +1 |
| +/-0 | 负奇数 | +/-∞ |
| +/-0 | 负偶数 | +∞ |
| +/-0 | 正偶数 | +0 |
| +/-0 | 正奇数 | +/-0 |
| +/-0 | 0 | +1 |
| +1 | 任意 n | +1 |
| +1 | 0 | +1 |
| +∞ | 0 | +1 |
| +∞ | n < 0 | +0 |
| +∞ | n > 0 | +∞ |
| 任意 x | 0 | +1 |
| S/QNAN | 0 | +1 |

<!-- ==== PAGE 928 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::powi ( float x, int n );
double      sycl::ext::intel::math::powi ( double x, int n );
```

**rcbrt**

说明：rcbrt(x) 内联函数返回 x 的立方根倒数：x^(-1/3)。

该函数不等价于 pow(x, -1.0/3.0)，因为有理数 -1/3 不等于浮点数 -1.0/3.0。rcbrt(x) 通常比 pow(x, -1.0/3.0) 给出的结果更精确。

特殊值：

| 参数 x | 结果 rcbrt(x) |
| --- | --- |
| +/-0 | +/-∞ |
| +/-∞ | +/-0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rcbrt ( float x );
double      sycl::ext::intel::math::rcbrt ( double x );
```

**rhypot**

说明：rhypot(y, x) 返回两个元素平方和之和的平方根倒数：1 / sqrt( x^2 + y^2 )。

该函数计算两条边长度分别为 x 和 y 的直角三角形斜边长度的倒数，即 1.0 除以斜边长度，且不会产生不当的溢出或下溢。

特殊值：

| 参数 x | 参数 y | 结果 rhypot(x,y) |
| --- | --- | --- |
| +/-0 | +/-0 | +∞ |
| +/-∞ | 任意 y | +0 |
| 任意 x | +/-∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rhypot ( float x, float y );
double      sycl::ext::intel::math::rhypot ( double x, double y );
```

**rnorm**

说明：rnorm(dim, x) 函数返回任意数量坐标平方和之和的平方根倒数：1 / sqrt( x[0]^2 + x[1]^2 + ... + x[dim-1]^2 )。

该函数计算 dim 维向量长度的倒数，其维度作为参数传入，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x[i] | 结果 rnorm(dim, x) |
| --- | --- |
| +/-∞ | +0 |

<!-- ==== PAGE 929 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rnorm ( int dim, float* x );
double      sycl::ext::intel::math::rnorm ( int dim, double* x );
```

**rnorm3d**

说明：rnorm3d(x, y, z) 函数返回三个坐标平方和之和的平方根倒数：1 / sqrt( x^2 + y^2 + z^2 )。

该函数计算 3 维向量长度的倒数，且不会产生不当的溢出或下溢。

特殊值：

| 任意 x,y,z | 结果 rnorm3d(x,y,z) |
| --- | --- |
| +/-∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rnorm3d ( float x, float y, float z );
double      sycl::ext::intel::math::rnorm3d ( double x, double y, double z );
```

**rnorm4d**

说明：rnorm4d(w, x, y, z) 函数返回四个坐标平方和之和的平方根倒数：1 / sqrt( w^2 + x^2 + y^2 + z^2 )。

该函数计算 4 维向量长度的倒数，且不会产生不当的溢出或下溢。

特殊值：

| 任意 w,x,y,z | 结果 rnorm4d(w,x,y,z) |
| --- | --- |
| +/-∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rnorm4d ( float w, float x, float y, float z );
double      sycl::ext::intel::math::rnorm4d ( double w, double x, double y, double z );
```

**rsqrt**

说明：rsqrt(x) 内联函数返回 x 的平方根倒数：x^(-1/2)。

特殊值：

| 参数 x | 结果 rsqrt(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | +/-∞ |
| +∞ | +0 |

注意：内联函数 rsqrt 的特殊值处理规则可能受 -f[no-]fast-math 编译器开关的影响。

<!-- ==== PAGE 930 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rsqrt ( float x );
double      sycl::ext::intel::math::rsqrt ( double x );
```

**sqrt**

说明：sqrt(x) 内联函数返回 x 的平方根：x^(1/2)。

特殊值：

| 参数 x | 结果 sqrt(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | +/-0 |
| +∞ | +∞ |

注意：内联函数 sqrt 的特殊值处理规则可能受 -f[no-]fast-math 编译器开关的影响。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::sqrt ( float x );
double      sycl::ext::intel::math::sqrt ( double x );
```

## IMF 设备库特殊函数

IMF 设备库支持以下特殊函数及其反函数：

**cdfnorm**

说明：cdfnorm(x) 函数返回 x 的累积正态分布函数值。

该函数在计算金融的蒙特卡洛应用中非常有用。

特殊值：

| 参数 x | 结果 cdfnorm(x) |
| --- | --- |
| -∞ | +0 |
| x < UDFL | +0 |
| +∞ | +1 |

注意：UDFL 为下溢阈值。UDFL 在 float 精度下约为 -14.2，在 double 精度下约为 -38.5。

有用的恒等式：

cdfnorm(x) = 1/2 · ( 1 + erf( x/sqrt(2) ) )

cdfnorm(x) = 1 - 1/2 · erfc( x/sqrt(2) )

<!-- ==== PAGE 931 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cdfnorm ( float x );
double      sycl::ext::intel::math::cdfnorm ( double x );
// 同一函数对应的 CUDA 专用命名
float       sycl::ext::intel::math::cdfnorm ( float x );
double      sycl::ext::intel::math::cdfnorm ( double x );
```

**cdfnorminv**

说明：cdfnorminv(x) 函数返回 x 的逆累积正态分布函数值。

该函数在计算金融的蒙特卡洛应用中非常有用。

特殊值：

| 参数 x | 结果 cdfnorminv(x) |
| --- | --- |
| -∞ | QNAN |
| x < -0 | QNAN |
| +/-0 | -∞ |
| +0.5 | +0 |
| +1 | +∞ |
| x > +1 | QNAN |
| +∞ | QNAN |

有用的恒等式：

cdfnorminv(x) = sqrt(2) · erfinv( 2·x - 1 )

cdfnorminv(x) = sqrt(2) · erfcinv( 2 - 2·x )

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cdfnorminv ( float x );
double      sycl::ext::intel::math::cdfnorminv ( double x );
// 同一函数对应的 CUDA 专用命名
float       sycl::ext::intel::math::normcdfinv ( float x );
double      sycl::ext::intel::math::normcdfinv ( double x );
```

**cyl_bessel_i0**

说明：cyl_bessel_i0(x) 函数针对输入参数 x 返回 0 阶常规修正圆柱贝塞尔函数值。

特殊值：

| 参数 x | 结果 cyl_bessel_i0(x) |
| --- | --- |
| -∞ | +∞ |
| +/-0 | +1 |
| +∞ | +∞ |

<!-- ==== PAGE 932 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cyl_bessel_i0 ( float x );
double      sycl::ext::intel::math::cyl_bessel_i0 ( double x );
```

**cyl_bessel_i1**

说明：cyl_bessel_i1(x) 函数针对输入参数 x 返回 1 阶常规修正圆柱贝塞尔函数值。

特殊值：

| 参数 x | 结果 cyl_bessel_i1(x) |
| --- | --- |
| -∞ | -∞ |
| +/-0 | +/-0 |
| +∞ | +∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::cyl_bessel_i1 ( float x );
double      sycl::ext::intel::math::cyl_bessel_i1 ( double x );
```

**erf**

说明：erf(x) 函数返回 x 的误差函数值。

特殊值：

| 参数 x | 结果 erf(x) |
| --- | --- |
| -∞ | -1 |
| +∞ | +1 |

有用的恒等式：

erf(x) = 1 - erfc(x)

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::erf ( float x );
double      sycl::ext::intel::math::erf ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::erf ( float x );
double      sycl::ext::intel::math::ha::erf ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::erf ( float x );
double      sycl::ext::intel::math::la::erf ( double x );
```

<!-- ==== PAGE 933 ==== -->

- **增强性能：**
```c
float       sycl::ext::intel::math::ep::erf ( float x );
double      sycl::ext::intel::math::ep::erf ( double x );
```

**erfc**

说明：erfc(x) 函数返回 x 的余误差函数值：1 - erf(x)。

当 erf(x) 接近 1 时，该函数可用于获得更高的精度。

特殊值：

| 参数 x | 结果 erfc(x) |
| --- | --- |
| -∞ | +2 |
| x > UDFL | +0 |
| +∞ | +0 |

注意：UDFL 为下溢阈值。UDFL 在 float 精度下约为 9.2，在 double 精度下约为 26.6。

有用的恒等式：

erfc(x) = 1 - erf(x)

调用接口：

- **默认精度：**
```c
float       sycl::ext::intel::math::erfc ( float x );
double      sycl::ext::intel::math::erfc ( double x );
```
- **高精度（HA）：**
```c
float       sycl::ext::intel::math::ha::erfc ( float x );
double      sycl::ext::intel::math::ha::erfc ( double x );
```
- **低精度（LA）：**
```c
float       sycl::ext::intel::math::la::erfc ( float x );
double      sycl::ext::intel::math::la::erfc ( double x );
```

**erfcinv**

说明：erfcinv(x) 函数返回 x 的逆余误差函数值：erfinv(1-x)。

逆余误差函数与正态累积分布密切相关，因此在计算金融的蒙特卡洛应用中非常有用。当 x 接近 1 时，可使用 erfcinv(x) 函数替代包含 erfinv(1-x) 的表达式以获得更高的精度。

特殊值：

| 参数 x | 结果 erfcinv(x) |
| --- | --- |
| -∞ | QNAN |
| x < -0 | QNAN |
| +/-0 | +∞ |
| +1 | +0 |
| +2 | -∞ |

<!-- ==== PAGE 934 ==== -->

| 参数 x | 结果 erfcinv(x) |
| --- | --- |
| x > +0 | QNAN |
| +∞ | QNAN |

有用的恒等式：

erfcinv(x) = erfinv(1-x)

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::erfcinv ( float x );
double      sycl::ext::intel::math::erfcinv ( double x );
```

**erfcx**

说明：erfcx(x) 函数返回 x 的缩放余误差函数值：exp(x^2)·erfc(x)。

该计算序列出现在物理学和化学的扩散问题中，可用于避免分别计算 exp(x^2) 和 erfc(x) 时出现的下溢和上溢错误。

特殊值：

| 参数 x | 结果 erfcx(x) |
| --- | --- |
| -∞ | +∞ |
| +∞ | +0 |

有用的恒等式：

erfcx(x) ~ (1/sqrt(π))/x，对于大的 x

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::erfcx ( float x );
double      sycl::ext::intel::math::erfcx ( double x );
```

**erfinv**

说明：erfinv(x) 函数返回 x 的逆误差函数值。

逆误差函数与正态累积分布密切相关，因此在计算金融的蒙特卡洛应用中非常有用。

特殊值：

| 参数 x | 结果 erfinv(x) |
| --- | --- |
| -∞ | QNAN |
| +/-0 | +/-0 |
| +/-1 | +/-∞ |
| \|x\| > 1 | QNAN |
| +∞ | QNAN |

有用的恒等式：

erfinv(x) = erfcinv(1-x)

<!-- ==== PAGE 935 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::erfinv ( float x );
double      sycl::ext::intel::math::erfinv ( double x );
```

**j0**

说明：j0(x) 函数针对输入参数 x 返回 0 阶第一类贝塞尔函数值。

特殊值：

| 参数 x | 结果 j0(x) |
| --- | --- |
| -∞ | +0 |
| +/-0 | +1 |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::j0 ( float x );
double      sycl::ext::intel::math::j0 ( double x );
```

**j1**

说明：j1(x) 函数针对输入参数 x 返回 1 阶第一类贝塞尔函数值。

特殊值：

| 参数 x | 结果 j1(x) |
| --- | --- |
| -∞ | +0 |
| +/-0 | +/-0 |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::j1 ( float x );
double      sycl::ext::intel::math::j1 ( double x );
```

**jn**

说明：jn(n,x) 函数针对输入参数 x 返回给定阶数 n 的第一类贝塞尔函数值。

<!-- ==== PAGE 936 ==== -->

特殊值：

| 参数 n | 参数 x | 结果 jn(n,x) |
| --- | --- | --- |
| 任意 | -∞ | +0 |
| 0 | +/-0 | +1 |
| n >= 1 | +/-0 | +/-0 |
| 任意 | +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::jn ( int n, float x );
double      sycl::ext::intel::math::jn ( int n, double x );
```

**lgamma**

说明：lgamma(x) 函数返回伽马函数绝对值的自然对数值：log( |tgamma(x)| )。

特殊值：

| 参数 x | 结果 lgamma(x) |
| --- | --- |
| -∞ | +∞ |
| 负整数 | +∞ |
| +/-0 | +∞ |
| +1 | +0 |
| +2 | +0 |
| +∞ | +∞ |

有用的恒等式：

lgamma(x) = log(|tgamma(x)|)，精度较低，且受 tgamma 中溢出的影响

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::lgamma ( float x );
double      sycl::ext::intel::math::lgamma ( double x );
```

**tgamma**

说明：tgamma(x) 函数返回 x 的伽马函数值。

特殊值：

| 参数 x | 结果 tgamma(x) |
| --- | --- |
| -∞ | QNAN |
| 负整数 | QNAN |
| +/-0 | +/-∞ |
| x > OVFL | +∞ |
| +∞ | +∞ |

注意：OVFL 为上溢阈值。OVFL 在 float 精度下约为 35.1，在 double 精度下约为 171.7。

<!-- ==== PAGE 937 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::tgamma ( float x );
double      sycl::ext::intel::math::tgamma ( double x );
```

**y0**

说明：y0(x) 函数针对输入参数 x 返回 0 阶第二类贝塞尔函数值。

特殊值：

| 参数 x | 结果 y0(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::y0 ( float x );
double      sycl::ext::intel::math::y0 ( double x );
```

**y1**

说明：y1(x) 函数针对输入参数 x 返回 1 阶第二类贝塞尔函数值。

特殊值：

| 参数 x | 结果 y0(x) |
| --- | --- |
| -∞ | QNAN |
| x < +0 | QNAN |
| +/-0 | -∞ |
| +∞ | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::y1 ( float x );
double      sycl::ext::intel::math::y1 ( double x );
```

**yn**

说明：yn(n,x) 函数针对输入参数 x 返回给定阶数 n 的第二类贝塞尔函数值。

特殊值：

| 参数 n | 参数 x | 结果 yn(n,x) |
| --- | --- | --- |
| 任意 | -∞ | QNAN |
| 任意 | x < +0 | QNAN |
| 任意 | +/-0 | -∞ |
| 任意 | +∞ | +0 |

<!-- ==== PAGE 938 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::yn ( int n, float x );
double      sycl::ext::intel::math::yn ( int n, double x );
```

## IMF 设备库舍入函数

IMF 设备库支持以下舍入函数：

**ceil**

说明：ceil(x) 函数针对参数 x 计算向正无穷方向舍入的整数值。

特殊值：

| 参数 x | 结果 ceil(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -1 |
| +/-0 | +0 |
| +1.5 | +2 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::ceil ( float x );
double      sycl::ext::intel::math::ceil ( double x );
```

**floor**

说明：floor(x) 函数针对参数 x 计算向负无穷方向舍入的整数值。

特殊值：

| 参数 x | 结果 floor(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +1 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::floor ( float x );
double      sycl::ext::intel::math::floor ( double x );
```

**llrint**

说明：llrint(x) 函数按执行设备当前的舍入模式，针对给定参数 x 计算整数值，并以 long long int 类型返回该值。

在 Linux 上，llrint(x) 与 lrint(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

<!-- ==== PAGE 939 ==== -->

在 Windows 上，llrint(x) 与 lrint(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 llrint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

注意：此处 llrint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
long long int      sycl::ext::intel::math::llrint ( float x );
ling long int      sycl::ext::intel::math::llrint ( double x );
```

**llround**

说明：llround(x) 函数针对参数 x 计算舍入到最接近整数的值，并以 long long int 类型返回该值。

该函数针对每个向量元素计算舍入到最接近整数的值。介于两个连续整数正中间的输入元素总是向远离零的方向舍入，与舍入模式无关。

在 Linux 上，llround(x) 与 lround(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

在 Windows 上，llround(x) 与 lround(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 llround(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +2 |

调用接口：

**默认精度：**
```c
long long int      sycl::ext::intel::math::llround ( float x );
long long int      sycl::ext::intel::math::llround ( double x );
```

<!-- ==== PAGE 940 ==== -->

**lrint**

说明：lrint(x) 函数按执行设备当前的舍入模式，针对给定参数 x 计算整数值，并以 long int 类型返回该值。

在 Linux 上，lrint(x) 与 llrint(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

在 Windows 上，lrint(x) 与 llrint(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 lrint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

注意：此处 lrint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
long int      sycl::ext::intel::math::lrint ( float x );
long int      sycl::ext::intel::math::lrint ( double x );
```

**lround**

说明：lround(x) 函数针对给定参数 x 计算舍入到最接近整数的值，并以 long int 类型返回该值。

该函数针对每个向量元素计算舍入到最接近整数的值。介于两个连续整数正中间的输入元素总是向远离零的方向舍入，与舍入模式无关。

在 Linux 上，lround(x) 与 llround(x) 在技术上相同，因为 long int 与 long long int 是相同的 64 位数据类型。

在 Windows 上，lround(x) 与 llround(x) 不同，因为 long int 是 32 位类型，而 long long int 是 64 位类型。

特殊值：

| 参数 x | 结果 lround(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +2 |

<!-- ==== PAGE 941 ==== -->

调用接口：

**默认精度：**
```c
long int      sycl::ext::intel::math::lround ( float x );
long int      sycl::ext::intel::math::lround ( double x );
```

**nearbyint**

说明：nearbyint(x) 函数按执行设备当前的舍入模式，针对参数 x 计算整数值。

根据标准，nearbyint(x) 永远不会引发 FE_INEXACT 异常，而 rint(x) 在异常情况下会引发该异常。IMF 设备库支持的平台不支持浮点异常，因此从技术上讲，nearbyint(x) 与 rint(x) 的实现相同。

特殊值：

| 参数 x | 结果 nearbyint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

注意：此处 nearbyint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::nearbyint ( float x );
double      sycl::ext::intel::math::nearbyint ( double x );
```

**rint**

说明：rint(x) 函数按执行设备当前的舍入模式，针对参数 x 计算整数值。

特殊值：

| 参数 x | 结果 rint(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -3.5 | -4 |
| -2.5 | -2 |
| -1.5 | -2 |
| -0.5 | -0 |
| +/-0 | +0 |
| +0.5 | +0 |
| +1.5 | +2 |
| +2.5 | +2 |
| +3.5 | +4 |

<!-- ==== PAGE 942 ==== -->

注意：此处 rint(x) 的结果是在舍入模式设置为最接近整数的情况下给出的。

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::rint ( float x );
double      sycl::ext::intel::math::rint ( double x );
```

**round**

说明：round(x) 函数针对参数 x 计算舍入到最接近整数的值。

该函数针对每个向量元素计算舍入到最接近整数的值。介于两个连续整数正中间的输入元素总是向远离零的方向舍入，与舍入模式无关。

特殊值：

| 参数 x | 结果 round(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -2 |
| +/-0 | +0 |
| +1.5 | +2 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::round ( float x );
double      sycl::ext::intel::math::round ( double x );
```

**trunc**

说明：trunc(x) 函数针对参数 x 计算向零方向舍入的整数值。

特殊值：

| 参数 x | 结果 trunc(x) |
| --- | --- |
| +/-∞ | +/-∞ |
| -1.5 | -1 |
| +/-0 | +0 |
| +1.5 | +1 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::trunc ( float x );
double      sycl::ext::intel::math::trunc ( double x );
```

## IMF 设备库杂项函数

IMF 设备库支持以下杂项函数：

**copysign**

说明：copysign(x, y) 函数创建具有给定 x 幅值并复制第二个值 y 符号的值。

<!-- ==== PAGE 943 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::copysign ( float x, float y );
double      sycl::ext::intel::math::copysign ( double x, double y );
```

**fdim**

说明：fdim(x, y) 函数在 x > y 时返回正差值 x - y，在 x <= y 时返回零。

特殊值：

| 参数 x | 参数 y | 结果 fdim(y,x) |
| --- | --- | --- |
| 任意 | S/QNAN | QNAN |
| S/QNAN | 任意 | QNAN |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::fdim ( float x, float y );
double      sycl::ext::intel::math::fdim ( double x, double y );
```

**fmod**

说明：fmod(x, y) 函数针对 y 对 x 执行取模运算。

fmod(x, y) 函数针对整数 n 返回值 x - n·y。如果 y 非零，则结果与 x 符号相同，且幅值小于 y 的幅值。fmod(x, y) 函数与 remainder 类似，区别在于它将内部商 n 向零方向舍入为整数，而非舍入到最接近的整数。

特殊值：

| 参数 x | 参数 y | 结果 fmod(y,x) |
| --- | --- | --- |
| x 不为 S/QNAN | +/-0 | QNAN |
| +/-∞ | y 不为 S/QNAN | QNAN |
| +/-0 | y 不为 0 或 S/QNAN | +/-0 |
| x 为有限值 | +/-∞ | x |
| S/QNAN | 任意 | QNAN |
| 任意 | S/QNAN | QNAN |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::fmod ( float x, float y );
double      sycl::ext::intel::math::fmod ( double x, double y );
```

**frexp**

说明：frexp(x, exp) 函数提取浮点值的尾数和指数。

该函数将浮点数 x 转换为有符号规格化分数与 2 的整数次幂的乘积，其中分数位于 (1/2, 1) 区间内。函数返回有符号规格化分数，整数指数存储在 exp 指向的位置。

特殊值：

| 参数 x | 返回值 frexp(x,exp) | 结果 exp |
| --- | --- | --- |
| +/-0 | +/-0 | 0 |

<!-- ==== PAGE 944 ==== -->

| 参数 x | 返回值 frexp(x,exp) | 结果 exp |
| --- | --- | --- |
| +/-∞ | +/-∞ | undef |
| S/QNAN | QNAN | undef |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::frexp ( float x, int* exp );
double      sycl::ext::intel::math::frexp ( double x, int* exp );
```

**isfinite**

说明：isfinite(x) 函数确定给定的浮点数 x 是否具有有限值，例如规格化数、非规格化数或零，但不包括无穷大或非数值（NaN）。

特殊值：

| 参数 x | 结果 isfinite(x) |
| --- | --- |
| x 为有限值 | +1 |
| +/-∞ 或 S/QNAN | +0 |

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::isfinite ( float x );
int       sycl::ext::intel::math::isfinite ( double x );
```

**isinf**

说明：isinf(x) 函数确定给定的浮点数 x 是正无穷还是负无穷。

特殊值：

| 参数 x | 结果 isinf(x) |
| --- | --- |
| +/-∞ | +1 |
| 不为 +/-∞ | +0 |

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::isinf ( float x );
int       sycl::ext::intel::math::isinf ( double x );
```

**isnan**

说明：isnan(x) 函数确定给定的浮点数 x 是否为 NaN 值。

特殊值：

| 参数 x | 结果 isnan(x) |
| --- | --- |
| S/QNAN | +1 |
| 不为 S/QNAN | +0 |

调用接口：

**默认精度：**
```c
int       sycl::ext::intel::math::isnan ( float x );
int       sycl::ext::intel::math::isnan ( double x );
```

<!-- ==== PAGE 945 ==== -->

**ldexp**

说明：ldexp(x, exp) 将浮点值 x 乘以 2 的 exp 次幂。

该函数返回 x·2^exp 的结果，其中 exp 为整数值。在二进制系统（FLT_RADIX 为 2）上，ldexp 函数与 scalbn 等价。

特殊值：

| 参数 x | 参数 exp | 结果 ldexp(x,exp) |
| --- | --- | --- |
| +/-0 | 任意 | +/-0 |
| +/-∞ | 任意 | +/-∞ |
| 任意 | 0 | x |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::ldexp ( float x, int exp );
double      sycl::ext::intel::math::ldexp ( double x, int exp );
```

**modf**

说明：modf(x, intptr) 函数将浮点值 x 拆分为小数部分和整数部分。

该函数将浮点值 x 分解为小数部分和整数部分，两部分都与 x 符号相同。函数返回 x 的有符号小数部分，整数部分以浮点值形式存储在 intptr 指针指向的位置。

特殊值：

| 参数 x | 返回值 modf(x,exp) | 结果 intptr |
| --- | --- | --- |
| +/-0 | +/-0 | +/-0 |
| +/-∞ | +/-0 | +/-∞ |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::modf ( float x, float* intptr );
double      sycl::ext::intel::math::modf ( double x, double* intptr );
```

**nan**

说明：nan(tagp) 函数返回一个 NaN 值。

该函数返回静默 NaN（quiet NaN）的一种表示形式。参数 tagp 选择其中一种可能的表示形式。

调用接口：

**默认精度：**
```c
float      sycl::ext::intel::math::nanf ( const char* x );
double     sycl::ext::intel::math::nan  ( const char* x );
```

**nextafter**

说明：nextafter(x, y) 函数返回在 y 方向上 x 之后的下一个可表示的浮点值。

<!-- ==== PAGE 946 ==== -->

该函数计算在 y 方向上紧随 x 的下一个可表示的浮点值。例如，如果 y 大于 x，则 nextafter() 返回大于 x 的最小可表示数。返回值与执行设备当前的舍入模式无关。

特殊值：

| 参数 x | 参数 y | 结果 nextafter(y,x) |
| --- | --- | --- |
| -0 | +0 | +0 |
| +0 | -0 | -0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::nextafter ( float x, float y );
double      sycl::ext::intel::math::nextafter ( double x, double y );
```

**remainder**

说明：remainder(x, y) 函数按 IEEE754 标准的要求返回 x REM y 的值。

remainder(x, y) 函数计算 x - n·y 的值，其中 n 是最接近 x / y 精确值的整数。如果两个整数与 x / y 距离相等，则 n 取偶数。如果 n 为零，其符号与 x 相同。remainder(x, y) 函数与 fmod 类似，区别在于它将内部商 n 舍入到最接近的整数，而非向零方向舍入为整数。

特殊值：

| 参数 x | 参数 y | 结果 remainder(y,x) |
| --- | --- | --- |
| x 不为 S/QNAN | +/-0 | QNAN |
| +/-∞ | y 不为 S/QNAN | QNAN |
| +/-0 | y 不为 0 或 S/QNAN | +/-0 |
| x 为有限值 | +/-∞ | x |
| S/QNAN | 任意 | QNAN |
| 任意 | S/QNAN | QNAN |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::remainder ( float x, float y );
double      sycl::ext::intel::math::remainder ( double x, double y );
```

**remquo**

说明：remquo(x, y, quo) 函数计算浮点余数和部分商。

该函数以与 remainder(x, y) 函数相同的方式计算浮点余数。它还通过 quo 指针返回 x 除以 y 的部分商。quo 的值与 x 符号相同，可能不是精确商，但与精确商在低 3 位上一致，这足以确定结果在一个周期内的八分位。

特殊值：

| 参数 x | 参数 y | 返回值 remquo(y,x,quo) | 结果 quo |
| --- | --- | --- | --- |
| x 不为 S/QNAN | +/-0 | QNAN | undef |
| +/-∞ | y 不为 S/QNAN | QNAN | undef |
| +/-0 | y 不为 0 或 S/QNAN | +/-0 | 0 |
| x 为有限值 | +/-∞ | x | 0 |
| S/QNAN | 任意 | QNAN | undef |
| 任意 | S/QNAN | QNAN | undef |

<!-- ==== PAGE 947 ==== -->

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::remquo ( float x, float y, int* quo );
double      sycl::ext::intel::math::remquo ( double x, double y, int* quo );
```

**saturate**

说明：saturate(x) 函数将输入参数 x 钳制到 [+0.0, 1.0] 范围。

特殊值：

| 参数 x | 结果 saturate(x) |
| --- | --- |
| x < +0 | +0 |
| x > +1 | +1 |
| 0 <= x <= 1 | x |
| S/QNAN | +0 |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::saturate ( float x );
```

**scalbn**

说明：scalbn(x, exp) 将浮点值 x 乘以 FLT_RADIX 的 exp 次幂。

该函数返回 x·FLT_RADIX^exp 的结果，其中 exp 为整数值。在二进制系统（FLT_RADIX 为 2）上，scalbn 函数与 ldexp 等价。

特殊值：

| 参数 x | 参数 exp | 结果 scalbn(x,exp) |
| --- | --- | --- |
| +/-0 | 任意 | +/-0 |
| +/-∞ | 任意 | +/-∞ |
| 任意 | 0 | x |

调用接口：

**默认精度：**
```c
float       sycl::ext::intel::math::scalbn ( float x, int exp );
double      sycl::ext::intel::math::scalbn ( double x, int exp );
```

**signbit**

说明：signbit(x) 函数确定给定的浮点数 x 是否为负数。

该函数检测有限值和无限值（包括零、无穷大和 NaN）的符号位。

特殊值：

| 参数 x | 结果 signbit(x) |
| --- | --- |
| x 为负数 | +1 |
| x 为正数 | +0 |
