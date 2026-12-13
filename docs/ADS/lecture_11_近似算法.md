## 近似算法
- 对于优化问题, 找到多项式时间的近似最优解

> [!info] 输入规模与多项式时间
>
> 多项式时间指的是输入规模的多项式, 即存储这些数据需要多少的bit, 即$log(N)$的多项式时间
### 近似比
定义: 一个算法具有近似比$\rho$, 若堆任意大小n的输入, 该算法产生的解的成本C 与 最优解的成本C'之间的比值不超过$\rho$
![](../assets/bcdddc085f58aa3bcaf4c417.png)
### Bin packing
- 给定N个物品大小分别为$S_1, S_2 ... S_N$并且$0<S_i<=1$,每个箱子有单位容积, 寻找一种装箱方案,使得用最少的箱子(Bin)将物品都装起来
- Bin packing $\in$ NP-hard
1. `Next fit`: 依次装箱, 如果装不下就新开一个箱子
    - $T(N) = O(N)$
    ![](../assets/cc5f6ae756020baa932a5bde.png)
    - 最多用掉2个OPT
2. `First fit`: 从前往后一个一个检查是否能放下, 如果所有都装不下就再开一个
    - $T(N) = O(NlogN)$ 
3. `Best fit`: 将一个物品放在剩余空间最少的箱子中
- Online: 一次只能看到一个输入
    - [Theorem]: 存在某些输入, 使得至少需要5/3倍最优解的bins
- Offline: 一次可以看到全部的输入
    - `first fit decreasing`先将输入按照decreasing顺序排序, 再调用`first fit`
### Center selection
- 给定n个site, 挑选最多k个site成为center,使得最远的site到其最近center的距离最短
    1. center必须属于site
    2. center可以在规定范围内任意选择
- 近似方法
    1. 随机选择一个点
    2. 选择距离这个点最远的点作为新的center
    3. 重复2过程 
### 背包问题 Knapsack
