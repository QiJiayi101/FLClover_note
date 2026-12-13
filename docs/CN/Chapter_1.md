#  Introduction

![](../assets/18841ddba9c064ec8f8b7d3b.png)

## 1. Uses of Computer Networks

- Computer network: 强调多台独立计算机之间可以互相通信
- Distributed systems: 强调多台独立计算机的协作，对用户表现为一个**统一系统**

- Access to Information
	- client-server model：包括 request 与 replies![](../assets/c5f25577d6897db6eef750b9.png)
	- peer-to-peer model: 没有固定的 clients 和 servers![](../assets/ee70b774d6754ebd9ac68444.png)
- Person-to-Person Communication
- Electronic Commerce![](../assets/c1d6e22f382df07dd6e85d28.png)
- Entertainment
- The Internet of Things
## 2. Types of Computer Networks

- Broadband Access Network 宽带接入网络
- Mobile and Wireless Access Network 移动与无线接入网络![](../assets/72d52c9aeae8a83672df200d.png)
- Content Provider Networks 内容提供网络
	- 使用一个 **CDN(Content Delivery Network)**
- Transit Networks 转接网络 / 传输网络
	- 内容提供者 和 ISP 不直接连接，依赖一个传输网络
	- 一般被称为 **骨干网(backbone networks)**
- Enterprise Networks 企业网

## 3. Network Technology

网络从小到大可以分为：
- Personal area networks, PANs
- Local area networks, LANs
- Metropolitan area networks, WANs
- Wide area networks, WANs
- Inter-networks, internet
![](../assets/5fc5b8da317c4bd7c3519874.png)

### 3.1 PAN 个人局域网
![](../assets/8c7fea5d4eb8a11f59678a3f.png)


### 3.2 LANs 局域网

单个建筑或者校园中的私有网络

技术：WiFi，Ethernet
![](../assets/c7885094b6fb49569e3e9f1f.png)

Wireless and Wired LANs 都可以通过静态或者动态的方式分配通信资源，取决于如何分配**信道**， 其核心概念是 **MAC（Medium access control） 介质访问控制**

> [!example] 示例
>
> 假设三台计算机 A、B、C 共享同一条通信信道。如果 A 和 B 同时发送数据，就可能发生 Collision（冲突），导致数据无法正确接收

**静态分配：** 将时间划分为离散的时间片段，并通过使用轮询算法，使计算机只能在自己的时间片段内发送数据

**动态分配**： 不提前为每个设备分配通讯时间，而是根据实际需求决定谁使用信道
- Centralized，中心化：一个实体决定谁下一个使用![](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb\(13%2C%2013%2C%2013\)%22%20viewBox%3D%220%200%20340%20158%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Crect%20x%3D%22106%22%20y%3D%228%22%20width%3D%22128%22%20height%3D%2239%22%20rx%3D%227%22%20fill%3D%22%23DCEAFE%22%20stroke%3D%22%232563EB%22%2F%3E%3Ctext%20x%3D%22170%22%20y%3D%2224%22%20font-size%3D%2212%22%20text-anchor%3D%22middle%22%20fill%3D%22%231D4ED8%22%3ECentral%20Controller%3C%2Ftext%3E%3Ctext%20x%3D%22170%22%20y%3D%2238%22%20font-size%3D%2210%22%20text-anchor%3D%22middle%22%20fill%3D%22%231D4ED8%22%3E%E4%B8%AD%E5%A4%AE%E6%8E%A7%E5%88%B6%E5%99%A8%3C%2Ftext%3E%3Cpath%20d%3D%22M170%2047V76M56%2076H284M56%2076V109M170%2076V109M284%2076V109%22%20stroke%3D%22currentColor%22%20stroke-width%3D%221.5%22%20fill%3D%22none%22%2F%3E%3Crect%20x%3D%2227%22%20y%3D%22109%22%20width%3D%2258%22%20height%3D%2232%22%20rx%3D%226%22%20fill%3D%22%23DCFCE7%22%20stroke%3D%22%2316A34A%22%2F%3E%3Ctext%20x%3D%2256%22%20y%3D%22129%22%20text-anchor%3D%22middle%22%20font-size%3D%2213%22%20fill%3D%22%23166534%22%3EA%3C%2Ftext%3E%3Crect%20x%3D%22141%22%20y%3D%22109%22%20width%3D%2258%22%20height%3D%2232%22%20rx%3D%226%22%20fill%3D%22%23DCFCE7%22%20stroke%3D%22%2316A34A%22%2F%3E%3Ctext%20x%3D%22170%22%20y%3D%22129%22%20text-anchor%3D%22middle%22%20font-size%3D%2213%22%20fill%3D%22%23166534%22%3EB%3C%2Ftext%3E%3Crect%20x%3D%22255%22%20y%3D%22109%22%20width%3D%2258%22%20height%3D%2232%22%20rx%3D%226%22%20fill%3D%22%23DCFCE7%22%20stroke%3D%22%2316A34A%22%2F%3E%3Ctext%20x%3D%22284%22%20y%3D%22129%22%20text-anchor%3D%22middle%22%20font-size%3D%2213%22%20fill%3D%22%23166534%22%3EC%3C%2Ftext%3E%3C%2Fsvg%3E)
- Decentralized，去中心化：通过各种算法，有序共享信道
### 3.3 MANs **城域网**![](../assets/b03f3ad5f2367d7d150b325e.png)
### 3.4  WAN 广域网

