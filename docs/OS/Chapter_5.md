# CPU Scheduling

```table-of-contents
title: 目录
style: nestedList
minLevel: 2
maxLevel: 3
```

## 1. Basic Concepts

- 目标: 通过 multiprogramming 获得**最大 CPU 利用率 (Maximum CPU utilization)**
- **CPU–I/O Burst Cycle, CPU I/O 执行周期**: 进程的执行由 CPU 执行 (CPU burst) 和 I/O 等待交替循环组成
- CPU burst 分布特点: **大多数 CPU burst 都非常短**
	1. 调度非常频繁 —— 属于 short-term scheduling
	2. 调度必须高效

>[!info]
>**CPU brust**: CPU 执行周期, 也叫CPU突发, 指的是两次I/O等待之间, CPU执行计算的时间


![](../assets/f6c29916e66d0ee111db9c99.png)
### 1.1 CPU Scheduler

CPU Scheduler 从内存中 ready 状态的进程中选择一个, 并将 CPU 分配给它

CPU 调度决策可能发生在进程:
1. 从 `running` 切换到 `waiting` (如 I/O 请求或调用 wait())
2. 从 `running` 切换到 `ready` (如发生中断)
3. 从 `waiting` 切换到 `ready` (如 I/O 完成)
4. 终止 (terminated)

>[!tip] 
>1 和 4 属于 **nonpreemptive (非抢占式)** 调度; 其余情况均为 **preemptive (抢占式)** 调度

### 1.2 Dispatcher 分派器

**Dispatcher**: 将 CPU 控制权交给 short-term scheduler 选中的进程, 涉及:
- 切换上下文 (switching context)
- 切换到用户模式 (switching to user mode)
- 跳转到用户程序中的适当位置以重新启动该程序

**Dispatch latency (分派延迟)**: dispatcher 停止一个进程并启动另一个进程运行所需的时间
![](../assets/f158676dc0e351edc1821581.png)

## 2. Scheduling Criteria 调度标准

| 指标                       | 含义                       | 优化方向 |
| ------------------------ | ------------------------ | ---- |
| CPU utilization (CPU利用率) | 保持 CPU 尽可能忙碌             | Max  |
| Throughput (吞吐率)         | 单位时间内完成的进程数              | Max  |
| Turnaround time (周转时间)   | 执行一个特定进程的总时间(含等待)        | Min  |
| Waiting time (等待时间)      | 进程在 ready queue 中等待的时间总和 | Min  |
| Response time (响应时间)     | 从提交请求到产生**第一个响应**的时间     | Min  |

> [!info]
> 带权周转时间 = 周转时间 / 执行时间
> 注意 waiting time 不要与进程的 `waiting` 状态混淆

## 3. Scheduling Algorithms 调度算法

### 3.1 First-Come, First-Served (FCFS)

先来先服务, **非抢占式**
![](../assets/938cc2ce655be6267c1f880d.png)
![](../assets/3813fd5b57cff8c5a6e7c0b7.png)

> [!tip]
> 可以看到进程到达的顺序很重要

- **Convoy effect (护航效应)**: 短进程排在长进程后面, 平均等待时间可能很长, 导致 CPU/I/O 设备空闲
- 有利于长作业, 不利于短作业; 
- 有利于 CPU 繁忙型, 不利于 I/O 繁忙型 (I/O-bound 进程要等待 CPU-bound 进程)

### 3.2 Shortest-Job-First (SJF)

将每个进程与其**下一个 CPU burst 的长度**关联, 优先调度 burst 最短的进程

两种方案:
- **nonpreemptive**: 一旦 CPU 分配给进程, 不能被抢占, 直到完成其 CPU burst
- **preemptive**: 若新到达进程的 CPU burst 小于当前正在执行进程的剩余时间, 则抢占; 又称 **SRTF (Shortest-Remaining-Time-First)**

![](../assets/65b805a11116daa4f62c3945.png)
![](../assets/887cca895bc805ffe22d1ef0.png)

#### 预测下一个 CPU burst 的长度

>[!tip]
>**OS 不知道每个进程在下一次主动释放 CPU（例如发起阻塞式 I/O 请求或进程结束）之前，还需要执行多长时间**

