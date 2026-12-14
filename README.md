# Social network structure / 社交网络结构分析

Run from this directory with Python 3.10+.

```bash
python -m pip install -r requirements.txt
python main.py
```

Each row in sample_data.csv represents a simulated interaction. We sum positive weights in both directions for each pair. Degree centrality counts distinct neighbours relative to network size. PageRank uses interaction strength. Betweenness uses reciprocal strength as distance, assuming stronger ties are easier to traverse.

15 条模拟互动合并为 10 条无向边。每行按独立事件计入，重复导入会重复计权。割点移除后会使网络分裂。该模型不能推断真实转发方向或传播效果。

- network_edges.csv — cumulative weights and distances
- centrality.csv — three centrality measures and articulation points
- network_result.png — teal nodes are articulation points

![Network](network_result.png)
