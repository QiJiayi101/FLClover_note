## Process

```table-of-contents
```

## 1. Process Concept

OS 实现大量程序时: 
- **Batch system(批处理系统)**
- **Time-sharing system(时间共享系统)**
![](../assets/868ef324d9488542a121b078.png)

**进程(Process)**: 执行中的程序;

进程包括:
- text section(code)
- data section(global vars)
- stack(function parameters, local vars, return addresses)
- heap(dynamically allocated memory)
- program counter
![](../assets/4bee973b09cb623eea54178d.png)


**进程的状态**:
- `new`: 进程被创建
- `running`: 指令正在执行
- `ready`: 进程已经加载到主存中, 等待被分配一个处理器
- `waiting/blocked`: 等待或者堵塞等待一些事件发生
- `terminated`: 结束执行
![](../assets/1c4f6f29a5e3237ea1543390.png)

### 1.1 Process Control Block

**PCB**: 保存了每个进程相关信息
- Process state
- Program counter
- Contents of CPU registers
- CPU scheduling information
- Memory-management information
- Accounting information
- I/O status information
![](../assets/c21a85bf46f2c7c0fc7ce11e.png)

![](../assets/a5fc2f682cdac687e79c69f5.png)
## 2. Process Scheduling

### 2.1 Process Scheduling Queue

1. `Job queue`：系统中所有进程的集合，保存`PCB`
2. `Ready queue`:  内存中ready and waiting to execute 的进程集合
3. `Device queue`：等待 I/O 设备的进程 集合
![](../assets/ddaa83ea0aaaf5ab2b3726a0.png)![](../assets/5b7dc2e91e8c074ad71f5468.png)

### 2.2 Schedulers

- Long-term scheduler ：选择哪个process应该被加载到内存中
	- 不被频繁调用 (s)
- Short-term scheduler: 选择哪个process应该被执行， 分配CPU
	- 被频繁调用 （ms）
![](../assets/89bbdbdea18c4b4e5351b750.png)

- Medium-Term Scheduling：操作系统可以暂时将某些进程从内存中换出（Swap Out），降低内存压力；在合适的时候再换入（Swap In），使其重新参与调度
![](../assets/49807cb89556b62639e95093.png)

Process 可以分为：
- I/O bound，I/O 密集型
- COU bound， CPU 密集型

## 3. Operations of Process

### 3.1 Creation

Parent process 可以 创建 Children process，最终形成 trees of process

- 资源共享：
	- 共享所有资源
	- Children 分享 Parent的子集
	- 不共享资源
- Execution：
	- 并行执行
	- Parent 等待 Children 完成
- 地址空间:
	- Child是Parent的副本
	- Child有一个新的program加载

UNIX examples：
- **fork**：创建新线程
- **exec**：在fork之后， 用新程序代替现在Children Process 的内存空间
![](../assets/aab047b7a883416ec6145c25.png)

![](../assets/11c0845a33b196d0262b7ccc.png)


## 4. Cooperation Processes

independent process：不会影响其它进程，也不会被其它进程影响

cooperation process：可能影响其它进程，也可能被其它进程影响

![689](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb\(13%2C%2013%2C%2013\)%22%20viewBox%3D%220%200%20340%20108%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Crect%20x%3D%223%22%20y%3D%2220%22%20width%3D%22110%22%20height%3D%2264%22%20rx%3D%228%22%20fill%3D%22%23DCEBFF%22%20stroke%3D%22%2380A8D9%22%2F%3E%3Ctext%20x%3D%2258%22%20y%3D%2243%22%20text-anchor%3D%22middle%22%20font-size%3D%2213%22%20font-weight%3D%22600%22%20fill%3D%22%23244A76%22%3EProcess%20P1%3C%2Ftext%3E%3Ctext%20x%3D%2258%22%20y%3D%2262%22%20text-anchor%3D%22middle%22%20font-size%3D%2211%22%20fill%3D%22%23244A76%22%3E%E8%AF%BB%E5%8F%96%E6%96%87%E4%BB%B6%3C%2Ftext%3E%3Cpath%20d%3D%22M113%2052%20H224%20M217%2047%20L224%2052%20L217%2057%22%20fill%3D%22none%22%20stroke%3D%22currentColor%22%20stroke-width%3D%221.6%22%2F%3E%3Ctext%20x%3D%22169%22%20y%3D%2241%22%20font-size%3D%2211%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%3E%E6%95%B0%E6%8D%AE%E4%BC%A0%E9%80%92%3C%2Ftext%3E%3Crect%20x%3D%22225%22%20y%3D%2220%22%20width%3D%22112%22%20height%3D%2264%22%20rx%3D%228%22%20fill%3D%22%23DDF3E6%22%20stroke%3D%22%237CB898%22%2F%3E%3Ctext%20x%3D%22281%22%20y%3D%2243%22%20text-anchor%3D%22middle%22%20font-size%3D%2213%22%20font-weight%3D%22600%22%20fill%3D%22%23275F45%22%3EProcess%20P2%3C%2Ftext%3E%3Ctext%20x%3D%22281%22%20y%3D%2262%22%20text-anchor%3D%22middle%22%20font-size%3D%2211%22%20fill%3D%22%23275F45%22%3E%E5%88%86%E6%9E%90%E6%95%B0%E6%8D%AE%3C%2Ftext%3E%3C%2Fsvg%3E)
### 4.1 Producer-Consumer Problem

