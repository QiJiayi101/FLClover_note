# The Data Link Layer 数据链路层

数据链路层（Data Link Layer）将物理层提供的原始 bit 流组织成帧（frame），在一条链路上提供更可靠、可控的数据传输服务。核心问题是：服务模型、成帧、差错控制和流量控制。

```table-of-contents
title: Summary
style: nestedList
minLevel: 2
maxLevel: 3
```

## 1. Data Link Layer Design Issues 链路层设计问题

链路层的主要功能：

- 向**网络层**提供清晰定义的服务接口。
- 处理传输错误。
- 调节数据流，避免快速发送方淹没慢速接收方。

![](../assets/cd8697a3c333beb23ba3b3de.png)
![](../assets/d16ed994c786a634e9957dff.png)
网络层看到的是主机之间的逻辑通信；实际通信则由相邻节点的物理层和链路层逐跳完成。

### 1.1 Services Provided to the Network Layer

| 服务类型                                       | 特点                      | 适用场景                   |
| ------------------------------------------ | ----------------------- | ---------------------- |
| Unacknowledged connectionless，无确认无连接服务     | 不建立连接；发送后不确认，也不在链路层恢复丢帧 | 误码率很低或实时业务，例如 Ethernet |
| Acknowledged connectionless，有确认无连接服务       | 不建立连接；每一帧均确认            | 不可靠链路，例如 WiFi          |
| Acknowledged connection-oriented，有确认面向连接服务 | 先建连接；帧编号并确认             | 保证每帧仅接收一次且保持顺序         |

### 1.2 Framing 成帧

物理层提供的 bit 流不保证无差错, 链路层负责校验错误

- 链路层将它切分为离散的 **frame，帧**，并为每帧计算校验信息
- 接收端重新计算校验值，据此接受、丢弃或处理差错。

常见成帧方法：

1. **Byte count，字节计数**：在帧头写入帧长度。长度字段一旦损坏就会失去同步，因此需要额外恢复机制。
![](../assets/1d4ed820d5de9d1c02ba258f.png)
2. **Flag bytes with byte stuffing，字节填充**：以特殊 flag 字节分隔帧；若数据中出现 flag 或 ESC，则在其前插入 ESC。
![](../assets/9c5d15c8b8f48768b62a870d.png)
3. **Flag bits with bit stuffing，比特填充**：例如 flag 为 `01111110`。发送端在帧内每遇到连续 5 个 `1` 就插入 `0`；接收端看到连续 5 个 `1` 后删除紧随的 `0`。
4. **Physical-layer coding violation，物理层编码违例**：把正常数据不会使用的电平组合当成帧边界。例如 Manchester 编码中，`高-高`、`低-低`可用作分隔符。

> [!example] 示例
>
> 	例如某种物理层编码规定: `1` 用高电平表示, `0`用低电平表示; 但如果采用一种编码方式, 规定每个bit都必须发生一次点平跳变, 那么 **没有发生变化的信号模式就属于非法编码**

实际协议常将字节计数与边界标志结合，并同时检查 checksum

### 1.3 Error Control 差错控制

目标是可靠交付：帧不损坏、按序到达。

- 接收方通过 **ACK，正确认** 或 **NAK，否认** 提供反馈。
- 发送方设置 **timeout timer，超时定时器**；未及时获得确认时重传。
- 通过帧编号区分新帧和重传帧，避免重复交付。

### 1.4 Flow Control 流量控制

当发送方系统性地快于接收方时，需要限制发送速度。协议必须规定发送方何时可发送下一帧。

- **Feedback-based flow control，基于反馈**：接收方显式告知发送方还能接收多少数据或允许继续发送。
- **Rate-based flow control，基于速率**：协议内建速率限制，不依赖接收方即时反馈。

## 2. Error Detection and Correction 差错检测与纠正

传输错误长期存在，尤其发生在 PSTN 的本地回路和无线通信中。错误可分为：

- **isolated error，孤立错误**：零星 bit 出错。
- **burst error，突发错误**：一段连续范围内发生错误。

基本思路是在数据外增加冗余信息，以便检测或纠正错误。

### 2.1 Hamming Distance 汉明距离

