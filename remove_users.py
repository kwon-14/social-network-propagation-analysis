from pathlib import Path
import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent
edges = pd.read_csv(base / 'network_edges.csv')
graph = nx.from_pandas_edgelist(edges, edge_attr=True)
rows = []
for node in [None, *sorted(graph)]:
    sample = graph.copy()
    if node is not None:
        sample.remove_node(node)
    groups = list(nx.connected_components(sample))
    isolated = ','.join(map(str, nx.isolates(sample)))
    rows.append((node if node is not None else 'none', len(groups),
                 max(map(len, groups)), nx.global_efficiency(sample), isolated))

pd.DataFrame(rows, columns=['removed', 'components', 'largest',
                            'unweighted_efficiency', 'isolated']).to_csv(
    base / 'removal.csv', index=False)

# Hold the layout fixed so that the missing link is easy to see.
pos = {1:(1,3), 2:(1,1), 3:(4,3), 4:(5,4), 5:(2.5,.5),
       6:(2.5,-.7), 7:(2.5,3.5), 8:(.7,4.5), 9:(4,1), 10:(5,0)}
fig, axes = plt.subplots(1, 2, figsize=(10, 5), layout='constrained')
for ax, title, g in zip(axes, ['All ten users', 'After removing user 9'],
                        [graph, nx.subgraph_view(graph, filter_node=lambda n: n != 9)]):
    nx.draw_networkx(g, pos, ax=ax, node_size=880, font_color='white',
                     node_color=['#247A77' if n in (9, 10) else '#233B49' for n in g],
                     edge_color='#91A5AD', width=[d['weight']*.6 for _, _, d in g.edges(data=True)])
    ax.set(xlim=(0, 5.8), ylim=(-1.4, 5.2), title=title)
    ax.set_axis_off()
fig.savefig(base / 'before_after.png', dpi=180)
