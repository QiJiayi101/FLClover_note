# Process Synchronization

多个进程协调资源的访问

```table-of-contents
title: Summary
style: nestedList
minLevel: 2
maxLevel: 3
```

## 1. Background

>[!example]-
>![](../assets/d2d24da8360fabae5035ea9c.png)
>假设:
>-  P1: a++, a--;
>-  P2, P3, P4: read(a)

- **为什么需要同步**: 对共享数据的并发访问 (concurrent access) 可能导致 **data inconsistency (数据不一致)**
- 解决: 需要**机制(mechanisms)** 保证 并发执行的进程的 **有序执行**

**进程同步 (Process Synchronization)**: 在多进程/多线程环境中, 确保多个进程或线程按一定顺序或条件正确访问共享资源而采取的各种协调机制

>[!question] Producer and Consumer Problem
>1. 采用`in==out-1`判断缓冲区已满
>![](../assets/7aa2952957bfcaf34b20fe57.png)
>2. employ an integer count to keep track of the number of full buffers
>![](../assets/964f56385b01b4108ab95ed9.png)

### 1.1 Race Condition (竞态条件)

`count++` 和 `count--` 在机器层面都**不是原子**的, 各由三条指令组成:

```asm
count++:                          count--:
register1 = count                 register2 = count
register1 = register1 + 1         register2 = register2 - 1
count = register1                 count = register2
```

初始 `count = 5`, 若两进程交错执行 (而非串行), 最终结果可能错误 (取决于交错顺序, 结果可能是 4/5/6)

>[!example] 
>![](../assets/8a2b3231af961763e0481791.png)

 **Race Condition 定义**: 对同一个内存位置, 被并发的访问, 并且至少有一个是`write`操作

> [!question]- 对于访问共享的内核数据(shared kernel data)，非抢占的内核是否受竞态条件(race conditions)的影响？
> 答: 非抢占式调度算法下, 还会受到竞态条件影响, OS中会产生硬件中断, 导致CPU停止运行进行调度

## 2. The Critical-Section Problem 临界区问题

**临界资源**: 多进程/线程环境中的**共享资源**, 需要同步机制保护, 保证同一时刻只有一个进程/线程访问

**临界区 (Critical Section)**: 每个进程中访问临界资源的那段代码

典型进程结构:

![](../assets/1b2c9fa19e6d854e66c9abc9.png)

- `Entry section`: 检查临界资源是否被访问, 是否可用, 然后上锁
- `Exit section`: 释放正在访问的临界资源

> [!question] 全局共享变量？局部变量？只读数据？CPU？是否是临界资源
> 全局共享变量是临界资源, 其余不是



### 2.1 临界区问题的解法需满足

1. **Mutual Exclusion (互斥)**: 若进程 Pi 在其临界区内执行, 则其他进程不能在自己的临界区内执行
2. **Progress (空闲让进)**: 若无进程在临界区执行且有进程想进入, 则选择哪个进程进入, 不能无限推迟
3. **Bounded Waiting (有限等待)**: 一个进程提出进入请求后, 其他进程进入临界区的次数必须有上限
4. **Block and Wait (让权等待)**: 当一个进程无法进入临界区时, 应当主动放弃CPU使用权, 进入阻塞状态, 而不是持续占用CPU等待

> [!note] 补充说明
>
> 假设每个进程以非零速度执行, 但不对 N 个进程的相对速度做假设

>[!info] 同步机制的实现方法: 软件方法、硬件方法、信号量方法、管程方法

## 3. 软件实现方法

### 3.1 单标志法 (Algorithm 1)

设置公共整型变量 `turn`, 指示允许进入临界区的进程编号 (`turn = i` 允许 Pi 进入); 退出临界区时交给另一个进程 (`turn = j`)

```
// Process Pi:                     // Process Pj:
do {                               do {
    while (turn != i);                 while (turn != j);
    critical section                   critical section
    turn = j;                          turn = i;
    remainder section                  remainder section
} while (1);                       } while (1);
```

- Mutual Exclusion ✅  Bounded Waiting ✅  **Progress ❌** 
![](../assets/eee378b12164271bb9a1f32d.png)
- 缺点: 必须**轮替进入**临界区, 不满足空闲让进

### 3.2 双标志后检查法 (Algorithm 2)

设置布尔数组 `flag[2]` 标记进入意愿 (`flag[i]=true` 表示 Pi 想进入); **先表达自己的意愿, 再轮询对方**

