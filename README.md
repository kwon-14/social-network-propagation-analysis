# Who keeps the network connected?

User 10 has just one neighbour. Remove user 9 and everyone else can still reach each other, but user 10 is on their own.

![The same network before and after removing user 9](before_after.png)

I tried this with [each user in turn](removal.csv), starting from the full network every time. Removing 3, 5, 7 or 9 left eight people connected and one isolated. Removing any of the other six left all nine connected.

User 3 ranked first on PageRank and user 9 ranked first on betweenness. Those rankings alone would miss how much users 6 and 8 depend on 5 and 7 respectively.

在这组模拟互动中，用户 6 只与 5 相连，用户 8 只与 7 相连。即使一个人在全网的排名不靠前，也可能是另一个人唯一的联系人。

## How the graph was built

[15 simulated interactions](sample_data.csv) give [10 undirected ties](network_edges.csv). Each row counts once. I added the weights in both directions. The graph records connections but cannot tell us who shared a message first.

[PageRank](centrality.csv) uses tie strength. For betweenness, I used its reciprocal as distance. The removal table also reports unweighted global efficiency, the mean reciprocal hop distance between remaining users. Disconnected pairs contribute zero.

~~~bash
python -m pip install -r requirements.txt
python main.py
python remove_users.py
~~~

The first script rebuilds the graph and [highlights all four cut vertices](network_result.png). The second recreates the comparison above. Line width shows tie strength.