> [!info] 码字与码
>
> **码字(Codeword):** 原始数据编码后形成的比特序列, 包含数据位和冗余位
> **码(code)**: 在某种编码规则下, 所有合法码字的集合 

若消息有 `m` 个数据 bit，编码后为 `n=m+r` bit 的 codeword，其中 `r` 是校验 bit。

- 两个码字的 **Hamming distance** 是它们对应 bit 不同的位置数。
- 一个码的汉明距离是任意两个合法码字之间的最小距离。
![](../assets/543b5158b00edad5b958fb5b.png)
规则：

- **检测 `d` 个 bit 错误，需要最小汉明距离 `d+1`**: 若检测不出来, 则可以知道该codeword变成了另一个codeword, 所以只发生`d`个error时, 无法变成另一个codeword, 就可以检测出来了
- **纠正 `d` 个 bit 错误，需要最小汉明距离 `2d+1`**: 由于纠正的原理是, 找到离出错的codeword最近的合法codeword, 所以只要出错之后仍然离该codeword最近, 即可纠正

接收端检测时判断收到的码字是否合法；纠错时选择距离收到码字最近的合法码字。能否正确纠正取决于实际错误数量没有超过设计能力。

### 2.2 Error-Correcting Codes 纠错码

为了纠正全部单 bit 错误，需满足：

对于某个`codeword`, 发生单bit错误时, 需要的编码模式个数为: $n = m + r$, 加上原本正确的`codeword`, 需要的编码模式个数为`n + 1 = m + r + 1`

对于全部$2^m$个`codeword`来说, 共需要$2^m \times (n + 1)$ 种编码模式, 为了容纳这些编码模式, 需要让$2^m \times (n + 1) <= 2^n$, 最后化简得到

$$
m+r+1 ≤ 2^r
$$

它给出了所需校验 bit 数 `r` 的下界

> [!tip] 两种限制的联系
>
> **与Hamming Code限制的联系**(个人理解): 在设计一个具体的纠错模式的过程中, 需要明确两个事情:
>     1. 需要用多少个冗余位来进行纠错
>     2. 具体怎么去设计冗余位怎么填入
>  该限制说明了需要多少位去进行纠错; 而Hamming Code的限制中, 则限制了在填入冗余位时, 不能让两个 valid codeword 之间的海明距离过近, 否则即使用再多冗余位, 也可能发生无法进行纠错的情况

- **block code，分组码**：校验 bit 仅由当前 `m` 个数据 bit 计算。
- **systematic code，系统码**：原数据 bit 直接随校验 bit 一起发送。
- **linear code，线性码**：校验 bit 是数据 bit 的线性函数。
- **code rate，码率**：`m/n`，表示有效信息在码字中的比例。

#### 2.2.1 Hamming Code 汉明码

发送端：

- 将码字位置从左至右编号为 1、2、3、…
- 位置为 2 的幂（1、2、4、8、…）的 bit 放校验位。
- 其余位置放数据位。
- 每个校验位让它所覆盖的一组 bit 满足偶校验或奇校验。

位置 `k` 的数据位参与哪些校验，取决于 `k` 的二进制分解。例如 `11=1+2+8`，所以位置 11 被校验位 1、2、8 覆盖。

接收端逐个检查校验位；发生校验错误的校验位编号之和称为 **syndrome，伴随式**，恰好给出错误 bit 的位置。若和为 0，则码字合法。

#### 2.2.2 Convolutional Code 卷积码

卷积编码器逐位处理输入，输出不仅依赖当前输入，也依赖此前输入，因此具有“记忆”。它通常由：

- 编码率 `m/n`；
- **constraint length，约束长度**（与寄存器数相关）

来描述。

![](../assets/1efe5230ea8f756ea7e1546d.png)
![](../assets/bcfa53d51361263b9847c1d6.png)
![](../assets/52539ba0f3d95a17fa415a86.png)
#### * 2.2.3 Reed-Solomon 与 LDPC

- **Reed-Solomon（RS）码**对突发错误尤其有效。`RS(N,K,m)` 中，`N` 是块内总符号数，`K` 是有效符号数，`m` 是符号 bit 数。未知错误最多可纠正 `(N-K)/2` 个；若错误位置已知（erasure，擦除），最多可纠正 `N-K` 个。