```
// Process Pi:                     // Process Pj:
do {                               do {
    flag[i] = true;                    flag[j] = true;
    while (flag[j]);                   while (flag[i]);
    critical section                   critical section
    flag[i] = false;                   flag[j] = false;
    remainder section                  remainder section
} while (1);                       } while (1);
```

>[!danger]
>一个`flag[i]` 同时表达了占有 与 意愿进入 两种语义

- Mutual Exclusion ✅  **Progress ❌** **Bounded Waiting** ❌
	- Bounded Waiting 从次数上定义满足, 但是从时间定义上不满足
- 缺点: 双方都先表达意愿后互等, **可能导致双方都不能进入** (违反空闲让进)

### 3.3 双标志先检查法 (Algorithm 3)

先轮询对方是否想进入, 确定对方不想进入后再表达意愿并进入

```
// Process Pi:                     // Process Pj:
do {                               do {
    while (flag[j]);                   while (flag[i]);
    flag[i] = TRUE;                    flag[j] = TRUE;
    critical section                   critical section
    flag[i] = FALSE;                   flag[j] = FALSE;
    remainder section                  remainder section
} while (1);                       } while (1);
```

- **Mutual Exclusion ❌**  Progress ✅
- 缺点: 双方可能同时通过检查并同时进入, **违反互斥**

### 3.4 Peterson's Solution

**两进程解法:** 假设 `LOAD` 和 `STORE` 指令是**原子的**; 共享两个变量:
- `int turn` —— 轮到谁进入临界区
- `boolean flag[2]` —— `flag[i] = true` 表示 Pi 准备进入

**思想:** 结合单标志法和双标志后检查法 —— 首先表达自身意愿 (`flag[i]=true`), 之后设置 `turn = j` 谦让对方
- 若双方都想进入, turn 只能等于一个值, 由 turn 决定谁进入 
- 若一方不想进入 (`flag[i]=false`), 对方可直接进入

```
// Process Pi:
while (true) {
    flag[i] = TRUE;
    turn = j;
    while (flag[j] && turn == j);   // 对方想进 且 刚好轮到对方 → 等待
    CRITICAL SECTION
    flag[i] = FALSE;
    REMAINDER SECTION
}
```

>[!danger] 不满足**让权等待**

>[!bug]- ⚠️ 现代 CPU 架构存在**乱序访问**问题, Peterson 算法在真实机器上无法保证正确
> ![](../assets/69f9e10ffbc612211b0d725a.png)
> - 使用 Memory barrier (内存栅栏): 防止乱序访问
>   ![](../assets/69e6edbe8e4ec90673bbba56.png)

>[!warning] Perterson 的缺点
>1. 不满足让权访问
>2. 原始算法只适用于两个进程
>3. 依赖内存访问顺序


### 3.5 Bakery Algorithm (面包房算法, Lamport)

Dijkstra's concurrent programming problem :
1. 任何时间, 最多只能有一个进程进入 critical section
2. 每个进程最终都会进入critical section
3. 每个进程都能停在noncritical section
4. 不能对进程的速度做任何假设

**基本思想:** 多进程 (n 个) 解法, 模拟面包房取号排队:

- 进入临界区前进程取号, **号码最小者进入**
- 对于$P_i, P_j$如果得到了相同的号码, 若i < j, 则$P_i$进入
- 该编号方案始终按照枚举顺序生成递增数字
	
- 数据结构: `boolean choosing[n]` (是否正在取号, 初始 false)、`int number[n]` (取到的号码, 初始 0)
- 序对比较: (a,b) < (c,d) ⟺ a < c, 或 a == c 且 b < d

```
do {
    choosing[i] = true;
    number[i] = max{number[0],...,number[n-1]} + 1;  // 取号
    choosing[i] = false;
    for (j = 0; j < n; j++) {
        while (choosing[j]);                                    // 等对方取完号
        while ((number[j] != 0) && (number[j],j) < (number[i],i)); // 有更小的号在等
    }
    CRITICAL SECTION
    number[i] = 0;   // 释放
    REMAINDER SECTION
} while(1);
```

>[!hint] 满足 互斥, 空闲让进, 优先等待; 不满足让权等待 (软件层面的算法都无法实现让权等待)

## 4. Synchronization Hardware

> [!hint] 许多系统对临界区编码提供硬件上的支持
> 1. 关中断的方法: 针对单处理器
> 2. 提供原子指令

