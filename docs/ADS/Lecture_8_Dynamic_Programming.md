## **Dynamic Programming 动态规划**
对于重叠子问题的问题, 使用某种方式储存子问题的答案(fill table), 减少重复计算子问题浪费的时间
### 斐波那契数列
递归法计算会导致大量重复的无意义计算, 可以将计算结果储存下来来节省时间
![](../assets/1c9db673f5ec660dce9f4edb.png)
###  **Ordering Matrix Multiplications**
- 两个矩阵相乘 $M_{[a*b]}$ $M_{[b*c]}$ 需要进行$a*b*c$次乘法
- Problem: 根据结合律,按照哪种计算方式可以有最小的计算时间(即最少次乘法)
- $b_n$表示计算n个矩阵相乘的不同方式的个数

    $$
    \begin{gathered}
    b_n =  \sum_{i=1}^{n-1} b_i b_{n-i} \\
    b_n = O(\frac{4^n}{n\sqrt{n}})
    \end{gathered}
    $$


![](../assets/6f96fa3e198c38771e93909d.png)
![](../assets/ab0d2033356e02dfc77d72f8.png)
- 参数含义:
  - `r[]`是长度为N+1的数组, 其中r[i]表示第i个矩阵的列数, 也是第i+1个矩阵的行数
  - N 表示矩阵个数
  - M 是一个二维数组, `M[i][j]`储存第i个到第j个矩阵相乘需要的最小乘法次数
- 代码过程:
    - 第一个`for`初始化对角线
    - 最外层`for` 对子链的长度进行递增
    - 中间层`for` 枚举起始位置
    - 最内层`for` 枚举分割点
### **Optimal Binary Search Tree**
![](../assets/a75e6a691533a5f9614f4a42.png)
- 树的结构不固定, 但是词的顺序唯一确定
- 目标是使$T(N)$,即预期的访问时间最小
- $T(N) = O(N^3)$
### **All-Pairs Shortest Path**
- $T(N) = O(N^3)$
***
## 拓展内容
### **Sequence Alignment 字符串匹配**
- 在所有对齐方式中找到最短的alignment: mismatch, gap;
- $cost = \sum(\delta + \alpha)$
  ![](../assets/7247e57beb8420b73e95cc88.png)
  $T(N) = O(M*N)$