> [!info] 擦除
>
> **擦除**: 例如, 物理层接收一个模拟信号, 但是该信号与预期信号相差很大, 无法可靠判断它究竟是 0 还是 1, 则标记为该bit丢失

- **LDPC（低密度奇偶校验码)** 是一类线性分组码，校验矩阵中 1 的密度低。译码算法可迭代逼近合法码字，适合大块数据，纠错性能优异

### 2.3 Detection vs. Correction

**纠错**通常比**检错 + 重传**代价更高。对于低误码率信道，发送少量检错位、发现错误后重传，往往比给每个分组加入大量纠错位更经济。

### 2.4 Error-Detecting Codes 检错码

#### 2.4.1 Parity 奇偶校验

**单 bit 错误:** 附加一个 parity bit 可检测。

**多bit错误**: 通过 **interleaving，交织**改变校验位覆盖的数据顺序，也可增强对突发错误的发现能力

按行发, 按列进行奇偶校验
![](../assets/3932bdbc0f08fe854e0061cc.png)
#### 2.4.2 Checksum 校验和

将数据视作 `N-bit words`, 把这些word相加, 根据计算结果生成 N 位校验信息

- 相较于奇偶检验, 可以提升 detection 能力
- 但是更容易受某些系统错误的影响, 比如增加额外的 0 
#### 2.4.3 CRC 循环冗余校验

CRC 将 bit 串视为系数仅为 0/1 的多项式。例如 `110001` 表示 $x^5+x^4+x^0$。加减法均等价于 XOR，不产生进位或借位

**发送方通过添加校验位，让最终发送的数据能够被一个事先约定的多项式整除；接收方利用相同的多项式进行除法，如果出现余数，就说明检测到了传输错误**

- 发送与接收方约定生成多项式 $G(x)$
- $M(x)$ : 原始数据对应的多项式
- $T(x)$: 添加CRC校验位后, 最终发送的 codeword 对应的多项式

1. 设 `r` 为 `G(x)` 的degree(最高次)，将消息 `M(x)` 左移 `r` 位，即补 `r` 个 0, 即为$M(x) \times x^r$
2. 用模 2 除法计算 `M(x)x^r / G(x)` 的余数
3. 用 XOR 将余数加回，得到可被 `G(x)` 整除的发送帧 `T(x)`
4. 接收方以 `G(x)` 除收到帧；余数非 0 则检测到错误

若传输错误为 `E(x)`，接收端实际上收到 `T(x)+E(x)` ($E(x)$ 是错误叠加的多项式)
- 当一位发生错误时, 可以视为 $E(x)$ 中对应位为 1
- 单个突发错误的特征是, 以一个初始的1开始, 接着是0和1的混合, 最后以一个1结束, 其余位都是0

只有 `E(x)` 恰好包含 `G(x)` 因子时才可能漏检
只要 `G(x)` 含多个项，CRC 可检测所有单 bit 错误
对于双 bit 错误, 若$E(x) = x^i + x^j = x^j(x^{i-j} + 1)$, 只要$G(x)$ 不能整除 $x^{i-j} - 1$, 那么就可以检测出这个双 bit 错误

> [!tip] CRC 使用模二运算
>
> 由于CRC将二进制数据视为多项式, 所以在除法过程中要用 **模二加减法**!!! (即加法不产生进位, 减法不产生借位, 效果等同于 XOR)

![](../assets/0ebeece3bcda7e95e23e1363.png)

## 3. Elementary Data Link Protocols 基本链路层协议

![](../assets/a5856bf9ce6b349418bfbbe7.png)

假设:
- 物理层 数据链路层 网络层 是独立的进程, 通过 passing messages 进行交流
- 机器 A 想要通过 可靠的 面向连接的 服务, 向机器B发送长数据流
- 机器不会毁坏

发送 frame:
- 从网络层接收 packet
- 将 packet 封装到一个 frame中
- 将其发送到另一个机器的 数据链路层