### 4.1 Disable Interrupts (关中断法/中断屏蔽法)

进入临界区前直接屏蔽中断, 使用完毕再打开中断

```
while (true) {
    Disable Interrupts;
    critical section;
    Enable Interrupts;
    remainder section;
}
```

缺点:
- **影响系统效率**: 滥用会严重影响 CPU 执行效率
- **不适用于多 CPU 系统**: 只适用于单 CPU 系统
- **安全性问题**: 关中断期间可能错过重要中断请求, 影响系统稳定性

### 4.2 TestAndSet 指令

原子地测试并修改一个字的值:

```
boolean TestAndSet (boolean *target) {
    boolean rv = *target;
    *target = TRUE;
    return rv;
}
```

用法: 共享 `boolean lock = false`

```
while (true) {
    while (TestAndSet(&lock));  // busy wait
    // critical section
    lock = FALSE;
    // remainder section
}
```

- Mutual Exclusion ✅  Progress ✅  **Bounded Waiting ❌**

### 4.3 Swap 指令

原子交换两个字的内容:

```
void Swap (boolean *a, boolean *b) {
    boolean temp = *a;
    *a = *b;
    *b = temp;
}
```

用法: 每个临界资源设全局 `lock`(初值 false), 每个进程设局部变量 `key`

```C
while(true){
	key = TRUE;
	while(key == TRUE)
		Swap(&lock, &key);  // key == true && lock == false 时才能进入
	
	// critical section
	
	lock = FALSE;
	
	// remainder section
}
```

- Mutual Exclusion ✅  Progress ✅  **Bounded Waiting ❌**

### 4.4 compare_and_swap (CAS) 指令

```C
int compare_and_swap (int *value, int expected, int new_value) {
    int temp = *value;
    if (*value == expected)
        *value = new_value;   // 仅当当前值 == expected 才写入
    return temp;              // 返回原值
}
```

Solution: 将`lock`初始化为0
```C
while(true){
	while(compare_and_swap(&lock, 0, 1)!=0)
		;
	
	// critical section
	
	lock = 0;
	
	// remainder section
}
```

Mutual Exclusion ✅  Progress ✅  **Bounded Waiting ❌**

**Bounded-waiting 版 CAS**: 增加布尔数组 `waiting[n]` 作为排队队列, 临界区退出后按序扫描 `(j = (i+1) % n; ...)` 找到下一个等待者并放行 

```C
while(true){
	waiting[i] = true;
	key = 1;
	while(waiting[i] && key == 1)
		key = compare_and_swap(&lock, 0, 1);
	waiting[i] = false;
	
	// critical section
	
	j = (i+1) % n;
	while((j != i) && !waiting[j])
		j = (j+1) % n;
	
	if(j==i)
		lock = 0;
	else
		waiting[j] = false;
		
	// remainder sectionx
}
```

满足 Mutual Exclusion, Progress, bounded Waiting
### 4.5 Mutex Locks

- 之前的解法复杂且应用程序员难以直接使用, OS 设计者提供软件工具
- **mutex lock (互斥锁)**: 最简单的方式, 用布尔变量表示锁是否可用
```C
while(true){
	acquire lock
	
	critical section
	
	release lock
	
	remainder section
	
}
```
- 通过 `acquire()` / `release()` 保护临界区, 二者必须**原子** (通常用 compare-and-swap 等硬件原子指令实现)

```
acquire() {                    release() {
    while (!available);            available = true;
    available = false;         }
}
```

由于 `acquire()` 中是忙等待 (busy waiting), 这种锁又称 **spinlock (自旋锁)**

| 特性       | 自旋互斥锁                    | 阻塞互斥锁              |
| -------- | ------------------------ | ------------------ |
| 等待方式     | 忙等待 (自旋)                 | 阻塞 (线程挂起, 等待唤醒)    |
| CPU 使用效率 | 锁持有时间短时效率高, 长时间等待浪费 CPU  | 等待时不占 CPU, 适合长时间持锁 |
| 适用场景     | 短临界区, 内核中断上下文, 实时性要求高的场景 | 长临界区, 用户态多线程/多进程   |
| 上下文切换    | 无上下文切换, 不支持睡眠            | 可能上下文切换, 支持睡眠      |
| 系统开销     | 无调度器开销                   | 涉及调度器, 开销较高        |

