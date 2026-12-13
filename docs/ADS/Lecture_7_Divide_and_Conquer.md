## **Divide and Conquer**
- 将问题分成几个子问题, 分别地解决每个子问题, 最后合并子问题的答案用于原问题
- 一般符合: $T(N) = aT(N/b) + f(N)$
### **Closest Pair**
    在一个点的集合中,找到欧式距离最短的两个点
1. 一维情况:
    - 给点的坐标排序,求相邻两点距离,找出距离最短的两个点
    - $O(n)$
2. 二维情况:

    > [!note] 补充说明
    >
    > $O(n^2)$情况下一定能找到答案
    - Divide: draw vertical line L so that $n/2$ points on each side
    (大约即可,只需保证两边的点都是n的量级)
    - 划分一条带$\delta$ 来检查左右两个side中点的距离
        - 其中$\delta$是左边与右边区间中的最小距离
    - 划分多个$\frac{\delta}{2}×\frac{\delta}{2}$的小方格,确定每个点落在哪个小方格中,这样一个小方格中最多有一个点(任意一边的两个点间距离都$<\delta$)
    - 假设考察左边side的一个点,去检查右边side的点与他的距离,距离太远的小方格都不用去考察
     <a href="https://imgchr.com/i/pVOdirT"><div align=center><img src="https://s21.ax1x.com/2025/10/21/pVOdirT.png" width = 40% alt="pVOdirT.png" border="0" /></a>
     - Time complexity:
        在$2\delta$区域按照y-sorting分格:

        > [!tip] 理解与方法
        >
        >先把左右区域的点分别排序 左:$a_1<a_2<...<a_m$ 右:$b_1<b_2<...<b_{m'}$
        将$a_i$分别插入到b的序列中,就可以知道$a_i$附近的是哪些点,每次执行插入需要(二分搜索)$m'log{m'} < nlogn$

        $$
        T(n) = 2T(\frac{n}{2}) + O(nlogn)
        $$

        采用某种方法避免y-sorting,可以使其达到$O(n)$:

        > [!tip] 保持常数时间的搜索
        >
        > - 从大的区域中,已有所有点的y坐标的排序,只需要删除不在$2\delta$内的点,就可以得到一个$a_i$与$b_i$交错排列的序列,如果在这个序列内寻找b的左右常数个a,那么寻找的时间可能就不是常数时间了
        > - 为了避免这种情况,我们可以把连续的几个a b结点记录为红白结点,记录一个节点内有几个a or b,搜索的时候可以整个跳过一个红白结点,就可以保证寻找时间变为常数级  
        ![](../assets/f2cc60799788cc9d4d04eb7d.jpg)

        $$
        T(N) = 2T(\frac{N}{2}) + O(N)
        $$


        $$
        T(n) = O(nlogn)
        $$

### 求解递推式的三种方法
- 代入法: 先猜测, 然后递归地证明
- 递归树法
- 主定理:
    - 定义临界指数: $N^{log_ba}$, 这是所有子问题总规模的增长速率
    ![](../assets/9b47418e6a413a4065f9c803.png)
    - 另一种形式:
    ![](../assets/87e1df61b98f025b5261334e.png)
    ![](../assets/b5fecf72b937d8df8987b86b.png)
***
## 拓展部分
###  **Integer multiplication**
    常常是涉及到很大的数的乘法,本质上是寻找多项式的快速算法

> [!note] 补充说明
>
> 对于一个n次多项式,有两种表示方法
> 1. 给出n+1个系数
> 2. 给出n+1个点的取值(point value)

> [!note] 补充说明
>
> 用系数表示的多项式乘法,需要$n^2$次乘法
> 而用point value表示的乘法只需要将值相乘

Given two n-bit integers a and b, compute a × b
- long multiplication: $\Theta(n^2)$
- Divide-and-conquer multiplication:
    ![](../assets/59c134fa19997a6b2cf26d0d.png)
- To compute middle term $bc + ad$, use identity:

    $$
    bc + ad = ac + bd - (a - b)(c - d)
    $$

    ![](../assets/12db69a0cf548946cb7a3611.png)

    $$
    T(n) = 3T(\frac{n}{2}) + \Theta(n)
    $$

    $$  
    T(n) = \Theta(n^{log_{2}{3}})
    $$   

- 根据多项式,我们可以先将多项式的系数表示转换为point value表示,在结束乘法运算后再转换为系数表示
## 4. **Matrix multiplication**
    衡量需要进行多少次乘法运算
- 按照定义计算,$T(N) = \Theta(n^3)$,即需要进行$n^3$次乘法运算