无法预知下一个 burst 的长度, 可以根据之前的长度, 使用**指数平均法 (exponential averaging)** 估计:

$$
τ_{n+1} = α·t_n + (1-α)·τ_n
$$


- $τ_n$: 第 n 次 burst 的预测值; $t_n$: 实际长度; $α$ 为权重 (0 ≤ α ≤ 1)
- α = 0: $τ_{n+1} = τ_n$, 历史记录不起作用
- α = 1: $τ_{n+1} = t_n$, 只有最近一次实际 CPU burst 起作用
- 展开后每项权重依次递减, 越久远的历史影响越小

SJF 给出了一段进程序列的最小平均等待时间

可能会出现 **Starvation 饥饿**现象, 对于长线程不利
### 3.3 Priority Scheduling

每个进程关联一个**优先级 (priority number)**, CPU 分配给优先级最高的进程 (通常**整数越小优先级越高**):
- 抢占式
- 非抢占式

- SJF 是一种特殊的 priority scheduling: 优先级 = 预测的下一个 CPU burst 时间
- **Static Priority (静态优先级)**: 进程创建时确定, 不再改变
- 还是可能发生 **Starvation (饥饿)** —— 低优先级进程可能永远无法执行

- 解决: **Aging (老化)** —— 随时间推移提高进程的优先级, 即 **Dynamic Priority (动态优先级)**

>[!example]
>MIT 的 IBM7094机器在1973年关机时, 发现一个1967年提交的低优先级进程还没被运行!!! (就很离谱)

### 3.4 Highest Response Ratio Next (HRRN, 高响应比优先)

**响应比 R = (waiting time + CPU brust)/CPU brust**, 将 R 当作优先级
- R 越高, 优先级越高

工作流程:
1. 初始化: 记录每个进程的到达时间和服务时间
2. 对就绪队列中每个进程计算响应比
3. 选择响应比最高的进程执行 (相同则可按 FCFS)
4. 调度时机: 当前进程运行结束或 I/O 阻塞时触发 (非抢占式)
5. 每次调度时更新等待时间、重新计算响应比

- **HRRN 是 FCFS 与 SJF 的折中**: 既照顾短作业, 又考虑等待时间
- 不会饥饿 (等待越久响应比越高)
- 缺点: 每次调度都要计算响应比, 有时间开销

### 3.5 Round Robin (RR)

每个进程获得一个小的 CPU 时间片 (**time quantum**, 通常 10-100 ms), 时间片用完后被抢占, 加到 ready queue 末尾

>[!example]+
>![](../assets/140d7707492610f4416962eb.png)

性质:

- 平均周转时间通常高于 SJF, 但**响应更好**

> [!tip]
> Response time 与 CPU utilization不能同时满足: 
> 	因为提升CPU utilization需要频繁进行调度, 但是过程中带来的开销会使得Response time下降

- 若 ready queue 有 n 个进程、时间片为 q, 则每个进程获得 1/n 的 CPU 时间(每次至多 q), 没有进程等待超过 **(n-1)q**
- **q 很大** → 退化为 FCFS; **q 很小** → 上下文切换开销过大
- **Sweet spot**: q 应显著大于 context switch 时间, 又足够小以提供良好交互响应 (典型 10-100 ms); 经验法则: 使约 **80% 的进程在一个时间片内完成** CPU burst
- 无饥饿;
- 应用于 Time-sharing system (分时系统)、Multi-tasking system

>[!note]
>![](../assets/10d12595eb04eb16495b150f.png)
### 3.6 Multilevel Queue (多级队列)

Ready queue 被划分为多个独立的队列, 每个queue有自己的调度算法, 如:
- **foreground (交互)** —— 用 RR
- **background (批处理)** —— 用 FCFS

队列之间的调度方式:
- **Fixed priority scheduling**: 先服务完 foreground 再服务 background → 可能饥饿
- **Time slice**: 每个队列获得一定的 CPU 时间配额, 如 80% 给 foreground (RR), 20% 给 background (FCFS)
![](../assets/ee3b5b72bc3a382273e9fb27.png)

