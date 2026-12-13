# Threads 线程

线程（thread）是 CPU 调度的基本单位。**一个进程**可以包含**一个或多个线程**：**同一进程的线程共享代码、数据、堆和打开文件等资源**，但每个线程拥有独立的执行状态。

```table-of-contents
```

## 1. Overview 概览

### 1.1 为什么需要线程

以 Web 浏览器为例，获取数据、显示页面和处理用户输入都会阻塞。若单线程按顺序执行，为提高响应性只能把每项操作拆得非常细，并不断轮询事件；这样检查次数很多，效率仍然较低。
![](../assets/24e9bb6ed2c576d4bb6c1729.png)![](../assets/354d8dcb152be8c45c2f3ff6.png)
多线程将这些任务拆成独立执行流：
![](../assets/bc6c5a2844708cf45d138cc9.png)

OS 调度这些线程，使程序在等待 I/O 时仍可执行其他工作，从而同时兼顾响应性与较大的执行粒度。

### 1.2 Single and Multithreaded Processes
![](../assets/d376a982a354d440c80495f9.png)


### 1.3 Benefits 优点

- **Responsiveness，响应性**：一个线程阻塞时，其他线程仍可继续处理交互或工作。
- **Resource sharing，资源共享**：线程可直接共享进程的内存中代码和数据。
- **Economy，经济性**：创建/切换线程(Thread)通常比创建/切换进程(Process)开销小。
- **利用多处理器架构**：多线程可提高并发度，并在多核 CPU 上实现并行执行。

### 1.4 Concurrency 与 Parallelism

- **Concurrency，并发**：多个任务在时间上交错推进，即使单核也能通过切换实现。
- **Parallelism，并行**：多个任务在多个 CPU core 上真正同时执行。

多线程首先提供并发；在多核机器上，线程还可以并行运行。
![](../assets/a9d107cd7013bf42e2890e44.png)
![](../assets/134fbb115b524b2e1367a922.png)

### 1.5 User Threads

线程管理由用户级线程库进行:

- POSIX Pthreads
- Win32 threads
- Java threads

### 1.6 Kernel Threads

由kernel支持, 几乎现在所有的操作系统都实现了kernel threads

用户线程与内核线程之间的映射方式，决定了阻塞行为、并发能力和管理开销。

## 2. Multithreading Models 多线程模型

### 2.1 Many-to-One 多对一模型

多个用户线程映射到一个内核线程。

![多对一模型](../assets/5dedd914fb1107e0fc6a4303.png)

- 线程管理位于用户态，开销较小。
- 任一线程执行阻塞系统调用时，整个进程都会阻塞。
- 内核只能同时调度一个线程，因此无法利用多核并行。
- 示例：Solaris Green Threads、GNU Portable Threads。

### 2.2 One-to-One 一对一模型

每个用户线程映射到一个内核线程。

![](../assets/23cc2acca98d5f791363d567.png)

- 内核可以同时调度多个线程，支持真正并发/并行。
- 一个线程阻塞不会阻塞整个进程。
- 创建大量线程会增加内核资源和创建开销。
- 示例：Windows NT/XP/2000、Linux、Solaris 9 之后。

### 2.3 Many-to-Many 多对多模型

多个用户线程映射到多个内核线程。OS 为应用提供适量的内核线程，线程库在这些线程上调度用户线程。

![](../assets/5b403a9b41067766aaccf2ae.png)

- 比一对一更灵活，避免为每个用户线程都创建内核线程。
- 既可支持多个线程并发执行，也可控制内核线程数量。
- 示例：Solaris 9 之前；Windows NT/2000 搭配 ThreadFiber。

> [!example] 示例
>
>![](../assets/fa768cf6ae181dc4e55c25b8.png)
>![](../assets/c1bb939a892e76ddb17280e6.png)

### 2.4 Two-level 两层模型

两层模型与多对多相似，但允许某个用户线程 **bound，绑定** 到指定的内核线程。

![](../assets/548b0f58844dbbb07cc96821.png)

- 适用于需要保证某个用户线程具有内核调度实体的场景。
- 示例：IRIX、HP-UX、Tru64 UNIX、Solaris 8 及更早版本。

### 2.5 模型比较

