## **lecture 1 AVL Trees, Splay Trees and Amortized Analysis**
### AVL Trees
- 目的: 加快二叉搜索树BST的搜索,由于搜索的时间复杂度$T = O(height)$, 在某些插入顺序下, height有可能变为最坏的情况$O(N)$, 例如顺序插入$1,2,3,4,5...n$
- 定义AVL的性质: 对于一个非空二叉树, 假设其左右子树分别为$T_L$与$T_R$, 若其是高度平衡的,当且仅当:
    1. 其左右子树都是height balanced
    2. $|h_L - h_R| <= 1$
- 定义balance factor $BF(node) = h_L - h_R$
- 因此对于一个AVL Trees来说, 每个节点的BF为1,0,-1.
- 在插入以及删除之后,为了保持AVL的性质,引入一种操作rotation
    - RR rotation: 由于右子树的右节点引发的问题
    ```C
    struct Node* RR_roration(struct Node* N){
        \\首先要记录下来N的右节点与右节点的左节点,其中左节点需要连接到N的右节点
        struct node* x = N->right;
        struct node* T = x->left;

        \\旋转操作
        x->left = N;
        N->right = T;

        \\需要更新N与x的高度,需要先更新N再去更新x,此次仅展示伪代码
        N->height = 1+左节点与右节点高度大的
        x->height = 1+左节点与右节点高度大的

        return x; //x成为新的根
    }
    ```
    - LL rotation: 由左子树左节点引发的问题
    - LR rotation: 由左子树右节点引发的问题, 先对左节点进行RR rotation, 再对根节点进行LL rotation
    - RL rotation: 由右子树左节点引发的问题, 先对右节点进行LL rotation, 再对根节点进行RR rotation
    - 判断执行哪种旋转: 判断当前节点与子节点的平衡因子
- 插入操作
```C
1. 执行正常的BST的插入操作, 通过递归的方式, 这样后续只需要更新当前节点的高度并操作就好
2. 若不平衡执行旋转操作,并返回旋转后的根
```
- 经过证明得到$h = O(lnn)$
### Splay Trees
- 核心思想: 如果在每次插入删除时, 都要维护AVL树的性质,会产生非常大的开销,所以Splay Tree采用Lazy的思想,只在搜索时进行roration
- 每访问一个节点,就通过一系列操作将目标点转移到根部上
- Splaying操作不仅仅将被访问的节点移动到了root, 还大约将在这个path上的大多数的节点的depth减半了
- 旋转操作:
    - 对于任意一个节点X, 记其父节点为P, 其父节点的父节点记为G
    1. 当P为根时, 只需要进行一次single roration, 将X旋转到根节点
    2. 当P不是根节点时:
        1. `zig-zag` 当情况为LR/RL时, 进行一次LR或RL roration
        2. `zig-zig` 当情况为LL或RR时,进行一次Single roration
    3. 不断对X进行操作直到其成为根节点
- 删除操作:
    1. 寻找key并将其伸展到根节点
    2. 处理根节点:
        - 若没有左或右子树,直接返回子树
        - 若都有,寻找中序遍历的先继并伸展到左子树的根, 将原先的右子树挂到新根的右孩子

        > [!tip] 为什么右子树为空
        >
        > 由于其中序遍历的先继是左子树的最大值, 根据BST的性质, 其右子树一定为空
- 平摊分析
    - 关键需要找到一个势函数$\Phi$使得其与目标函数存在某种特定关系,使得通过分析这个势函数就可以得到目标函数
    - 其保证了Splay Trees在最坏单次操作是$O(n)$的情况下, 仍能保证均摊每次操作时间是$O(logn)$
    - 定义整棵树的势能为树中所有节点的rank之和
        - rank: $r(x) = log_2s(x)$, 其中s(x)为这颗树中所有节点总数
*****
