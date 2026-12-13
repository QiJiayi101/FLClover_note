# Deadlocks

```table-of-contents
title: SUMMARY
style: nestedList
minLevel: 2
maxLevel: 3
```

## 1. The Deadlock Problem

**Deadlock (死锁)**: 一组被阻塞的进程, 每个进程都持有资源并等待获取另一个由该组中其他进程持有的资源

> [!info] 死锁
>
> 指多个进程因竞争共享资源而造成相互等待的一种僵局, 若无外力作用, 这些进程都将永远不能再向前推进

## 2. Deadlock Characterization

死锁产生需**四个必要条件同时成立**:

1. **Mutual Exclusion (互斥条件)**: 一次只有一个进程能使用某资源
2. **Hold and Wait (请求并保持条件)**: 进程持有至少一个资源, 同时等待获取其他进程持有的额外资源
3. **No Preemption (不剥夺条件)**: 资源只能由持有它的进程在完成任务后**主动释放**
4. **Circular Wait (循环等待/环路等待条件)**: 存在等待进程集合 {P_0, P_1, ..., P_n}, P_0 等待 P_1 持有的资源, P_1 等待 P_2 持有的资源, ..., P_n 等待 P_0 持有的资源

## 3. System Model

- 资源类型 $R_1, R_2, ..., R_m$ (CPU cycles、memory space、I/O devices 等)
- 每种资源类型 $R_i$ 有 $W_i$ 个实例 (instances)
- 进程使用资源的三个步骤:
	1. **request (请求)**
	2. **use (使用)**
	3. **release (释放)**

### 3.1 Resource-Allocation Graph (资源分配图)

- 顶点集合 V 分为两类: $P = \{P_1, ..., P_n\}$ (所有进程)、$R = \{R_1, ..., R_m\}$ (所有资源类型)
- **request edge (请求边)**: $P_i$ → $R_j$ (进程请求资源)
- **assignment edge (分配边)**: $R_j$ → $P_i$ (资源已分配给进程)

图表示法: 进程为圆圈; 资源类型为方框, 内含圆点表示实例
![](../assets/68b02d57539e6304ca01f4c8.png)


**图与死锁的关系 (Basic Facts)**:
- 图中**无环** → 无死锁
- 图中**有环**:
	- 若每类资源只有**一个实例** → **必有死锁**
	- 若每类资源有**多个实例** → **可能**死锁
>[!example]-
![](../assets/98a9565c49e23c44b19f2ec0.png)
一: 无deadlock; 二: 有deadlock; 三: 无deadlock

## 4. Methods for Handling Deadlocks

1. **确保系统永不进入死锁状态**
	---- 死锁预防 (Prevention)、死锁避免 (Avoidance)
2. **允许系统进入死锁状态, 然后恢复**
	---- 死锁检测 (Detection)、死锁解除 (Recovery)
3. **忽略问题, 假装死锁从不发生**
	---- **鸵鸟算法 (Ostrich Algorithm)**, 大多数操作系统采用 (UNIX、Linux、Windows)

## 5. Deadlock Prevention (死锁预防)

> [!tip] 思路
>
> **破坏产生死锁的四个必要条件之一**, 防止死锁发生

### 5.1 破坏 Mutual Exclusion

- 互斥只对**非共享 (nonsharable)** 资源必须; **sharable 资源**无需互斥 (如只读文件)
- 缺点: 很多资源本身不可共享, 该条件无法破坏

### 5.2 破坏 Hold and Wait

- 保证进程**请求资源时不持有任何其他资源**:
	- 方案一: 进程开始执行前**一次性申请全部**资源
	- 方案二: 只允许进程在**不持有资源时**才能请求资源 (申请新资源前先释放已有资源)
- 缺点: **资源利用率低**; 可能饥饿

### 5.3 破坏 No Preemption

- 若进程持有资源并申请新资源得不到立即满足, 则**释放其当前持有的所有资源** (被抢占资源加入其等待列表)
- 进程只有在能**同时重新获得旧资源和新资源**时才重启

### 5.4 破坏 Circular Wait

- 对所有资源类型施加**全序 (total ordering)**, 要求每个进程按**编号递增**的顺序申请资源
>[!danger]
>需要全部开发者遵守编号顺序来申请资源!

## 6. Deadlock Avoidance (死锁避免)

> [!tip] 思想
>
>  通过**动态检测资源分配的安全性**, 确保系统不会进入不安全状态