**缺点**: 进程固定在某一个队列中, 不能在队列间移动

### 3.7 Multilevel Feedback Queue (多级反馈队列)

进程**可以在各个队列之间移动**, aging 可以以此实现

参数定义:
- 队列数量
- 每个队列的调度算法
- 何时升级 (upgrade) 一个进程
- 何时降级 (demote) 一个进程
- 进程需要服务时进入哪个队列

规则 :
- 设置多个就绪队列, 优先级从第一级依次降低
- **优先级越高的队列, 时间片越短**: 提升响应速度与交互性
- 每个队列内部采用 FCFS; **若时间片内未完成**, 转入下一级队列
- 按队列优先级调度, 仅当上一级为空时才运行下一级


>[!tip]
>OS通常认为:
>	1. 如果一个进程在时间片耗尽之前主动释放, 则它可能是I/O密集型或交互型进程
>	2. 如果一个进程经常用完整个时间片, 则它可能是CPU密集型

>[!example]-
>
例: 三个队列

> [!example] 示例
>
> 1.  Q0 – RR, time quantum 8 ms
> 2. Q1 – RR, time quantum 16 ms
> 3.  Q2 – FCFS
> ![](../assets/f7926aa6b040cdb5614963f5.png)
  新作业进入 Q0, 8 ms 内未完成则移入 Q1; 在 Q1 再获得 16 ms, 仍未完成则被移入 Q2

## 4. Multiple-Processor Scheduling

多 CPU 时调度更复杂:
- 哪个进程下一个在哪个 CPU 上运行?
- 如何保持所有 CPU 都繁忙?
- 如何最小化代价高昂的处理器间通信?

- **Processor Affinity (处理器亲和性)** vs. **Load balancing (负载均衡)** —— 二者矛盾
- **Asymmetric Multiprocessing (ASMP, 非对称多处理)**: 只有一个处理器访问系统数据结构, 其他处理器只执行用户代码
- **Symmetric Multiprocessing (SMP, 对称多处理)**: 每个处理器自调度, 多个处理器可能访问并更新公共数据结构

> [!info]
> 1. **多处理器系统中的同构处理器:** 指的是系统中的处理器具有相同或等价的计算能力, 体系结构, 能够执行相同的任务
> 2. **处理器亲和性**: 操作系统倾向于让进程继续在之前执行过的CPU上运行
> 3. **负载均衡**: OS尽可能均衡各个CPU的工作负载, 避免部分CPU过于繁忙

## 5. Real-Time Scheduling

实时调度器的根本目标: **保证所有任务都满足 deadline**

性能以**可预测性和可靠性**衡量, 而非平均吞吐率或周转时间

- **Hard real-time systems (硬实时)**: 必须在保证的时间内完成关键任务
- **Soft real-time computing (软实时)**: 关键进程获得高于其他进程的优先级即可

算法:
- **Earliest Deadline First (EDF, 最早截止时间优先)**
- **Least Laxity First (LLF, 最低松弛度优先)**: 松弛度 = 必须完成的时间 − 运行需要的时间 − 当前时间

> [!example]
>  例: 任务须在 400ms 时完成, 需运行 150ms, 当前 100ms, 松弛度 = 400 − 150 − 100 = 150ms
- **Rate Monotonic Scheduling (速率单调调度)**: 基于任务周期分配优先级, **周期越短优先级越高**

## 6. Thread Scheduling

又称 **Contention Scope (竞争范围)**: 描述一个线程需要和哪些线程竞争执行资源, 以及由谁决定竞争结果
- **Local Scheduling (Process-Contention Scope, PCS)**: 线程库决定哪个线程放到可用的 LWP 上 (many-to-one 模型)
![](../assets/899795ea188283356ebf2e56.png)
- **Global Scheduling (System-Contention Scope, SCS)**: 内核决定下一个运行哪个 kernel thread (one-to-one 模型)
![](../assets/a0ee9f02f270e1a784d8d148.png)

> [!info]
> **LWP**, Lightweight Process: 轻量级线程, 在经典线程模型中充当用户级线程和内核执行资源之间的桥梁