**广域网** 由一组运行用户程序的计算机（主机 或 端系统），和一个**通信子网（conmmunication subnet）** 组成
- WAN = hosts + subnet
- 通线子网由 **传输线路（transmission lines）** 与 **交换元素（路由器）** 组成
	- 传输线路：在机器之间传输 bits
	- 交换元素：负责连接不同的传输线路，并且决定数据应该走哪条线路

WANs的组成方式：
- WAN using ISP network 使用互联网服务供应商的网络
- VPN，虚拟专用网络
- SD-WANs，软件定义广域网
- Satellite systems，卫星系统
- Cellular telephone network，蜂窝移动通信网络

### 3.5 internet 互联网络

泛指两个或多个独立计算机相互连接形成的网络

一种普遍的形式是 一组LANs 被 WAN互相连接

## 4. Examples of Networks

### 4.1 Internet

### 4.2 Mobile Network

**3G UMTS 网络架构：**

![](../assets/70631be255d049e89992eb2d.png)

![](../assets/1c67e23554d7a7431c7c6339.png)

**4G LTE 架构**：
![](../assets/1f063fb856a3def0a0b89b95.png)

**移动网络切换机制**：当移动设备从一个基站的覆盖范围移动到另一个基站的移动范围时，网络将设备原先的通讯连接切换到另一个基站上，以保证通信尽量不中断![](../assets/dfce8f20a7a45aa1e3562c74.png)
**蜂巢设计，cellular design**：![](../assets/f23e6e4f2153aba4b2257c7c.png)

### 4.3 Wireless Networks，WiFi

1. 通过基站组成无线网络
2. 自组织无线网络

![](../assets/d164c7bb2ce9ec9605faec92.png){ width="700" }

**多径衰减，Multi-path Fading**：无线信号从发射端到接收端可能经过多条不同的传播路径，不同路径的信号到达接收端时可能互相增强，也可能互相抵消，从而导致信号强度发生变化![](../assets/efd65e0e321d8f7dc1ff8043.png)
CSMA 面临的隐藏终端问题：两个设备可能无法检测到彼此发送的信号，却同时向一个接收设备发送数据，从而在接收端发生冲突

> [!info] CSMA
>
> CSMA: 一种共享信道的介质访问控制机制, 先监听信道, 再决定是否发送数据

![](../assets/46bb1011a0157126d212ac36.png)
## 5. Network Protocols

![](../assets/df020adacd2523333ef4a067.png)

### 5.1 Design goals

- **可靠性，Reliability**: 错误检测, 错误纠正
- **资源分配 ， Resource allocation**: flow/congestion control(流量控制 与 拥塞控制)
- **自演进 ， Evolvability**: protocol layering
- **安全性 ，Security**: 机密性, 身份认证 , 完整性

### 5.2 Protocol Layering

