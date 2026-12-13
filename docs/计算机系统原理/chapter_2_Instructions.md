# Chapter 2
![](../assets/c7813b4cef731ec23cc91e0d.png)
### Instruction Set 指令集
- 一台计算机全部的指令合集
- 不同的计算机有不同的指令集
- 是存储程序思想的体现
#### RISC-V指令集
### 寄存器
- 一条指令能对存放在寄存器中的数据执行算数操作
![](../assets/c44f293f9ac5e7f321e431f3.png)
### 指令
- 算术运算
- 数据传送
- 逻辑和位移运算
- 条件分支
- 无条件跳转
#### 算数操作
- 包括两个源操作数与一个目标操作数
- 所有都算数操作都是这个形式
- 设计原则1: 简单性更偏爱规则性
##### **R-type Instruction**
- 操作数全来自于寄存器
- 目的寄存器放在第一个
##### 寄存器操作数
- RISC-V一共有32个64bits的寄存器
- 64位称为double word; 32位称为word
- 设计原则2: 更小的更快
##### Memory Operands
- 寄存器用于存放频繁使用的数据, 内存存放复杂的数据
- 与内存相关的操作只有==load==与==store==
- 尽量减少内存与寄存器间频繁的数据交换
- 内存是按照字节寻址的, 每个地址标识一个8位字节
- RISC-V是小端序
    - 排列方式
    - 一个字中最低有效字节位于最低地址
    - 不要求字再内存中对齐
- eg.(base address of A in x22;h in x21)
    - C: `A[12] = h + A[8]`
    - Compiled RISC-V:
       ```
       ld    x9,64(x22) //偏移量(使用立即数表示)+基地址// 
       add   x9, x21, x9  //若偏移量存在寄存器中，通过修改基地址,将立即数设为0//
       sd    x9, 96(x22)
       ```
- ==Register optimization is important==
##### Immediate Operands
- A constant as input
- 没有减立即数指令, 只需要用复数
- 设计原则3:
    - Small constants are common
    - Immediate operand avoids a load instruction
- Register x0 是零常数, 不能被改写
  - Cannot be overwritten
- 操作码有限，一般立即数只能占12位
### 有符号数与无符号数
- 无符号二进制整数
#### **Numeric Represent**
1. Decimal (十进制)
2. Binary (二进制)
3. Hexadecimal(十六进制)
4. 十进制与二进制转换

  > [!tip] 进制转换
  >
  > 整数:除基取余,上为低位,下为高位
  > 小数:乘基取余,上为高位,下为地位   //小数部分可能永远不为0,此时得到一个近似值//
5. 先按简便方法将十进制转换为二进制,再按需要转换为八/十六进制
#### **2s-complement Signed Integers 二进制补码有符号整数表示**
   - Bit 63 is sign bit
     - 1 for negative
     - 0 for non-negative
   - 非负数的无符号数与补码表示相同
   - 补码采用模运算的方式
     - $[-x]_补 = 2^n + (-x)(-2^{n-1} <= x <2^{n-1},mod 2^n)$
     - 一个负数的补码等于对应正数补码==各位取反,末位加一==
     - 采用补码计算时,减法可变为加法,只需将补码相加取模
- 符号拓展: 通过向左赋值符号位来保持数值不变
#### **Sign and Magnitude 原码表示**
1. 采用符号与幅值表示，易于理解
2. 缺点
   - 0的表示不唯一
   - 加减运算方式不统一
   - 需要额外对符号位进行处理，不利于硬件设计
   - 当a < b时,实现a-b较为困难
3. 现在的计算机整数用补码表示,浮点数尾数用原码定点小数表示(Chapter 3中会涉及,此处不过多解释)
#### **反码与移码**
1. 移码
   - 将每一个数值加上一个偏值常数,当编码位数为n时,取$2^{n-1}$
   - 整体的偏移,补码只是对负数部分进行偏移 
   - 移码表示的阶码,便于浮点数加减运算时的对阶操作
### **指令的表示  Representation Instruction in the computer**
- 指令以二进制编码, 称为机器码(machine code)
1. 机器指令分为若干字段(field)
2. RISC-V instructions:
     - Encoded as 32-bit instruction words
- 指令的布局形式叫做指令格式(instruction format)
- 设计原则3: 好的设计需要好的折中
***
- **R-format Instructions**: 
  |funct7(功能码)|rs2|rs1|funct3|rd|opcode(操作码)|
  | :----: | :----: | :----: | :----: | :----: | :----: |
  |7 bits|5 bits|5 bits|3 bits|5 bits|7 bits|
     - opcode:operation code
     - rd:destination register
     - funct: function code(additional opcode)