![696](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb\(13%2C%2013%2C%2013\)%22%20viewBox%3D%220%200%20340%20120%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Crect%20x%3D%222%22%20y%3D%2228%22%20width%3D%2292%22%20height%3D%2256%22%20rx%3D%228%22%20fill%3D%22%23DDEBFF%22%20stroke%3D%22%2387A9D6%22%2F%3E%3Ctext%20x%3D%2248%22%20y%3D%2250%22%20text-anchor%3D%22middle%22%20fill%3D%22%23284A77%22%20font-size%3D%2212%22%20font-weight%3D%22600%22%3EProducer%3C%2Ftext%3E%3Ctext%20x%3D%2248%22%20y%3D%2268%22%20text-anchor%3D%22middle%22%20fill%3D%22%23284A77%22%20font-size%3D%2210%22%3E%E7%94%9F%E4%BA%A7%E6%95%B0%E6%8D%AE%3C%2Ftext%3E%3Crect%20x%3D%22118%22%20y%3D%2228%22%20width%3D%22105%22%20height%3D%2256%22%20rx%3D%228%22%20fill%3D%22%23FFF0D5%22%20stroke%3D%22%23D8AF6F%22%2F%3E%3Crect%20x%3D%22124%22%20y%3D%2243%22%20width%3D%2221%22%20height%3D%2226%22%20rx%3D%222%22%20fill%3D%22%23E7B86F%22%20stroke%3D%22%23C39959%22%2F%3E%3Crect%20x%3D%22148%22%20y%3D%2243%22%20width%3D%2221%22%20height%3D%2226%22%20rx%3D%222%22%20fill%3D%22%23E7B86F%22%20stroke%3D%22%23C39959%22%2F%3E%3Crect%20x%3D%22172%22%20y%3D%2243%22%20width%3D%2221%22%20height%3D%2226%22%20rx%3D%222%22%20fill%3D%22%23E7B86F%22%20stroke%3D%22%23C39959%22%2F%3E%3Crect%20x%3D%22196%22%20y%3D%2243%22%20width%3D%2221%22%20height%3D%2226%22%20rx%3D%222%22%20fill%3D%22%23FFFFFF%22%20stroke%3D%22%23C39959%22%2F%3E%3Crect%20x%3D%22248%22%20y%3D%2228%22%20width%3D%2290%22%20height%3D%2256%22%20rx%3D%228%22%20fill%3D%22%23DDF3E6%22%20stroke%3D%22%2388B99D%22%2F%3E%3Ctext%20x%3D%22293%22%20y%3D%2250%22%20text-anchor%3D%22middle%22%20fill%3D%22%23265C43%22%20font-size%3D%2212%22%20font-weight%3D%22600%22%3EConsumer%3C%2Ftext%3E%3Ctext%20x%3D%22293%22%20y%3D%2268%22%20text-anchor%3D%22middle%22%20fill%3D%22%23265C43%22%20font-size%3D%2210%22%3E%E6%B6%88%E8%B4%B9%E6%95%B0%E6%8D%AE%3C%2Ftext%3E%3Cpath%20d%3D%22M94%2056%20H115%20M109%2051%20L115%2056%20L109%2061%20M223%2056%20H245%20M239%2051%20L245%2056%20L239%2061%22%20stroke%3D%22currentColor%22%20stroke-width%3D%221.6%22%20fill%3D%22none%22%2F%3E%3Ctext%20x%3D%22170%22%20y%3D%2218%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2212%22%3EBuffer%EF%BC%88%E7%BC%93%E5%86%B2%E5%8C%BA%EF%BC%89%3C%2Ftext%3E%3Ctext%20x%3D%22170%22%20y%3D%22107%22%20text-anchor%3D%22middle%22%20fill%3D%22currentColor%22%20font-size%3D%2211%22%3E%E7%94%9F%E4%BA%A7%20%E2%86%92%20%E5%AD%98%E5%85%A5%E7%BC%93%E5%86%B2%E5%8C%BA%20%E2%86%92%20%E5%8F%96%E5%87%BA%E6%B6%88%E8%B4%B9%3C%2Ftext%3E%3C%2Fsvg%3E)
Buffer：
- Bounded
- Unbounded
![](../assets/ea0ec86813c52b9d643d9797.png)