硬件方法总结:
- 优点: 适用于任意数目进程 (单/多处理器); 简单易验证; 可支持多个临界区 (每个配一个布尔变量)
- 缺点: 耗费 CPU 时间, 不能实现"让权等待"; 可能不满足有限等待 (随机选一个等待者, 有的进程可能一直选不上); 可能死锁

## 5. Semaphores 信号量

**Semaphore S**: 整型变量, 只能通过两个**不可分割 (原子) 的操作**访问:
- `wait(S)` / `signal(S)`, 最初称为 **P()** (Proberen 测试) 和 **V()** (Verhogen 增加)

```
wait (S) {              signal (S) {
    while (S <= 0);         S++;
        ; // no-op      }
    S--;
}
```

### 5.1 信号量类型

- **Counting semaphore (计数型)**: 整值可取任意范围
- **Binary semaphore (二进制型)**: 只能取 0 和 1, 又称 mutex locks
- 计数信号量可用二进制信号量实现; 另有 AND 型信号量、信号量集等

### 5.2 用法

**互斥**: 

```C
Semaphore S; // initialized to 1
P1{
wait(S);
Critical Section
signal(S);
Remainder Section
}

P2{
wait(S);
Critical Section
signal(S);
Remainder Section
}
```

**同步 (前驱关系)**: P1 的 S1 须在 P2 的 S2 之前执行 

```c
Semaphore S; // initialized to 0
P1{
	S1;
	Signal(S);
}
P2{
	Wait(S);
	S2;
}
```

>[!tip] 如何选取信号量
>- Four rooms, four identical keys, 需要多少个信号量?
>	1个就可以
>- Four rooms, each with a unique key
>	 需要4个

资源建模经验:
- 多个**完全相同的同类资源**: 1 个计数信号量, 初值 = 资源总数
- 多个**互相独立、互不相同的临界资源**: 每个资源单独一个信号量 (否则会导致访问冲突, 无法保证互斥)

### 5.3 信号量的物理含义与使用规则

- `S.value > 0`: 有 S.value 个资源可用
- `S.value = 0`: 无资源可用 / 不允许进程再进入临界区
- `S.value < 0`: |S.value| 表示等待队列中的进程数

规则:
- wait、signal 必须**成对出现**
- 互斥操作时, wait/signal 位于**同一进程**; 同步操作时则**分处不同进程**
- 两个相邻 wait 的**顺序至关重要** (同步 wait 应放在互斥 wait 之前); 两个相邻 signal 的顺序无关紧要

### 5.4 Implementation

必须保证没有两个进程同时在同一信号量上执行 wait/signal 

其本身又成为临界区问题, 可用自旋锁保护, 代码短、忙等待少

applications 可能在 critical section 中会消耗许多的时间, 所以这不是一个good solution


>[!example] 忙等版本
>![](../assets/40ef77adb5ecc3b73ba19bc3.png)

>[!example] 非忙等版本
> 每个信号量关联一个**等待队列**:
> ```C
>  struct semaphore{
> 	 value;
> 	 pointer to a linked-list of PCBs;
>  }
> ```
> Two operations:
> - `block (sleep)`: 将进程放入相应等待队列
> - `wakeup`: 从等待队列取出一个进程放入 ready queue
> 
> Implementation of wait:
> ```C
> wait(S){
> 	S.value --;
> 	if(S.value < 0){
> 		block(P)
> 	}
> }
> ```
> Implementation of signal:
> ```C
> signal(S){
> 	S.value++;
> 	if(S.value <= 0){
> 		wakeup(P);}
> 	}
> }
> ```
> 

>[!danger]- lost wake-up problem
>![](../assets/3bee98d0175683be64564fb3.png)
>假设有两个进程 A 与 B, 其中 A正在critical section工作, B发现`s->count == 0`, 将要执行`sleep()`时发生了一次调度 (此时B还未被加入`waiting queue`), 进程 A开始运行, 运行`wakeup(s)`命令后, `waiting queue`为空, 那么此时就发生了**`lost wake-up problem`** , 即资源空闲, 且有进程在等待, 但是得不到唤醒
>
>解决方式 1:
>![](../assets/e81763b363e753a1a52985fe.png)
>能够避免lost wake-up problem, 但会产生死锁
>
>解决方式 2: 释放自己的锁
>![](../assets/97321a3b96a81bff75900fe9.png)

### 5.5 Deadlock and Starvation