***
- **I-format Instructions**:
  |immediate|rs1|funct3(功能码)|rd|opcode(操作码)|
  |:----: |:----: |:----: |:----: |:----: |
  |12 bits|5 bits|3 bits|5 bits|7 bits|
  |constant operand,or offset added to base address|source or base address register
***
- **S-format Instructions:(立即数分为两部分)**
    - 常用于store指令
        |imm[11:5](7 bits)|rs2|rs1|funct3|imm[4:0](5 bits)|opcode|
        |:----:|:----:|:----:|:----:|:-:|:-:|
        |offset added to base address|source operand register|base address register|
***
### **Logical Operations**
1. Instructions for bitwise manipulation
    ![](../assets/0eba5265d5353701eedfa201.png)
    - 逻辑移位在右移时新位补零
    - 算数移位在右移时新位补符号位
2. Shift Operations
    - slli by i bits multiplies by $2^i$
    - srli by i bits divides by $2^i$ (unsigned only)
    - I type Shift Operations
        - slli, srli, srai
        - immed: how many positions to shift
3. And Operations
    - Useful to mask bits in a word
4. Or Operations
    - Set some bits to 1, leave others unchanged
5. Xor Operationss  
6. 立即数的扩展
    - 进行逻辑操作时,立即数高位补0后形成64位常数操作运算
    - 进行加法运算时,进行符号补位
### **决策指令 Making Decision**
1. Conditional branches
    1. ==beq rs1, rs2, L1==
        - if(rs==rs2) branch to instruction labeled L1
        - PC=PC+(L1<<1)

          > [!info] 程序计数器
          >
          > PC为程序计数器,记录了当前程序的地址

          > [!tip] 理解与方法
          >
          > 移位1与RISC-V的设计有关,地址固定为2的倍数,最后一位固定为0,为了表示更多的地址,固舍去最后一位,在计算时加上

          > [!tip] 理解与方法
          >
          >在现在的指令系统中,一条指令用一个word表示,即命令之间差四个字节,地址为4的倍数,但为了伸缩性,兼容更多的硬件(有些一条指令用一个半字表示),固移位1
        - 转化为机器码时L1会转化为指令间的距离
    2. ==bne rs1, rs2, L1==
        - if(rs!=rs2) branch to instruction labeled L1  
![](../assets/08598553fec3dcc8c9fecaaa.png)

    > [!tip] 理解与方法
    >
    >在编写汇编语言时只需用else与exit表示即可,不需要自己计算地址,汇编器会自动转化为需要的机器码
1. Unconditional branch
2. Compiling Loop Statements
  ![](../assets/3b812c4f120f992139f8eb3a.png)
  - 计算地址时需要对i乘8,假设save为long long int
1. More Conditional Operations
    - bge

        > [!info] 概念与定义
        >
        > Branch if Greater than or Equal(有符号)
        功能: if rs1 >= rs2, branch to PC + offset
    - bgeu(无符号)
- 基本块: 作为指令的一个序列, 编译器会识别基本块以进行优化
***
### 10. **过程调用 Produre Calling**
    1. 调用者（主程序）需要把要传给函数的数据（即“参数”）放到函数能读到的地方。
    2. CPU 的执行流程要从主程序跳转到函数的起始地址。
    3. 函数可能需要自己的局部变量、临时空间等，这些通常在栈帧(stack frame)中分配。
    4. 执行函数主体
    5. 函数执行完后，要把返回值交给调用者
    6. 函数执行完毕，要跳回主程序中调用它的地方，继续往下执行
1. 过程调用指令
    1. jump and link
    ==jal== x1, procedurelabel(offset)
        - 将下一条指令的地址放入x1, 然后跳转到目标地址
    2. jump and link register(常用作返回)
    ==jalr== x0, 0(x1)

      > [!info] 概念与定义
      >
      > x10-x17: eight parameter registers in which to pass parameters or return values.
      x1: one return address register to return to the point of origin
      x2: sp, point of stack

2. Register Usage
    - x5-x7, x28-x31: temporary registers
        - Not preserved by the callee
    - x8, x9, x18-x27: saved registers
        - if used, the callee saves and restores them

    > [!info] 概念与定义
    >
    > callee: 被调用程序
      caller: 主程序
