---
tags:
  - 大二上
---
1. 理解性能
- 算法: 决定了执行的操作数量
- 编程语言, 编译器, 体系结构: 决定了每个操作所执行的机器指令数量
- 处理器与存储系统: 决定了指令执行速度
- I/O系统: 决定了I/O操作执行速度
2. 程序代码的层次:
- 高级语言
- 汇编语言
- 硬件表示
![](../assets/a8df0badf5c0ac51d6a264cc.png)
3. 触摸屏
    - 电阻式
    - 电容式: 大多数平板电脑与智能手机使用, 且允许多点同时触控
4. LCD屏幕: 由像素组成, 是对帧缓冲区的镜像显示
5. CPU:
    - 数据通路 Datapath: 对数据执行操作
    - 控制单元
    - Cache memory
6. 抽象
    - 指令集架构(ISA): 作为硬件/软件的接口
7. Networdk:
    - Local area network
    - Wide area network
    - Wireless network
8. 良率 Yield: 每个晶圆上正常工作的芯片(die)的比例
### 响应时间与吞吐率
- 响应时间 Response time: 完成一项任务所需要的时间
- 吞吐率 Throughput: 单位时间内完成的总工作量
#### 相对性能
![](../assets/08e7ad03cc4c1d4624e89f6f.png)
![](../assets/2b2f233c0fc7b233857a9d2f.png)
#### 测量执行时间
- Elapsed time
- CPU time: 包括 user CPU time and system CPU time
#### CPU Clocking
- 数字硬件的操作由一个恒定速率的时钟控制
- **时钟周期**: 一个时钟周期持续时间
- **时钟频率**: 每秒的周期数
##### CPU Time
![](../assets/097fe2629fd603b861228f23.png)
##### Instruction Count and CPI
![](../assets/db6ab326d7281490bcf811c2.png)
### 功耗趋势
![](../assets/083a18c812cae862ecdc3e13.png)
#### 陷阱: Amdahl's LAW
- 改进计算机某个方面, 并且期望整体性能得到成比例提升是**不可能的**
![](../assets/a638b81e938b8f0c9742a8f0.png)
