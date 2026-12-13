# The Physical Layer 物理层

```table-of-contents
title: summary
style: nestedList
minLevel: 2
maxLevel: 3
```

物理层（PHY layer）是参考模型的最底层
- 规定 **bit** 如何以信号形式在 **信道(channel)** 上传输，包括电气特性、时序和接口。
- 它主要关注：传输介质、波形与 bit 的转换、数字调制和复用，以及常见接入系统。

物理层 将bit转换为能够通过物理信道传输的信号, 并在接收端恢复为bit
![700](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb\(13%2C%2013%2C%2013\)%22%20viewBox%3D%220%200%20340%20100%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Cg%20font-size%3D%2212%22%20fill%3D%22currentColor%22%20text-anchor%3D%22middle%22%3E%3Ctext%20x%3D%2249%22%20y%3D%2216%22%3E%E5%8F%91%E9%80%81%E7%AB%AF%3C%2Ftext%3E%3Ctext%20x%3D%22170%22%20y%3D%2216%22%3E%E7%89%A9%E7%90%86%E4%BF%A1%E9%81%93%3C%2Ftext%3E%3Ctext%20x%3D%22292%22%20y%3D%2216%22%3E%E6%8E%A5%E6%94%B6%E7%AB%AF%3C%2Ftext%3E%3C%2Fg%3E%3Crect%20x%3D%228%22%20y%3D%2229%22%20width%3D%2282%22%20height%3D%2247%22%20rx%3D%227%22%20fill%3D%22%23D9EAFE%22%20stroke%3D%22%236199D9%22%2F%3E%3Crect%20x%3D%22250%22%20y%3D%2229%22%20width%3D%2282%22%20height%3D%2247%22%20rx%3D%227%22%20fill%3D%22%23D9EAFE%22%20stroke%3D%22%236199D9%22%2F%3E%3Cg%20fill%3D%22%23194E87%22%20font-size%3D%2214%22%20text-anchor%3D%22middle%22%20font-weight%3D%22600%22%3E%3Ctext%20x%3D%2249%22%20y%3D%2248%22%3E10110%3C%2Ftext%3E%3Ctext%20x%3D%2249%22%20y%3D%2265%22%20font-size%3D%2210%22%3E%E6%AF%94%E7%89%B9%20%E2%86%92%20%E4%BF%A1%E5%8F%B7%3C%2Ftext%3E%3Ctext%20x%3D%22291%22%20y%3D%2248%22%3E10110%3C%2Ftext%3E%3Ctext%20x%3D%22291%22%20y%3D%2265%22%20font-size%3D%2210%22%3E%E4%BF%A1%E5%8F%B7%20%E2%86%92%20%E6%AF%94%E7%89%B9%3C%2Ftext%3E%3C%2Fg%3E%3Cpath%20d%3D%22M91%2052%20H105%20L115%2038%20L132%2066%20L148%2038%20L165%2066%20L181%2038%20L198%2066%20L215%2038%20L230%2052%20H248%22%20fill%3D%22none%22%20stroke%3D%22%23D18C31%22%20stroke-width%3D%222.5%22%20stroke-linejoin%3D%22round%22%2F%3E%3Cg%20fill%3D%22currentColor%22%20font-size%3D%2210%22%20text-anchor%3D%22middle%22%3E%3Ctext%20x%3D%22170%22%20y%3D%2289%22%3E%E7%94%B5%E4%BF%A1%E5%8F%B7%20%2F%20%E5%85%89%E4%BF%A1%E5%8F%B7%20%2F%20%E6%97%A0%E7%BA%BF%E7%94%B5%E6%B3%A2%3C%2Ftext%3E%3C%2Fg%3E%3C%2Fsvg%3E)

从波形(Waveforms) 到 比特:
- 信道传输极限
- 数字调制, Digital Modulation: 如何将bit映射为信号并恢复
- 多路复用, Multiplexing : 如何让多个通信过程共享同一介质

![](../assets/71e9da27e71fff05f40f47cc.png)
## 1. Transmission Media 传输介质

### 1.1 有线数据传输

- Persistent Storage 持久性存储
- Twisted pair 双绞线
- Coaxial cable 同轴电缆
- Power Lines 电力线
- Fiber optics 光纤

#### 1.1.1 Persistent Storage 持久化存储

把数据写入磁带或可移动磁盘，再将介质运送到目的地也是一种“传输”方式。它的延迟很大，但一次运输大量介质时，等效带宽可以非常高。