- 多数网络采用由多个层次组成的分层结构
- 低层 通过 **接口** 为高层提供服务
- 当两台计算机中处于统一层次的实体进行逻辑通信时, 它们需要遵循共同的规则, 这些规则称为该层的 **Protocol**
![](../assets/c31ba2e10d73d3c03c3e306d.png)

#### 5.2.1 Protocol hierarchies

- **Protocol** ：如何通信的agreement
- **Peers ，对等实体**: 不同计算机中处于对应层次的通信实体
- **communication ：virtual and actual,** 区分真实的数据传递与同层间的逻辑通信
- **服务接口:** 规定上下层之间如何交互 

- **网络体系结构**：layers 与 protocol的集合
	- 体系结构需要提供足够的实现信息
	- 体系结构不包含具体的实现细节与接口规范
- **protocol stack**：某个特定系统在各个层次中使用的协议列表

> [!note] 体系结构与协议栈
>
> Network Architecture 是设计方案
> Protocol Stack 是按照该方案选择并组织的一组协议

![](../assets/4805ae6adcbfdb8fe0350c71.png)

### 5.3 Connections and Reliability

两种类型(按照是否需要建立连接划分)：
- 面向连接的服务: 以传统电话系统为模型
- 无连接的服务: 以邮政服务系统为模型
- 可以按照可靠性继续划分:
	- message sequences
	- byte streams

**可靠性与连接性无相关性**

### 5.4 Services vs. Protocols

![](../assets/1238a0f3aa5ebd65df175cd9.png)
- **service**: 是一个layer提供给上层的一系列primitives
- **procotol**: 是一系列规则, 指明了packet or messages 的形式
## 6. Service Primitives 服务原语

网络协议中, 上层使用下层服务时可以调用的基本操作

对于面向连接的服务: 

![](../assets/d0f1b232fba5f6bfb9f9da10.png)
![](../assets/17b2b8159a860de390065953.png)


- service ：primitives 的集合
- protocol：rules的集合

Reference Models：
- OSI ![](../assets/d9769561da3524c79a97ea27.png)
- TCP/IP![](../assets/25d155c84086c713c1d21b43.png)


## 7. Reference Models

Reference Models 的目标是将网络通信划分为若干层次，使不同厂商、不同实现之间能够互操作。

### 7.1 OSI Reference Model

OSI（Open Systems Interconnection，开放系统互连）模型将网络划分为 **7 层**。

**分层设计原则：**

1. 在需要不同抽象的地方创建新的层。
2. 每层执行清晰定义的功能。
3. 每层功能应有利于定义国际标准协议。
4. 层边界应尽量减少跨接口传递的信息量。
5. 层数要足够多以分离不同功能，也要足够少以避免体系结构过于复杂。

![](../assets/65aa29711e96c5610269d0d3.png)

| 层次  | 名称                     | 核心职责              | 例子 / 关键词               |
| --- | ---------------------- | ----------------- | ---------------------- |
| 7   | Application Layer，应用层  | 为用户应用提供常用网络服务     | HTTP、FTP、DNS、SMTP、DHCP |
| 6   | Presentation Layer，表示层 | 处理数据的语法与语义，统一数据表示 | 编码、格式转换、大小端            |
| 5   | Session Layer，会话层      | 建立、管理和同步会话        | 对话控制、令牌、同步点            |
| 4   | Transport Layer，传输层    | 提供端到端的数据传输服务      | 分段、可靠传输、流量控制           |
| 3   | Network Layer，网络层      | 在不同网络之间传送分组       | 路由、拥塞控制、异构网络互连         |
| 2   | Data Link Layer，数据链路层  | 在一条链路上可靠传送帧       | 成帧、差错控制、流量控制、MAC       |
| 1   | Physical Layer，物理层     | 在物理介质上传输原始比特      | 电压、时序、接口、连接器           |

#### 7.1.1 Physical Layer 物理层

关注在通信信道上传输原始的 **bits**，涉及机械、电气、时序接口和物理传输介质。

- 用多少电压表示 `1` 和 `0`
- 一个 bit 持续多长时间
- 是否支持双向同时传输
- 如何建立和拆除物理连接
- 连接器有多少引脚、各引脚的用途

