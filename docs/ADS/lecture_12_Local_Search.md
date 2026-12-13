### 局部搜索
- 从一个当前解出发, 只关注"附近"邻居的解, 通过不断移动到更好的邻居, 逐步改进解的质量
- 当陷入`local optimum`时应该怎么做?
#### Metropolis Algorithm
- **标准局部搜索(梯度下降法)**:
    - 每次只接受改进当前解的邻域移动
    - 容易陷入`local optimum`
- **Metropolis Algorithm**
    - 允许以一定概率接受变差的移动
    - 有助于跳出`local optimum`
- 算法描述:
    - 当前解为$x$, 候选解为来自邻域中的$x'$
    - 计算目标值变化: $\Delta = f(x') - f(x)$
    - `Metropolis`接受准则
    ![](../assets/c478856eb5ad5fb546e475dd.png)
    - 其中$T$是控制参数
    - 当$T$较大时, 有较高概率接受劣解
    - 当$T->0$, 算法退化为梯度下降法
#### Hopfield Neural Networks
- State-flipping algorithm
![](../assets/3b1479ff78a536dc84f5e257.png)
#### 最大割问题