> [!quote] 原文引用
>
> Never underestimate the bandwidth of a station wagon full of tapes hurtling down the highway.

这说明网络的优势并不只在带宽，还在于低延迟、连续通信和自动化传递。

#### 1.1.2 Twisted Pair 双绞线

- 由两根绝缘铜线绞合而成，常见线径约 1 mm。
- 数公里内可不使用放大器；距离更长时需要 **repeater，中继器**。
- 可传输模拟或数字信号。
- 常见类别：Cat 5（100 Mbps / 1 Gbps）、Cat 6（10 Gbps）、Cat 7（屏蔽双绞线）。
![](../assets/2e9e3a06b59d26b3634f157e.png)
![](../assets/e2ffb52a079d6dd9a7a815f7.png)
通信方向：

- **Simplex，单工**：只能单向传输。
- **Half-duplex，半双工**：双方均可传输，但不能同时传输。
- **Full-duplex，全双工**：双方可同时传输。

#### 1.1.3 Coaxial Cable 同轴电缆

同轴电缆由中心铜芯、绝缘层、圆柱形外导体和保护外套组成。它带宽较高、抗噪声能力强，曾广泛用于长距离传输，后来大量场景被光纤替代。
![](../assets/0316aea96b9147dca4ca84c1.png)
#### 1.1.4 Power Lines 电力线

电力线长期用于远程抄表、家庭设备控制；也可用于家庭 LAN 或宽带接入。其优点是复用既有布线，挑战则是电力环境噪声较大。
![](../assets/e9dddb8fe8c4bb71ddc653c9.png)
#### 1.1.5 Fiber Optics 光纤

> [!quote] 原文引用
>
> all computers are hopeless slow and networks should try to avoid computation at all costs, no matter how much bandwidth that waste

一套光传输系统由 **光源 → 光纤介质 → 探测器** 构成。

- **全反射**使光被限制在纤芯内传播。
![](../assets/eaf13a8c2d1ddafca55ae4c3.png)
- **Multimode，多模光纤**：存在多条传播路径，适合较短距离。
- **Single-mode / Unimode，单模光纤**：传播模式少，适合更远距离和更高带宽。
- 常用窗口中心波长为 0.85、1.30、1.55 μm。![](../assets/206b4e275bf854083b30d267.png)
- 光源可以是 LED 或半导体激光器；接收端常用光电二极管。

> [!note] 光纤结构
>
> 光纤电缆: 类似于同轴电缆![](../assets/c25d27b0111cf76cdb9acc68.png)

| 光纤优势 | 光纤不足 |
| --- | --- |
| 高带宽、低衰减 | 技术与维护门槛较高 |
| 不受电涌、电磁干扰和空气腐蚀影响 | 光纤接口成本较高 |
| 细、轻，且难以窃听 | 安装、熔接要求更高 |

对于新的、尤其是长距离线路，通常是光纤更有优势。

### 1.2 Wireless Transmission 无线传输

#### 1.2.1 Electromagnetic Spectrum 电磁波谱
![](../assets/53c03c120f16638c8b69e0ed.png)

- Radio, 无线电
- Microwave, 微波传输
- Infrared, 红外线
- Visible light, 可见光
- UV, 紫外线
![](../assets/8898eb4bd303d4b7e430acba.png)

频率越高、可用频带越宽，通常可支持越高的数据率。

多数通信只占用窄频带；

**spread spectrum，扩频**: 将信号分散到较宽频带, 主要提升抗干扰能力, 也可以提升安全性
![](../assets/8b37f6d41b26375613e9fc41.png)
扩频方式:
- **FHSS，跳频扩频**：802.11、Bluetooth 等。
- **DSSS，直接序列扩频**：早期 3G 等。
- **UWB，超宽带**。

#### 1.2.2 Radio Transmission 无线电传输

- 易产生、传播距离远、可穿透建筑物。
- **全向传播(Omnidirectional)**，收发双方不需要精确对准。
- 传播距离远也导致用户之间容易互相干扰，因此频谱通常受政府严格许可和管理。

- 在 VLF/LF/MF 波段，电波可沿地球曲率传播；HF 波段可经电离层反射。
![](../assets/9e47f52e532a68a9cb44cda8.png)
#### 1.2.3 Microwave 微波

100 MHz 以上的电波近似直线传播，因此可以定向聚焦。高塔可扩大站间距离，例如 100 m 高的塔可使中继间距约为 80 km。

- 缺点：多径衰落（multipath fading）、雨衰。
- 优点：不需要铺设线路，部署相对便宜。
- 应用：长途电话、蜂窝通信、电视分发等。