- 需要系统有**额外的先验 (a priori) 信息**: 
	- 最简单有用的模型要求每个进程**事先声明**其对每类资源的最大需求
	- 死锁避免算法动态检查**资源分配状态** 确保永远不会出现 circular wait
	- 资源分配状态由可用资源和已分配资源的数量, 以及各进程的最大需求量共同定义

### 6.1 Safe State (安全状态)

系统处于**安全状态** ⟺ 存在所有进程的序列 这些$<P_1, P_2, ..., P_n>$ (**安全序列**), 使得对每个 $P_i$, 其尚可请求的资源都能由 **当前可用资源 + 前面 $P_j$ (j < i) 持有的资源** 满足
- 若系统不存在安全序列, 则称系统处于不安全状态

即: $P_i$ 需要的资源若不能立即满足, 可等待所有$P_j$ 完成; $P_j$ 完成后释放资源, $P_i$ 得以执行、释放资源并终止, 依此类推

>[!example]- 
>![](../assets/e3a4460450b2193bf7defb27.png)
>1. 安全序列 P3->P2->P1
>2. 无安全序列
>3. P4 or P2->P3 or P4

**Basic Facts**:
- 系统处于**安全状态** → 必无死锁
- 系统处于**不安全状态** → **可能**死锁 (不是必然)
- 死锁发生 → 一定处于不安全状态
- 避免死锁 ⟺ **保证系统永不进入不安全状态**
![](../assets/9b7acc7fd53cd3ee651fb0d3.png)

>[!tip] unsafe and no deadlock
>可能是因为进程所需要资源＞系统可以提供的资源 或其它原因

>[!example]-
>![](../assets/9862989bd387e283cafee947.png)
>1. 安全序列 $P_2 -> P_1 -> P_3$
>2. 无安全序列
>3. 安全序列 $P_2 -> P_3 -> P_1$

### 6.2 Avoidance Algorithms

- 每类资源**单实例**: 使用 **resource-allocation graph** 算法
- 每类资源**多实例**: 使用 **banker's algorithm (银行家算法)**

### 6.3 Resource-Allocation Graph Algorithm (单实例)

- **Claim edge (声明边)**$P_i → R_j$: 进程 $P_i$ **可能**请求资源 $R_j$, 用**虚线**表示
- 资源须**预先声明** (claimed a priori)
![](../assets/818d7b08297bcf63587b8de9.png)


假设, 进程 $P_i$申请资源$R_i$, 当且仅当, **不会在资源分配图中形成环**时, 分配资源

>[!question] 为什么要考虑claim edge? 
>![](../assets/e37bbd57aa86c019454773ef.png)
>此时资源$R_2$不能分配给$P_2$, 如果P1发起request, 则可能生成环


### 6.4 Banker's Algorithm (银行家算法)

> [!example] 示例
>
> Dijkstra 1965 年为 T.H.E 系统设计; 借鉴银行借贷系统的分配策略
>
> 例: 银行家有 10 万贷款, P/Q/R 分别需要 8/3/9 万, P 已贷到 4 万:
> (1) Q 申请 2 万 → 满足后存在安全序列 ⟨P,Q,R⟩ / ⟨Q,P,R⟩, 可批准
> (2) R 申请 4 万 → 满足后不存在安全序列, 拒绝

**假设**:
- 多实例资源
- 每个进程必须**事先声明最大需求**
- 进程请求资源时可能要等待
- 进程获得所有资源后须在**有限时间内归还**

**数据结构** (n 个进程, m 种资源类型):
- **Available**: 长度 m 的向量; Available[j] = k 表示 $R_j$ 有 k 个可用实例
- **Max**: n×m 矩阵; Max[i,j] = k 表示 $P_i$ 对 $R_j$ 的最大需求为 k
- **Allocation**: n×m 矩阵; Allocation[i,j] = k 表示 $P_i$ 当前被分配 k 个 $R_j$
- **Need**: n×m 矩阵; **Need[i,j] = Max[i,j] − Allocation[i,j]**

#### Safety Algorithm (安全性算法, 判断是否存在安全序列)

`Work`: 当前安全性检查中, 系统当前可用于分配的资源数量
`Finish`: 安全性检查中, 某个进程是否已经确认被顺利完成

