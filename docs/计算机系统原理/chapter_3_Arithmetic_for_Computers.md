# **Arithmetic for Computers**
![](../assets/2e5db0a3759ed18119b9e3b4.png)
### 1. **Integer Addition**
- Overflow if result out of range
    - 正数与负数相加, 不可能溢出
    - 正数相加, 溢出则符号位变为1
    - 负数相加, 溢出则符号位变为0
### 2. **Integer Subtraction**
- 用补码表示, 加法实现
- 对于减数, 按位取反加一, 再进行加法操作
- 同号相减不会溢出, 负数减去正数, 符号位溢出为0; 正数减去负数,符号位溢出为1;(这意味着借位占用了符号位)
### 3. **全加器**
    1. 算式越简单,电路就会越简洁
    2. 都表示为与,或,异或
    3. 这个图中三个与门,一个或门,一个异或门
![](../assets/ec327ac141ea3cf9b5c3e4de.png)
- 串行进位加法器
    ![](../assets/da5c1c4342b6efbf3a320abc.png)
    - Carryout中三个与门可以并行
    - 产生$C_{n-1}$需要$2n-2$级门延迟, 而sum中$A \oplus B$可以先行计算, 所以只需要进行一次异或运算
- 先行进位加法器
     ![](../assets/920a6c6b6d35d35a32b1ebfe.png)
     ![](../assets/882f08ce103b807476dc5699.png)
     ![](../assets/499b2076c440e6bf6ce16378.png)
     - 产生$G_i P_i$需要一个门延迟
     - 进入先行进位加法器需要两个门延迟
     - 最后产生sum需要3个门延迟
     ![](../assets/ca9d8581735e4ca0267db429.png)
- 局部先行进位加法器
    - 产生全进位加法器的成本太高
    - 一般连接一些N位先行进位加法器,形成一个大加法器
    - e.g.
    ![](../assets/30fe915152868da1e1f02aa3.png)
- n位带标志加法器
- n位整数加/减运算器
### 4. **Unsigned Multiplication**
- 整个运算过程中用到两种操作: ==加法== + ==位移==

> [!info] 概念与定义
>
>Multiplicand 被乘数
 Multiplier 乘数
 ALU（Arithmetic Logic Unit，算术逻辑单元） 是中央处理器（CPU）或 GPU 中的核心组成部分，负责执行算术运算（如加、减）和逻辑运算（如与、或、非、异或）等基本操作。

![](../assets/6d5fd925dbbdfa86e00e7e47.png)
![](../assets/40303caff5c16bd767ff1374.png)
- 可以进行优化:
    - 每次加法过后,此时product的最后一位便已经确定,不需要再进行后续的加法,因此对其右移,所以加法器只需要64位而非128位
    ![](../assets/99b89001b4b7cc6a7d55bc6a.jpg)
    - 改进为product进行移位,而不是multiplicand,所以其也改为64位
    ![](../assets/aa66f59446db206ee95c2fb5.png)
    ![](../assets/c38a2506c5eb7f4e4a2cb753.png)
- 流水线方式的快速乘法器
- Uses multiple adders
### 5. **RISC-V Multiplication**
- Four multiply instructions:
    - mul x5, x6, x7: gives the lower bits of product
    - mulh: gives the upper 64 bits of the product, assuming the operands are signed
    - mulhu: multiply high unsigned
    - mulhsu: multiply high signed / unsigned
### 6. **Division**
    计算机中判断两个数的大小是通过做减法判断正负
![](../assets/580f58750a41deaad18e2675.png)
  - 每次减去divisor, 若为负数, 则为零, 并且恢复被除数, 做法为加上divisor
![](../assets/903404350b4fedad9a62ad33.png)
![](../assets/967fb9e53814deaa2f2e7177.png)
![](../assets/9365706030cee4fb5abfa8e5.png)
  - Divisor每次右移, 与dividend对齐
  - Control test: 每次控制做加法还是减法, 以及左移右移
- Optimized Divider:
    ![](../assets/5cd16d797677098e1304aba2.png)
- 优化后的无符号除法器：
    ![](../assets/ad5e647b5832ce1f562d2da5.png)
- Faster Division:
    - 不可以像乘法一样使用并行硬件,因为除法的操作取决于余数的符号