- **Deadlock**: 两个或多个进程无限期等待一个只能由等待进程之一引发的事件

> [!example]- 示例
>
> 例: S、Q 初值均为 1; P0: wait(S); wait(Q); ... P1: wait(Q); wait(S); ... → 可能互相等待

- **Starvation (饥饿/无限期阻塞)**: 进程可能永远不被从其挂起的信号量队列中移除

## 6. Classical Problems of Synchronization

### 6.1 Bounded-Buffer Problem

Producer-Consumer 问题: N size 缓冲区, 每个可放一个 item。buffer 为共享资源

考虑互斥 and 同步, 三个信号量:
- `mutex` = 1 (缓冲区互斥)
- `full` = 0 (计数满缓冲区)
- `empty` = N (计数空缓冲区)

```C
// Producer:                    // Consumer:
while (true) {                  while (true) {
    // produce an item              wait (full);
    wait (empty);                   wait (mutex);
    wait (mutex);                   // remove an item
    // add the item                 signal (mutex);
    signal (mutex);                 signal (empty);
    signal (full);                  // consume the item
}                               }
```

### 6.2 Readers-Writers Problem (读者优先)

一个数据集被多个并发进程共享:
- **Readers**: 只读, 不更新
- **Writers**: 可读可写

要求: 允许多个 reader 同时读; 同一时刻只允许**一个 writer** 访问, 但是读者优先
- writer等待时, 如果又来了其它reader, 应该writer等所有reader读完

Action:
- Read, Write

共享数据: 
- 数据集
- `readcount`(初值 0)
- `mutex`(初值 1, 保护 readcount 更新)
- `wrt`(初值 1, 实现对数据集的互斥访问)

```C
// Writer:                       // Reader:
while (true) {                   while (true) {
    wait (wrt);                      wait (mutex);
    // writing is performed          readcount++;
    signal (wrt);                    if (readcount == 1) wait (wrt);// 第一个读者锁写
}                                    signal (mutex);
                                    // reading is performed
                                    wait (mutex);
                                    readcount--;
                                    if (readcount == 0) signal (wrt); // 最后一个读者放行写
                                    signal (mutex);
                                }
```

### 6.3 Dining-Philosophers Problem (哲学家进餐)

5 位哲学家围坐, 5 根筷子, 左右两根筷子都拿起来, 才能进行吃饭

共享数据: `semaphore chopstick[5]` 初始化为 1

![](../assets/7f2724e20234dd28cec3bf8c.png)

```C
// Philosopher i:
while (true) {
    wait (chopstick[i]);
    wait (chopstick[(i + 1) % 5]);
    // eat
    signal (chopstick[i]);
    signal (chopstick[(i + 1) % 5]);
    // think
}
```

问题: 每人先拿起左筷子 → **Deadlock**!

可能的解决: 只允许 4 个同时吃饭 / 其中一位**反序**拿筷子 / AND 信号量 / 奇数 ID 与偶数 ID 设置相反的拿筷子顺序

### 6.4 Problems with Semaphores

正确使用信号量很困难, 错误用法如:
- `signal(mutex) ... wait(mutex)` (顺序颠倒)
- `wait(mutex) ... wait(mutex)` (重复请求)
- 遗漏 `wait(mutex)` 或 `signal(mutex)` (或两者都漏)

## 7. Monitors

**Monitor (管程)**: 一种**高层抽象**, 为进程同步提供方便有效的机制

**任一时刻只有一个进程能在 monitor 内活动** (其他进程可在 monitor 内睡眠)

![](../assets/1c4dd26f51691af6c325b3c8.png)

```C
monitor monitor-name {
    // shared variable declarations
    procedure P1 (...) { ... }
    ...
    procedure Pn (...) { ... }
    Initialization code (...) { ... }
}
```

### 7.1 Condition Variables

条件变量 `condition x, y;`, 两种操作:
- `x.wait()`: 调用该操作的进程被**挂起**
- `x.signal()`: **恢复**一个 (若有) 调用过 `x.wait()` 的进程
![675](../assets/3672f7b594176dfa29b00612.png)
### 7.2 Solution to Dining Philosophers (Monitor 版)

![](../assets/ecd8bc49fc4fd989c6ad6e9d.png)

- `test`: 测试哲学家 i, 能否eating

> [!warning] 仍然可能饥饿
>
> 注: 当左右哲学家持续进餐时, self[i] 仍可能饥饿