#### 1.2.4 Infrared, Millimeter Waves 红外 与 毫米波

- **红外与毫米波**不能穿透固体；红外适合室内 WLAN、遥控器，不适合室外，因为阳光含有很强的红外成分。
- 红外的房间隔离性带来一定安全性：不会控制到邻居的设备。
- **自由空间光通信**可双向使用激光，但气流等因素会干扰光束。

### 1.3 Communication Satellites 通信卫星

卫星可看成空中的大型微波中继器。一个卫星包含多个 **transponder，转发器**：监听部分频谱、放大接收信号，再使用另一频率转发以避免干扰。

卫星轨道高度越高，周期越长 (开普勒定律)

**Van Allen belts, 范艾伦带**: 被地球磁场捕获的高能粒子层, 飞行在其中的飞行器会被这些例子摧毁
![](../assets/174c23831d3437730ea083bb.png)

| 类型         | 特点                                      |
| ---------- | --------------------------------------- |
| GEO，地球同步轨道 | 高度约 35,800 km，周期 24 h；覆盖范围大但往返时延高       |
| MEO，中轨道    | 位于两条范艾伦带之间，覆盖较小、所需发射功率低；GPS 属于此类        |
| LEO，低轨道    | 覆盖更小、终端功率低、往返时延只有数 ms；用于语音和 Internet 服务 |
|            |                                         |

**GEO**:
![](../assets/832890e3e84ca1d32f538527.png)
- GEO 为避免相互干扰，通常在赤道平面上预留轨道位置。
- **VSAT** 是低成本小型地面站，在许多VSAT系统中, 微型站没有足够的能量直接与另一个VSAT通信, 所以需要一个特殊的地面站 **hub**![](../assets/b167c83940595beca0c16abf.png)

**LEO:**
- 铱星（Iridium）是 LEO 星座的例子，可通过星间或地面中继转发。
![](../assets/a644ff3dff21c7d80214526d.png)
## 2. From Waveforms to Bits 从波形到 bit

![](../assets/c6782e8aa382857dd9f3fbf1.png)

### 2.1 数据通信的理论基础

#### 2.1.1 傅里叶分析

传输的电压信号 -->(建模) 机器随时间变化的信号

基础频率为 `f = 1/T`, 第一个谐波的frequency。有限时长的数据波形可视为重复的周期信号来分析。

$a_n, b_n$是第n谐波的振幅

![](../assets/7d01d07d4fc2e00ca8684bd2.png)
#### 2.1.2 Bandwidth 带宽与受限信号

系统的 **bandwidth，带宽** 是可在不被强烈衰减的情况下传输的频率范围。

**截止频率(cutoff frequency)** 通常定义为只剩一半功率通过的位置。

- 真实传输系统会限制信号带宽。


傅里叶分析将信号分解为多个不同频率的正弦波, RMS可以衡量各个正弦波的有效大小, 与能量成正比 
![](../assets/e0145913f2dd1ab4eb9e3d1e.png)

![](../assets/d5215580e4825a0412dcde29.png)
![](../assets/95474a7cd5a6bc774d9a527e.png)
![](../assets/1e71ece2f137b38115292e6c.png)
![](../assets/2d3ec870c73a10e7d5516e3a.png)
可见信号带宽会影响恢复过程, 通过的谐波越多, 重建出的波形就越接近原始数字信号

![](../assets/b67156196ed93503af6e0ff4.png)
![](../assets/6582ae8962d13688d4854667.png)
可见 数据率被传输系统的带宽限制, 传输速率越高, 信号失真越严重

#### 2.1.3 Symbol Rate 与 Data Rate

- **symbol，符号**：信道一种**可区分状态**，例如某一电压、频率或相位。
- **symbol rate = baud rate，波特率**：每秒发送的码元数。
- **data rate，数据率**：每秒传输的 bit 数。

通常：`data rate = symbol rate × bits per symbol`。

![](../assets/2c33bbce7eb80bce99ac9361.png)
- Manchester 编码中，一个 bit 由两种跳变方向表示，数据率为符号率的一半。

### 2.2 Channel Capacity 信道最大数据率

**Nyquist 定理（无噪声信道）**：

$max-data-rata= 2Hlog_2V bits/sec$
$max-symbol-rate=2H$
`B ≤ 2H log2(V)` bit/s，`S ≤ 2H`

- `H`：带宽（Hz）。
- `V`：离散信号等级数。
- `S`：符号率。

**Shannon 定理（有随机噪声信道）**：