接收 frame:
- receiver 调用 `wait_for_event`
- frame 到达, HW计算 checksum
- 若通过, 计算 header 中的 control information
- all right -> 将 packet 传递给网络层
![](../assets/50f2a1cca88a404defcbccd7.png)
![](../assets/8ec8cf37d561ceab1873c887.png)
### 3.1 Protocol 1：Utopian Simplex

- 单工（simplex）通信。
- 信道永不损坏或丢失帧。
- 双方网络层始终就绪，处理时间可忽略，缓存无限。
- 没有流量控制。

![](../assets/0d8faf9bbec3dd41fb58978f.png)

![](../assets/dedcf5b10ff21eba2972c818.png)
summary:
- 单工
- Error-free channel
- 无流量控制

### 3.2 Protocol 2：Simplex Stop-and-Wait

> [!note] 补充说明
>
> 加入ACK机制

- 仍为单工，信道无错。
- 发送方总是就绪，但接收方可能未就绪或缓存有限。
	- 此处可以有两种解决思路: (a) 只是简单的为sender添加一个delay; (b) 让receiver提供feedback
- 接收方准备好后发送 dummy frame / ACK，发送方才可发送下一帧。

同一时间最多只有一帧在途，称为 **stop-and-wait，停等**。它实现了流量控制，但链路利用率可能较低。
![](../assets/c64d25aecb8b3b1f3ac5d810.png)

![](../assets/0345ea306915de813721becd.png)
![](../assets/adebe1181cf4d73efa0016dd.png)

summary:
- 单工
- Error-channel free
- 添加了流量控制
### 3.3 Protocol 3：Noisy-channel Stop-and-Wait ARQ

信道可能损坏或丢失帧，故在协议 2 上增加：

- 超时重传, 需要`timer`机制
- 帧与 ACK 的编号: 这里的目的是**去重**, 如果sender发送的数据包已到达, 但是receiver的ACK丢了, 那么会同时到达两个相同的数据包

这类“等待正确认后再继续，超时则重传”的机制称 **PAR（Positive Acknowledgement with Retransmission）** 或 **ARQ（Automatic Repeat reQuest）**

- 对于 `stop-and-wait` , 两个数字(0 / 1)即可去重
![](../assets/7ddaa45fbe0333a0500dc37d.png)
![](../assets/405e6fe929e9a1b8414ca3b3.png)
![](../assets/0f72bbcb1494a59484e757a3.png)
![](../assets/0231bcc99593844b7eb25dba.png)
summary:
- 单工
- Noisy channel
- 流量控制: stop-and-wait

> [!note] 补充说明
>
> 在 Noisy channel 假设下, 还需要添加一些校验位, 但也有可能这些会在硬件层面实现, 所以在链路层看到的可以认为是无错的


### 3.4 Protocol 4：One-bit Sliding Window

- 双工
- stop and wait

**Piggybacking，捎带确认**：暂缓单独发送 ACK，把确认字段附加到即将反向发送的数据帧中，以减少额外帧开销

- 可以在一个实例中同时运行sender 和 receiver
- 一个协议中包含两种功能, 这是我们希望的
![](../assets/9149bebaa5c05c68926c8c5e.png)
![](../assets/1d6c67d2439cfaaedb0f3d0c.png)
![](../assets/e25a30961688a93103ba9bfb.png)
![](../assets/b105d88118d596d1d75c5fed.png)

> [!warning] 注意事项
>
> 因为sender在进行一次send之后, 收到的`ack`与自己发送的`seq`不符, 所以它会立即进行重传, 这导致了很多浪费

summary:
- 从 单工 -> 双工
- Noisy channel
- 流量控制: `stop-and-wait`

### 3.5 Stop-and-Wait 利用率 (Utlization)

![](../assets/74a02707d8dc1843b2bf5cbd.png)
工作 / 总时间

- `T_prop`：传播时延。
- `T_frame`：发送一帧所需时间。
- `RTT`: round-trip time, 往返时延
长距离、高速链路中 `T_prop` 很大而 `T_frame` 很小，停等会使链路大量空闲

> [!tip] 理解与方法
>
> 若不忽略ACK大小, 则需要在分母上加上 $T_{ACK}$

