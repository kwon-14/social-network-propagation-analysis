from pathlib import Path
import math
import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent


def build_graph(events):
    graph = nx.Graph()
    for row in events.itertuples(index=False):
        u, v, weight = row.source, row.target, float(row.weight)
        if pd.isna(u) or pd.isna(v) or not math.isfinite(weight) or weight <= 0:
            raise ValueError(f"Invalid interaction: {row}")
        total = graph.get_edge_data(u, v, {}).get("weight", 0) + weight
        graph.add_edge(u, v, weight=total, distance=1 / total)
    return graph


def main():
    graph = build_graph(pd.read_csv(BASE / "sample_data.csv"))
    cuts = set(nx.articulation_points(graph))
    scores = pd.DataFrame({
        "degree_centrality": nx.degree_centrality(graph),
        "betweenness_centrality": nx.betweenness_centrality(graph, weight="distance"),
        "pagerank_score": nx.pagerank(graph, weight="weight"),
    })
    scores["articulation_point"] = scores.index.isin(cuts)
    scores = scores.sort_values("pagerank_score", ascending=False)
    scores.to_csv(BASE / "centrality.csv", index_label="user_id")
    nx.to_pandas_edgelist(graph)[["source", "target", "distance", "weight"]].to_csv(BASE / "network_edges.csv", index=False)
    print(scores.round(4))
    fig, ax = plt.subplots(figsize=(9, 6))
    nx.draw_networkx(graph, nx.spring_layout(graph, seed=24, weight=None), ax=ax,
                     node_color=["#247A77" if u in cuts else "#233B49" for u in graph],
                     node_size=1050, font_color="white", edge_color="#98A8AE",
                     width=[graph[u][v]["weight"] * .65 for u, v in graph.edges])
    ax.margins(.15)
    ax.set_axis_off()
    ax.set_title("Teal nodes mark articulation points. Thicker lines indicate stronger ties.")
    fig.savefig(BASE / "network_result.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