$B ≤ H log_2(1 + S/N)` bit/s$

- `S/N` 为信噪比（SNR）。
- 分贝表示：$dB = 10 log_{10}(S/N)$；例如 S/N=100 对应 20 dB。

Nyquist 给出带宽和码元级数的限制，Shannon 给出噪声条件下不可超越的容量上限。

这两个公式都是limit, 必须都符合, 因此考试时都需要算一下

### 2.3 Digital Modulation 数字调制

数字调制是将 bit 转为代表它们的模拟信号、并在接收端反向转换的过程。

- **Baseband transmission，基带传输**：信号频率从 0 延伸到某个最大频率。
- **Passband transmission，通带传输**：信号围绕载波频率的一段频带上传输。

> [!info] 载波信号
>
> 载波信号: 需要保证发出的信号必须在媒介范围内, 所以需要载波信号

#### 2.3.1 Baseband Transmission 基带传输

![](../assets/c28bd317440bf9a5389a3deb.png)

接收方必须进行 **clock recovery，时钟恢复**，知道每个符号的开始和结束。

- **NRZ，不归零制**：直接用电压等级表示 bit。连续的 0 或 1 不产生变化，长串相同 bit 会造成时钟漂移问题, 除非有十分精确的时钟 
- **Manchester encoding，曼彻斯特编码**：把时钟与数据异或，码元中间必有跳变，利于同步，但占用较多带宽。
- **NRZI，不归零倒相制**：用跳变/不跳变表示 bit（USB 使用）；连续 0 仍可能缺少跳变。
	- **4B/5B**：每 4 个数据 bit 编码为 5 bit，编码选择保证不会出现超过 3 个连续 0，辅助时钟恢复。
![](../assets/fe1a84a1d5e3f6600973832e.png)
#### 2.3.2 Passband Transmission 通带传输

可通过改变载波的振幅、频率或相位来承载数据。**constellation diagram，星座图**展示不同符号状态，例如：

- QPSK：相位调制。
- QAM-16 / QAM-64：联合改变振幅与相位；星座点越多，每码元可表示的 bit 越多，但抗噪声要求越高。

### 2.4. Multiplexing 复用

复用使多个信号共享同一传输介质。

- Frequency Division Multiplexing 频分复用
- Time Division Multiplexing 时分复用
- Code Division Multiplexing 码分复用
- Wavelength Division Multiplexing 波分多路复用

#### 2.4.1 FDM 频分复用

不同会话占用不同频率子带，同时传输。

子信道之间可能相互干扰, 所以可以在两个子频道之间插入一个保护频道, 但是这样会浪费带宽
![](../assets/4e214a55bd032a523170829c.png)

**OFDM，正交频分复用**使各子载波在相邻子载波中心频率处响应为零，因此可紧密排列而相互干扰很小。
![](../assets/f267f329dd4d1d15bbd66ae4.png)
#### 2.4.2 TDM 时分复用

不同会话占用不同时间片，在同一频带上轮流发送。电话系统常基于 PCM 的固定时间片进行 TDM。
![](../assets/d6615fd8144dda5ae946d635.png)
#### 2.4.3 CDMA 码分复用

每个站点分配一条相互正交的 **chip sequence，码片序列**, 码片序列具有正交性: $A\cdot B = 0$

发送: 所有station可以同时发送, 且具有叠加性
- 若发送 1, 则发送原序列
- 若发送 0, 则发送反序列
![](../assets/3252daceb5120660a228784e.png)
读取, from station X => $Channel \cdot X / 8$
- result = 1 $\Rightarrow$ X发送的是1
- result = 0 $\Rightarrow$ X未发送内容
- result = -1 $\Rightarrow$ X发送的是0
对接收信号与站点 X 的码片序列点积并除以码片长度：

- 结果 `1`：X 发送 bit 1。
- 结果 `0`：X 未发送。
- 结果 `-1`：X 发送 bit 0。

#### 2.4.4 WDM 波分复用

WDM 是光纤中的 FDM：利用不同波长（`c = λf`）在同一光纤中同时传输多路信号。
![](../assets/b2c5436c05c88d1af1a16215.png)
## 3. Public Switched Telephone Network 公用交换电话网络

![](../assets/4974ece13ce70f7b53b92c81.png)

### 3.1 PSTN 的组成

> [!note] 连接计算机的方法
>
>怎样连接计算机:
>- 对于小范围的, 可以使用LAN
>- 对于大范围, 需要依赖现有的通信设施, 例如PSTN

> [!warning] PSTN 与数据通信的差异
>
> 但是问题是传统 PSTN 主要为了传输人类语音设计, 和计算机需求不同

![](../assets/6f599f27fec1dcbb5df58101.png)

电话网由三部分组成：

- **Local loop，本地回路**：用户到交换局的线路，传统上为模拟双绞线。
- **Trunk，干线**：交换局之间的长距离连接，现代多为数字光纤。
- **Switching office，交换局**：将呼叫从一条干线切换到另一条干线。

早期电话网从全互连逐步发展为多层交换层次结构，以降低连线数量。PSTN 原本面向话音，后来通过数字化和光纤逐步改善数据通信能力。



![](../assets/43d238109ef388b8fed30ad5.png)
### 3.2 Local Loop：Modem、ADSL 与 FTTH

模拟信号和数字信号的转换:
- modems: modulator demodulator 调制解调器
- codecs: coder decoder 编码解码器
![](../assets/014b642e652a300f81d99c59.png)

- **Dial-up modem** 在约 3 kHz 的话音级线路上工作；V.90/V.92 可提供约 56 kbps 下行及更低的上行速率。
- **DSL: ADSL** 上行与下行带宽非对称
![](../assets/2ee66c389f0feaa423c007d9.png)
- **DSLAM** 位于运营商侧，处理 ADSL 数字信号并将分组接入 ISP 数据网。
- **FTTH，光纤到户**：将光纤直接延伸到家庭，减少最后一公里瓶颈。

### 7.3 Trunk：PCM、T-Carrier 与 SONET/SDH

话音在交换局由 **codec（coder-decoder）**数字化：每秒采样 8000 次，每个样本量化为 8 bit，即 **PCM，脉冲编码调制**。因此电话系统时间间隔常为 125 μs 的倍数。

- T1 载波速率为 1.544 Mbps，可 TDM 复用 24 路话音。
- **SONET / SDH** 定义统一的光网络波长、时序、帧结构和信令标准，以互联不同运营商。
- 基本 SONET 信道为 **STS-1**：每 125 μs 发送 810 B，总速率 51.84 Mbps；更高速率是其整数倍。光学载波称 **OC-n**。

### 7.4 Switching 交换方式

| Circuit Switching，电路交换 | Packet Switching，分组交换 |
| --- | --- |
| 建立端到端专用电路 | 将数据分成独立分组传送 |
| 资源在会话期间被预留 | 链路资源按需统计复用 |
| 传统 PSTN 的主要方式 | Internet 的主要方式 |

## 8. Access Networks 接入网络

### 8.1 Cellular Networks 蜂窝网络

移动通信经历 1G 至 5G：1G 为模拟语音，2G 为数字语音，3G 增加数据业务；4G 采用纯分组交换，不再使用电路交换语音。5G 继续提升能力并逐步部署。

### 8.2 Cable Networks 有线电视网络

有线网络可作为宽带接入网，典型结构为 **HFC（Hybrid Fiber-Coax，光纤同轴混合网）**：骨干使用光纤，最后一段使用同轴电缆。

### 8.3 接入方式比较

- Cable、FTTH、ADSL 的骨干现在都使用光纤，主要区别在最后一公里的物理层和链路层技术。
- 光纤和 ADSL 多为用户独享容量，带宽相对稳定；有线电视同一节点用户共享容量。
- ADSL 速率会随用户到中心局的距离增加而显著下降。
- 传统电话/DSL 基础设施通常比 cable 更可靠；ADSL 点到点特性也更利于安全。
- 卫星适合需要快速部署、地形恶劣或缺少地面基础设施的地区，也适合广播和机上互联网。

## 9. Policy at the PHY Layer 物理层政策

### 9.1 Spectrum Allocation 频谱分配

无线频谱是有限资源，需要国际和国家机构协调：

- **ITU** 提供国际建议。
- 中国无线电管理机构与美国 FCC 等负责本国监管。
- 分配方式可以是评审、抽签或拍卖。

部分 **ISM** 和 **U-NII** 频段可免许可使用，但具体位置和规则随国家/地区而不同。

### 9.2 Cellular 与 Telephone 的监管

蜂窝网络的标准统一性、号码规划、预付费模式和 **MVNO（移动虚拟网络运营商）**都会影响市场和用户体验。MVNO 自身不拥有基础网络，而是向拥有网络的运营商购买容量并提供服务。

电话网络政策则涉及本地与长途业务、垄断拆分和跨业务准入。技术融合使传统的电话、有线电视、移动和长途业务边界逐渐淡化。