## 4. Sliding Window Protocols 滑动窗口协议

![](../assets/8372a8615cdfabaaf508e3be.png)
![](../assets/eb1de3269567c5014836c79e.png)

可以推导出:

$$
Utilization = \frac{N}{2BD + 1}
$$


> [!info] 带宽时延积
>
> BDP = B * D, 带宽时延积: 在发送方连续发送数据的情况下，**同一时刻能够容纳在链路中的数据量**, 其中B表示带宽, D表示单向传播时延

滑动窗口允许发送方在未收到 ACK 前连续发送多帧，从而提高带宽利用率。

- **outstanding frames，在途帧**：已发送但尚未确认的帧，数量通常与带宽时延积（BDP）相关
- **window，窗口**：允许发送或接收的序号集合。
- sender window:
	- 当outstanding pkts 增加, 减少sender window
	-                                 减少, 增加
![](../assets/ccde4de1805c3419c9720ed5.png)
- **Unprocessed frames**: 被接受 但是还没有被发送给网络层 并且他们的ack还没被发送的frame
- receiver window:
	- 当 unprocessed pkts 增加, 减少receiver window
![](../assets/bf67d1b90d1308e38ee509ed.png)
当窗口大小足以覆盖带宽时延积时，可接近满利用率。

### 4.1 Cumulative Acknowledgement 累积确认

收到对帧 `n` 的 ACK 表示帧 `n-1、n-2、…` 都已正确到达

ACK nexted expected number: 常见约定中 ACK 号 `n` 表示“下一帧期望收到 n”，即序号小于 `n` 的帧均已确认。
![](../assets/130bce4735687552084de708.png)
### 4.2 Protocol 5: Go-Back-N ARQ

![](../assets/a7301b81735672a63028ccf2.png)
- 接收窗口大小为 1。
- 若一个帧丢失或出错，接收方丢弃其后的失序帧；发送方超时后从该帧开始重传。
- 若序号范围为 `0...MAX_SEQ`，**发送窗口必须满足：`Send Window Size ≤ MAX_SEQ`**，避免新旧帧序号混淆。
![](../assets/00b4e95bf670a28653aaba17.png)

### 4.3 Protocol 6: Selective Repeat ARQ

![](../assets/c211f3a9de6df9e1bba43971.png)
- Size: `Receive Window = Send Window` 并且, Send Window $\leq \frac{MAX\_SEQ + 1}{2}$
![](../assets/e4a92e943d0e1580a24f5a89.png)
- 接收方可缓存失序但正确的帧，并分别确认。
- 发送方只重传丢失/出错的帧，带宽效率较高，但缓存和逻辑更复杂。

## 5. Example Data Link Protocols 链路层协议示例

### 5.1 PPP over SONET

![](../assets/8a4a0921cb1ebdbaddd69e2e.png)
**PPP（Point-to-Point Protocol）**用于在 SONET 光链路、ADSL 等点到点链路上传送分组，主要提供：

> [!note] 补充说明
>
> 需要简单记一下 
1. 清晰界定帧边界的成帧方法，以及差错检测。
2. **LCP（Link Control Protocol）**：启动、测试、协商选项和正常关闭链路。
3. 与网络层协议无关的协商机制：每种网络层协议对应一个 **NCP（Network Control Protocol）**。

PPP 无编号模式的帧包含：
![](../assets/86edd49953d31b42178a6fd7.png)
- Delimiter：`01111110`
- Address：`11111111`
- Control：`00000011`
- Protocol：说明 payload 内分组类型
- Payload：可变长度，最大值由协商决定
- Checksum：CRC

建立连接的一般过程：物理连接建立 → LCP 协商 PPP 参数 → NCP 配置网络层（如 DHCP、NAT）→ 主机可收发 IP 分组。释放时按反向顺序关闭：NCP → LCP → 物理连接。
![](../assets/892020f023ad119b20180c40.png)
### 5.2 ADSL

ADSL 协议栈可借助 ATM（Asynchronous Transfer Mode）与 **AAL5（ATM Adaptation Layer 5）** 承载 PPP 数据。其核心目标是利用既有本地双绞线提供非对称高速接入。