#### 7.1.2 Data Link Layer 数据链路层

> [!warning] 物理层不保证的能力
>
> 物理层将需要传输的bits转换为物理信号传输, 但是物理层通常不会保证:
> 	1. bit 传输过程中绝对不会出错
> 	2. 接收方能够识别数据帧的边界
> 	3. 接收方不会因为数据到达太快而来不及处理

将原始传输设施转换为对网络层而言看似没有未检测传输错误的链路。

> [!info] 原始传输设施
>
> Raw Transmission Facility 原始传输设施: 指物理层提供的原始比特传输能力


- **Framing，成帧**：创建并识别帧边界![](../assets/cd413e3440203584ce9d1353.png)
- **Error detection / recovery，差错检测与恢复**：处理损坏、丢失和重复的帧
- **Flow control，流量控制**：避免快速发送方淹没慢速接收方
- **MAC**：在广播网络中控制对共享信道的访问

#### 7.1.3 Network Layer 网络层

负责控制通信子网的运行。

- **Routing，路由**：决定分组从源到目的地的路径
- **Congestion control，拥塞控制**
- **连接异构网络**：处理不同的寻址方式、最大分组大小和协议

#### 7.1.4 Transport Layer 传输层

接收会话层数据，必要时切分为较小单元，交给网络层，并确保数据在另一端正确到达。

- 为会话层确定所提供的服务类型
- 区分不同连接所属的消息
- 调节信息流量

#### 7.1.5 Session Layer 会话层

使不同主机上的用户能够建立会话。

- **Dialog control，对话控制**：记录通信双方谁在何时发送
- **Token management，令牌管理**：防止双方同时发送
- **Synchronization，同步**：为长传输设置检查点，故障后可从检查点继续

#### 7.1.6 Presentation Layer 表示层

关注传输信息的语法和语义。

- 按双方约定的标准方式编码数据
- 在计算机内部表示和网络标准表示之间高效转换
- **Big endian，大端序**：最高有效字节存放在低地址
- **Little endian，小端序**：最低有效字节存放在低地址，例如 Intel x86

#### 7.1.7 Application Layer 应用层

包含用户应用经常需要的各类协议，例如：

- HTTP：Web 服务
- Telnet：网络虚拟终端
- FTP：文件传输
- DNS：域名解析
- DHCP：动态主机配置
- SMTP / POP：电子邮件

### 7.2 TCP/IP Reference Model

TCP/IP 模型通常分为 **4 层**，是互联网实际采用的协议体系。

![](../assets/742e1cacc2dd6b8aa98921c7.png)
![](../assets/15858864696f4fca42bba8f5.png)

| 层次                    | 主要职责                   | 典型协议 / 内容                            |
| --------------------- | ---------------------- | ------------------------------------ |
| Application Layer，应用层 | 包含所有高层应用协议             | HTTP、FTP、TFTP、SMTP、POP、DNS、NNTP、DHCP |
| Transport Layer，传输层   | 为源主机和目的主机的对等实体提供端到端通信  | TCP、UDP                              |
| Internet Layer，网际层    | 将分组独立地送往可能位于不同网络中的目的主机 | IP、路由、拥塞控制、QoS                       |
| Link Layer，链路层        | 规定传输链路如何满足无连接网际层的需求    | 串行链路、经典 Ethernet 等                   |

#### 7.2.1 Link Layer 链路层

- 描述串行线路、Ethernet 等链路应如何工作，以满足无连接网际层的需要。
- 严格来说它更像主机与传输链路之间的**接口**，并非通常意义上的独立协议层。
- 早期 TCP/IP 模型对这一层关注较少。

#### 7.2.2 Internet Layer 网际层

- 允许主机将分组注入任意网络，并让其独立到达目的地，即使目的地位于另一网络。
- 定义统一的分组格式和 **IP（Internet Protocol）**。
- 主要问题：分组路由、避免拥塞、QoS。

#### 7.2.3 Transport Layer 传输层

让源主机和目的主机中的对等实体进行端到端通信。

- **TCP**：可靠、面向连接的传输协议
- **UDP**：不可靠、无连接的传输协议

#### 7.2.4 Application Layer 应用层