### 7. **RISC-V Division**
- four instructions:
    - div, rem:signed divide, remainder
        - e.g. div x5, x6, x7
        - e.g. rem x5, x6, x7
    - divu, remu:unsigned divide, remained
- Overflow and division-by-zaro don't produce errors
    - just return defined results
### 8. **Signed Division**
- 除法公式必须满足: $被除数 = 商*除数 + 余数$
- $\frac{-7}{2}$ : 商 = (-3), 余数 = (-1)
    - 商是(-4)且余数为(+1)同样满足公式,但不能取这个结果,否则商的绝对值会根据被除数与除数的符号而改变
- 正确的有符号除法: 源操作数符号相反时商为负, 同时非零余数的符号与被除数相同
### 9. **Floating Point**
- scientific notation 科学计数法
    - 规范化:整数部分只有1位非零数
- In binary:
    - $± 1.xxxxxx_2 × 2^{yyyy}$
- Floating Point Standard:
    - Single precision(32-bit) and Double precision(64-bit)
- Floating-Point Format:
    |S|Exponent|Fraction|
    |:-:|:-:|:-:|
    - Exponent: single 8bits, double 11bits
    - Fraction: single 23bits, double 52bits
    - 移码表示: $x = (-1)^S × (1+Fraction) × 2^{Exponent - Bias}$
        - Single: Bias = 127; Double: Bias = 1023
    - Exponents $00000000$ and $11111111$ reserved, 有其他含义
    - Single-Precision Range
    ![](../assets/ceb8a56235e2eaefeadaabd2.png)
    ![](../assets/617d243711e022a778c85481.png)
    - Double-Precision Range
    ![](../assets/f130dd7470729feb9d8abe77.png)
- Denormal Numbers
    - Exponent = 000...0: $x = (-1)^S × (0+Fraction)*2^{-bias}$
    - Exponent = 111...1, Fraction = 000.0: ±infinity
    - Exponent = 111...1, Fraction ≠ 000.0: 未定义
### 10. **Floating-Point Addition**
- 步骤:
  1. Align decimal points 对齐小数点
    - 让小的指数向大的指数看齐
    - 通过对两个指数做减法
  2. Add signficands 尾数相加
  3. Normalize result & check for over/underflow 规范化并检查是否溢出
  4. Round and renormalize if necessary 四舍五入
    - 计算机表示的位数有限
- FP Adder Hardware:
    ![](../assets/5512dc076da4e4fa4a96ed72.png)
    - 指数减法后, 控制中心根据结果将小的放在左边, 进行右移操作
    - 左边的多路选择器, 将大的指数筛选出来
    - 尾数相加的结果送给控制中心, 决定是否需要进行规范化
    - 四舍五入后可能导致尾数溢出, 需要再次进行规范化
### 11. **FP Multiplication**
1. Add exponents
    - for biased exponents, subtract bias from sum
2. Multiply signficands
3. 规范化
4. 四舍五入与再规范化
### 12. **FP instructions in RISC-V**
    RISC-V提供了x0 ~ x31, 32个64位整数寄存器
- **FP registers: f0 ~ f31**
    - 浮点数中没有专用寄存器(例如x0, x1) 
    - 双精度
    - 单精度储存在低32bits
- **FP instructions operate only on FP registers**
- **FP load and store instrucions**
    - flw, fld
    - fsw, fsd
- **single-precision arithmetic**
    - fadd.s, fsub.s, fmul.s, fidiv.s, fsqrt.s
- **double-precision arithmetic**
    - fadd.d, fsub.d, fmul.d, fdiv.d, fsqrt.d
- **Single- and Double-precision comparison**
    - feq.s, flt.s(float less than), fle.s(float less than or equal)
    - feq.d, flt.d, fle.d
    - Result is 0 or 1 in integer destination register
    - 浮点数的bne等操作需要两步进行
- **Accurate Arithmetic**
![](../assets/22de526dfa38cdd22fd75372.png)
- Guard bit(保护位): 最靠近目标精度的一位, 用于判断是否需要进位
- Round bit(舍入位): 下一位, 用于决定是否向更高位进位
- Sticky bit(粘滞位): 表示所有被舍弃位中是否至少有一个1