- 叶过程: 不调用其他过程的过程
    - 如果叶过程需要使用被调用者保存的寄存器或临时寄存器,它必须在使用前将其保存到栈上, 并在使用前恢复
- 非叶过程
    - 调用其他过程的过程
    - 对于嵌套使用,caller需要保存:
        - 自己的返回地址
        - 调用后仍需使用的任何参数和临时变量
    - 调用后从栈恢复
    ![](../assets/58ae6a4cea56bc9aae2c375b.png)
    ![](../assets/94f19c3f2589096201068245.png)

![](../assets/f31dac545c250b8aa085f60c.png)
1. The Stack
    - Caller saved
    ![](../assets/f6dda4e8a0bda4d8614af4fb.png)
    - Callee saved
    ![](../assets/74f0078a3b6c882fd540e279.png)
![](../assets/67241fe53b0f3be90942b27f.png)
1. 内存布局
    - Text : program code
    - Static data: global variables
        - e.g.,static variables in C, constant arrays and strings
        - x3(global pointer) initialized to address allowing ±offsets into this segment
    - Dunamic data: heap
        - e.g., malloc in C
    - Stack: automatic storage
2. Memory Organization
![](../assets/7bb470ede70cc6a65d940a79.png)
### 11. **32-bit Constants**
- `lui rd, constant`
    - Copies 20-bit constant to vits[31:12] of rd
    - Extends bit 31 to bits[63:32]
    - Clears bits[11:0] of rd to 0 
    - e.g., 将一个32位的数字放入一个寄存器中:
    ![](../assets/0a819bd0ebda8287739f6405.png)
### 12. **Branch Addressing**
- SB format(==beq==):
    |imm[12]|imm[10:5]|rs2|rs1|funct3|imm[4:1]|imm[11]|opcode|
    | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
    - 32位指令系统中, 地址最后两位固定为0, 为了保证伸缩性, 照顾16位指令系统, 地址最后一位为0, 故无需表示imm[0];
- jal uses 20-bit immediate for larger range
    - UJ format:
        |imm[20]|imm[10:1]|imm[11]|imm[19:12]|rd|opcode|
        | :-: | :-: | :-: | :-: | :-: | :-: |
- For long jumps, eg, to 32-bit absolute address
    - lui: load address[31:12] to temp register
    - jalr: add address[11:0] and jump to target
### 13. **RISC-V Addressing Summary**
1. immediate addressing
2. Register addressing
3. Base addressing
4. PC-relative addressing
![](../assets/f7381d37ba7008ab2217f2ea.png)![](../assets/dc3c04ad70e109f8a27473b0.png)、
### 14. **Synchronization 同步**
- Two processors sharing an area of memory
- Hardware support required
    - Atomic read/write memory operation 原子兑换操作

    > [!info] 原子性
    >
    > 原子性即不可分割的
- Could be a single instruction or an atomic pair of instructions
    e.g. atomic swap of register and memory
![](../assets/3349b585312e73bca5e737de.png)
Example 1: atomic swap
```
again:
    lr.d x10, (x20)
    sc.d x11, x23, (x20) // x11 = status
    bne x11, x0, again
    addi x23, x10, 0
```
Example 2: lock

> [!info] 概念与定义
>
> 1表示加锁, 0表示未加锁

```
    addi x12, x0, 1 //copy locked value
again:
    lr.d x10, (x20)  // read lock
    bne x10, x0, again
    sc.d x11, x12, (x20)  //attempt to store, 可能在尝试操作的过程中有另一个用户操作, 数据被加锁
    bne x11, x0, again
```
```
    sd x0, 0(x20)   //Unlock
```
### 15. **Pseudo instruction**
- 指令系统中没有的指令, 但是可以被汇编器翻译成一条或多条真实的指令
- e.g.
    1. `Mv x10, x11 // x10 = x11` = `Add x10, x11, x0`
    2. add x9, x10, 15

        > [!tip] 理解与方法
        >
        > RISC-V汇编器不要求指定指令的立即数版本,它会生成正确的操作码
### 16. **Linking**
1. Static linking
    - 在编译时将程序所依赖的库代码直接复制并合并到最终的可执行文件中，使得可执行文件在运行时不再依赖外部库文件。
2. Dynamic linking
    - 它允许程序在运行时（或加载时）才与所需的库（如 .so 或 .dll）进行链接，而不是在编译时将库代码嵌入可执行文件中。
    - 编译时不需要将库放到可执行文件中,可以节省可执行文件的内存
    - 可以使程序用到最新版本的库