1. Work = Available; Finish[i] = false (对所有 i)
2. 找 i 满足: (a) Finish[i] == false 且 (b) $Need_i$ ≤ $Work$; 若不存在, 转 4
3. $Work = Work + Allocation_i$; Finish[i] = true; 回到 2
4. 若**所有** Finish[i] == true → 系统处于安全状态

#### Resource-Request Algorithm (进程 $P_i$ 的请求算法)

$Request_i = P_i$ 的请求向量:

1. 若 $Request_i ≤ Need_i$ → 转 2; 否则报错 (超出最大声明)
2. 若 $Request_i ≤ Available$ → 转 3; 否则 $P_i$ 必须等待
3. **试探性分配**: $Available = Available − Request_i; Allocation_i += Request_i; Need_i −= Request_i$
	- 执行安全性算法: **安全** → 正式分配给 $P_i$; **不安全** → $P_i$ 等待, **恢复**原资源分配状态

>[!example]- 安全性算法 example
>![](../assets/04f69598d47c19b411d5b193.png)
>![](../assets/e6fe4ba35069b8d8b671cad1.png)
>![](../assets/fd9044d626697052d58240d8.png)
>![](../assets/241852591d7807d94c4ce130.png)
>![](../assets/4c585ade47261f6d50182e12.png)
>![](../assets/d1a723a02fb4ca850cc7a0ee.png)

>[!example]- P1 Request
>![](../assets/dbab4d9182f7d3c88e83bcfe.png)
>![](../assets/96e907f178652dee72799ff4.png)

## 7. Deadlock Detection (死锁检测)

> [!tip] 死锁检测
>
> 思路: 允许系统进入死锁状态 → **检测算法**判断 + **恢复方案**

### 7.1 单实例: Wait-for Graph (等待图)

对资源图进行了简化, 仅保留进程节点
- nodes是进程
- 如果Pi 在等待 Pj, 那么存在边$P_i -> P_j$

周期性运行**找环算法**: 有环 ⟺ 存在死锁; 算法复杂度 O(n²)

>[!example] 
>![](../assets/72de27f29f7c1d4b85dc344a.png)

### 7.2 多实例: Detection Algorithm

本质上还是在寻找有无安全序列

数据结构: Available 向量、Allocation 矩阵、**Request 矩阵** (当前请求)

1. Work = Available; 若 Allocation_i ≠ 0 则 Finish[i] = false, 否则 = true
2. 找 i 满足: (a) Finish[i] == false 且 (b) $Request_i ≤ Work$; 若不存在, 转 4
3. $Work = Work + Allocation_i; Finish[i] = true$; 回到 2
4. 若**存在** Finish[i] == false → 系统处于死锁状态, 且这些 $P_i$ 就是**死锁进程**

![](../assets/105f1c67358e1db8066a742b.png)
### 7.3 完全可化简图 (Completely Reducible Graph)

- 能消去图中**所有边**则称为可完全化简图
- 步骤: 找一个**既不阻塞又非独立**的进程结点 $P_i$ → 顺利情况下分配资源让其完成, 消去其所有边 (变孤立点) → 循环直至消去所有边 → 无死锁
![](../assets/e20be454eecc43d0b7a32030.png)

### 7.4 Detection-Algorithm Usage

何时/多久调用一次检测算法, 取决于:
- 死锁发生的频率
- 需要回滚的进程数 (每个不相交的环一个)
- 若任意时刻才调用, 图中可能已有大量环, 无法判断是哪些死锁进程"引起"的死锁

## 8. Recovery from Deadlock (死锁解除)

**恢复方法**:
- **资源剥夺法**: 挂起部分进程, 剥夺其资源
- **撤销进程法**: 撤销部分 (或全部) 进程, 释放资源
- **进程回退法**: 让一个或多个进程**回退**到足以避免死锁的地步 (需设置还原点), 释放中间资源

**victim 的选择依据**: 进程优先级、已执行时间、剩余时间、已用资源、还需资源、交互还是批处理等

### 8.1 Process Termination (终止进程)

两种方式:
- **Abort all deadlocked processes**: 终止所有死锁进程
- **Abort one process at a time**: 一次终止一个, 直到死锁环消除

### 8.2 Resource Preemption (资源抢占)

从进程中逐步抢占资源给其他进程, 三个问题:
- **Selecting a victim (选择牺牲者)**: 最小化代价
- **Rollback (回滚)**: 回到某个安全状态并从该状态重启进程
- **Starvation (饥饿)**: 同一进程可能总被选为牺牲者 → 将回滚次数纳入代价因子