| 模型 | 主要优点 | 主要限制 |
| --- | --- | --- |
| Many-to-One | 用户态管理效率高 | 阻塞系统调用会阻塞全部线程；不能多核并行 |
| One-to-One | 并发性高，阻塞影响范围小 | 创建线程成本高 |
| Many-to-Many | 灵活平衡并发能力与资源消耗 | 实现和运行时管理更复杂 |

## 3. Threading Issues 线程相关问题

### 3.1 `fork()` 与 `exec()` 的语义

多线程进程调用 `fork()` 时，需要定义子进程复制范围：

- 只复制调用 `fork()` 的线程。
- 复制父进程的所有线程。

部分 UNIX 系统提供两种 `fork()` 版本。`exec()` 会用一个新程序替换**整个进程**的地址空间，因此执行后原进程中的全部线程均被替换。

### 3.2 Thread Cancellation 线程取消

线程取消指在线程执行完成之前终止它。

- **Asynchronous cancellation，异步取消**：立即终止目标线程。响应快，但目标线程可能正持有锁或处于资源更新中，风险较大。
- **Deferred cancellation，延迟取消**：目标线程定期检查取消标志，在安全点自行退出。它更便于清理资源与维持一致性。

### 3.3 Signal Handling 信号处理

UNIX 使用 signal 通知进程发生了某个事件。流程为：事件产生 signal → signal 投递给进程 → signal handler 处理。

signal 可由同步事件或异步事件引发。多线程进程中可采取以下投递策略：

- 投递给与该 signal 相关的线程。
- 投递给进程中的每个线程。
- 投递给进程中的指定线程。
- 指定专门线程接收该进程的所有 signal。

### 3.4 Thread Pools 线程池

线程池预先创建一组线程，它们等待并执行到来的任务。

- 复用现有线程通常比为每个请求新建线程更快。
- 线程数量受池大小限制，避免请求过多时无限创建线程。

### 3.5 Thread-Specific Data，TLS

**Thread-Local Storage（TLS）** 为每个线程提供自己的数据副本。它与 static data 有相似之处，但每个线程看到的是独立值。

TLS 特别适合线程池：任务执行代码往往不能控制线程的创建，但仍需要保存每个线程自己的状态。

### 3.6 Scheduler Activations 调度器激活

多对多和两层模型需要内核与用户态线程库协作，保证分配给应用的内核线程数量合适。

- **LWP（Lightweight Process）**：连接用户线程库与内核线程的虚拟处理器。
- **upcall**：内核通知线程库的通信机制。
- **upcall handler**：线程库处理 upcall 的处理程序。

例如，当应用线程即将阻塞时，内核触发 upcall；线程库据此调整可运行线程与内核线程的对应关系。

## 4. Thread Libraries 与平台实现

### 4.1 Pthreads

**Pthreads** 是 POSIX 标准（IEEE 1003.1c）定义的线程创建与同步 API。它规定线程库的行为，具体实现可由系统或库提供。

- 常见于 Solaris、Linux、macOS 等 UNIX 系统。
- Pthreads 可以实现为用户级线程库，也可以实现为内核级线程库。

### 4.2 Windows XP Threads

Windows XP 使用一对一映射。每个线程包含：

- Thread ID
- Register set
- 独立的 user stack 与 kernel stack
- 私有数据存储区

寄存器集、两个栈和私有存储区合称线程的 **context，上下文**。相关主要数据结构包括 `ETHREAD`、`KTHREAD` 与 `TEB`。

### 4.3 Linux Threads

Linux 通常将线程称为 **tasks**。线程通过 `clone()` 系统调用创建；`clone()` 可以让子 task 与父 task（进程）共享地址空间。

### 4.4 Java Threads

Java 线程由 JVM 管理，创建方式包括：

- 继承 `Thread` 类。
- 实现 `Runnable` 接口。

Java 线程具有由 JVM 管理的生命周期状态；具体调度与底层 OS 的线程实现有关。

## 5. 总结

- Thread 是进程内的执行流，资源共享使其轻量且适合并发任务。
- 映射模型决定用户线程如何获得内核调度能力。
- 多线程设计需处理取消、信号、线程本地数据和资源限制等问题。
- Pthreads、Windows、Linux 和 Java 提供不同层次的线程 API 与实现机制。