包含所有高层协议，例如 HTTP、FTP、TFTP、SMTP、POP、DNS、NNTP 和 DHCP。

### 7.3 OSI 与 TCP/IP 的比较

**相似点：**

- 都基于 protocol stack（协议栈）的思想。
- 各层承担的功能大致对应。
- 传输层提供端到端服务，应用层使用端到端服务。

**差异：**

| 对比项 | OSI | TCP/IP |
| --- | --- | --- |
| 产生顺序 | 先提出模型，再设计协议 | 先有 TCP/IP 协议，再归纳模型 |
| 层数 | 7 层 | 4 层 |
| Service / Interface / Protocol | 明确区分三者 | 原始模型中区分不够清晰 |
| 缺少的层 | - | 未单列会话层、表示层，也未区分物理层与数据链路层 |
| 网络层 | 可支持面向连接和无连接通信 | 采用无连接通信 |
| 传输层 | 面向连接通信 | 同时支持 TCP（面向连接）和 UDP（无连接），应用可选择 |

#### 7.3.1 对 OSI 模型与协议的评价

OSI 未能成为主流的主要原因：

- **Bad timing，时机不佳**：标准出现时，产业投资与技术生态的窗口已不利于其普及。
- **Bad technology，技术问题**：模型和协议复杂、实现困难、运行效率较低。
- **Bad implementations，实现不佳**：早期实现庞大、笨重、速度慢。
- **Bad politics，政治因素**：被认为带有政府官僚色彩。

#### 7.3.2 对 TCP/IP 模型与协议的评价

TCP/IP 成功且实用，但也有局限：

- 没有清晰区分服务、接口和协议。
- 并非一个适用于所有网络的通用模型。
- 链路层更接近接口而非真正的层。
- 没有区分物理层和数据链路层。
- 部分协议是历史上逐步形成的，具有临时性且替换困难，例如 Telnet。

### 7.3 The hybrid reference model 混合模型

![](../assets/e1f47f7fc088111c29506768.png)

## 8. Network Standardization 网络标准化

### 8.1 Why Standardization

网络设备供应商众多，若各自采用不兼容的方案，设备将无法协同工作。因此需要共同的网络标准。

- 标准减少互操作中的混乱。
- 遵循同一标准的产品可以扩大市场。

标准分为两类：

| 类型 | 含义 | 例子 |
| --- | --- | --- |
| **De facto** | 事实标准；由广泛实践形成 | PC 在小型办公和家庭场景、Unix 在计算机科学领域 |
| **De jure** | 法定标准；由正式标准机构制定 | 国际或国家标准组织发布的规范 |

### 8.2 Standard Organizations

| 组织 | 全称 / 作用 |
| --- | --- |
| **ITU** | International Telecommunication Union，国际电信联盟 |
| ITU-R | ITU 的无线电通信部门（Radiocommunication） |
| ITU-T | ITU 的电信标准化部门（Telecommunication Standardization） |
| ITU-D | ITU 的发展部门（Development） |
| **ISO** | International Organization for Standardization，国际标准化组织；成员为各国标准组织，例如美国 ANSI |
| **IEEE** | Institute of Electrical and Electronics Engineers，电气和电子工程师协会 |

### 8.3 Internet Standardization

- 1983 年成立 **IAB（Internet Activities Board）**，后称 **Internet Architecture Board**。
- 1989 年，IAB 分为：
  - **IRTF（Internet Research Task Force）**：互联网研究任务组
  - **IETF（Internet Engineering Task Force）**：互联网工程任务组
- 这些组织起源于 DARPA 对 TCP/IP 协议开发的支持。
- **RFC（Request for Comments）**：互联网技术报告与规范文档。

## 9. Metric Units 度量单位

计算机存储和网络传输对前缀的使用不同：

| 场景             | 常用含义                          |
| -------------- | ----------------------------- |
| 内存 / 存储中的 1 kB | 通常按 `2^10 = 1024` bytes 计算    |
| 网络速率中的 1 kB/s  | `1000` bytes/second           |
| Byte 与 bit     | `1 B = 1 byte = 8 b = 8 bits` |
| 速率换算           | `1 MB/s = 8 Mbps`             |

