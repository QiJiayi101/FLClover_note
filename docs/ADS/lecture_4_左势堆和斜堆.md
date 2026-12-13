## **lecture 4 左势堆与斜堆**
### 左势堆
- 目的: 加速堆的merge到$O(N)$, 普通堆的merge的时间复杂度为$O(M+N)$
- 左势堆不改变堆的顺序性质, 但是改变堆的结构性质, 仍然是二叉树但是不再平衡
- 每个节点需要维护自身键值,左右子堆的地址,以及一个距离$Npl(X)$
    - Npl(NULL) = -1
    - Npl为从该节点到最近的没有两个children的路径长度
    - $Npl(X) = min{Npl(C) + 1 (for all C as children of X)}$
- 左势堆的每一个节点, 其左孩子的Npl总是大于等于右孩子的Npl
- 左偏通过维护整个堆的左偏,并不断往右侧合并,来实现每次往dist相对小的一侧塞东西
- Theorem: 一个拥有r个节点的左势堆, 在right path上至少有$2^r - 1$个节点
- merge:
    - 大致思路是先维护堆的性质,在回溯时维护左偏性质
    - 若不符合左偏性质,则交换左右子树
    - 递归式
        1. `Merge(H_1->right, H_2);`
        2. `Attach(H_2, H_1->Right);`
        3. `swap(H_1->Left, H_2->Right);`(if necessary)
    ![](../assets/276c0394ab4f2e08a528b905.png)
    - $T_p = O(log N)$
    - 迭代式
        - 额外维护两个指针, 分别指向两个待合并的根, 并不断合并直到两个指针都为空, 很类似于归并排序
        - 维护左偏性质时可以用一个栈记录合并的路径, 在merge后进行维护
- DeleteMin:
    1. Delete the root
    2. Merge the two subtrees
    - $T_p = O(log N)$
### 斜堆
- 斜堆是一个简化版本的左势堆
- 不再需要维护npl,而是无条件交换左右子堆
斜堆优势在于不需要额外的空间去存储路径长度, 而且不需要去考虑是否交换children
- 经过摊还分析: $T_{amortized} = O(log N)$
#### 摊还分析

> [!info] Heavy 与 Light 节点
>
> 如果一点节点`p`是**heavy**的, 当且仅当 其右子树中的节点的个数至少是全部节点的一半; **light**则相反

$$
\begin{aligned}
D_i = merge后的树的root \\
\Phi(D_i) = heavy节点的数量
\end{aligned}
$$

![](../assets/3aa28c75588cbe45ccadb0b8.png)
定义:
1. $l_i$: 第i个右路径上节点的轻子树大小
2. $h_i$: 第i个右路径上节点的重子树大小
3. $\Phi$为Heap中重节点的个数
性质:
1. 若一个节点是heavy node, 并且在其右子树中发生了merge, 则它**一定**变为一个light node
2. 若一个节点是light node, 并且在其右子树中发生了merge, 则它**可能**变成一个heavy node
3. 合并过程中, 若一个节点的heavy/light性质发生变化, 那么它原先一定在堆的最右侧路径上
![](../assets/56a663f66cafbdd458ef48c2.png)