> [!info] 环形缓冲区指针
>
> `in`: 下一次写入位置
> `out`: 下一次读取位置

> [!tip] 保留一个空位的原因
>
> 保留一个位置, 用于区分缓冲区空与缓冲区满

![](../assets/75404bf65d22a47645ed895b.png)

## 5. Interprocess Communication，IPC

**IPC**: 操作系统提供的进程 交流 和 异步 的 **mechanism**

两种 models：
- message passing
	- **send** and **receive**
	- 先建立 **communication link**， 再通过 **send receive** 来交换信息
- shared memory
![](../assets/271a2d8b8972f6ead4828fda.png)



### 5.1 Direct Communication

进程必须**显式**的为彼此命名
- `send(P,message)`
- `receive(Q,message)`

communication link：
- 自动建立
- 一个link只与一对processes 建立联系
- 一对 processes 只存在一个 link
- 通常是双向的

### 5.2 Indirect Communication

Message 发送 、接收 通过 **mailboxes(also ports)**
- 每个`mailbox`有一个独一无二的ID
- 只有共享一个mailox, 进程之间才可以通信

communication link:
- 当且仅当共享一个 mailbox ， link 建立
- 可与多个进程关联；一对进程也可以共享多个 communication links
- link 可以是单向或双向的

#### Mailbox 的基本操作

- 创建新的 mailbox
- 通过 mailbox 发送和接收消息
- 销毁 mailbox

对应 primitives：

- `send(A, message)`：向 mailbox `A` 发送消息
- `receive(A, message)`：从 mailbox `A` 接收消息

#### Mailbox Sharing

若 `P1`、`P2`、`P3` 共享 mailbox `A`，`P1` 发送消息，而 `P2`、`P3` 都在接收，则需要决定谁获得该消息。常见处理方式：

1. 限制一个 link 最多只关联两个进程。
2. 同一时刻只允许一个进程执行 `receive`。
3. 由系统任意选择接收者，并通知发送者实际的接收者。

### 5.3 Synchronization

消息传递可以是 **blocking（阻塞，同步）** 或 **non-blocking（非阻塞，异步）**：

- **blocking send**：发送方会等待，直到接收方收到消息。
- **blocking receive**：接收方会等待，直到有消息可接收。
- **non-blocking send**：发送后立即继续执行。
- **non-blocking receive**：立即返回一条有效消息，或返回 `null`。

阻塞的 `send` 与 `receive` 配对时称为 rendezvous，会使双方在消息交接处同步。

### 5.4 Buffering

通信链路上可以维护一个消息队列，队列容量决定发送方是否需要等待：

| 缓冲方式 | 队列容量 | 发送方行为 |
| --- | --- | --- |
| Zero capacity，零容量 | 0 条消息 | 必须等待接收方 |
| Bounded capacity，有界容量 | 最多 `n` 条消息 | 队列满时等待 |
| Unbounded capacity，无界容量 | 理论上无限 | 发送方不因队列满而等待 |

## 6. Communication in Client-Server Systems

客户端-服务器系统中的常见通信方式：

- **Sockets，套接字**
- **RPC（Remote Procedure Call，远程过程调用）**
- **RMI（Remote Method Invocation，远程方法调用）**

### 6.1 Sockets 套接字

**socket** 是通信端点，由 IP 地址和端口号组合表示：

`161.25.19.8:1625`

表示主机 `161.25.19.8` 上的端口 `1625`。通信发生在一对 sockets 之间；IP 用于定位主机，port 用于定位主机上的具体服务或进程。
![](../assets/fb9553bba394be1d0e6e24c8.png)
### 6.2 Remote Procedure Calls，RPC

RPC 将网络中不同进程间的交互抽象为普通的过程调用，使客户端能以“调用本地函数”的方式请求服务器执行操作。

- **client-side stub，客户端桩**：代表远端服务器过程，负责定位服务器并将参数编码为消息。
- **server-side stub，服务器端桩**：接收消息、解包参数并调用服务器上的实际过程。
- **marshalling，编组**：将参数转换为适合网络传输的字节表示；接收端反向恢复参数。

基本过程：客户端调用 stub → stub 编组参数并发送请求 → 服务器 stub 解组 → 执行实际过程 → 将结果编组并返回。
![](../assets/ea3fcec9f1c4881ad8e3fa0f.png)
### 6.3 Remote Method Invocation，RMI

**RMI** 是 Java 中与 RPC 类似的机制，但它是 **object-based，面向对象** 的：一台机器上的 Java 程序可调用另一台机器中远程对象的方法。

Java 2 v1.2 之后，RMI 不再需要 skeleton；远程调用的对象与参数仍需经过序列化/编组后传输。
![](../assets/d4401f3d596ea182c6d1a76e.png)

![](../assets/1438e2ee0a8fedb5c5d88f52.png)

