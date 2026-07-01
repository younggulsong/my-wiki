#!/usr/bin/env python3
"""Render the wiki's [[wikilink]] structure as a force-directed knowledge graph.

Usage:  python3 scripts/knowledge_graph.py
Output: assets/knowledge-graph.png

Requires: networkx, matplotlib, numpy  (pip install networkx matplotlib numpy)
"""
import os, re, glob
import numpy as np
import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONCEPTS = os.path.join(ROOT, "wiki", "concepts")
OUT = os.path.join(ROOT, "assets", "knowledge-graph.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

link_re = re.compile(r"\[\[([^\]|#]+)")
dom_re = re.compile(r"^domain:\s*\[([^\]]*)\]", re.M)

DOMAIN_COLORS = {
    "ai": "#58a6ff", "art": "#f778ba", "semiconductor": "#ffa657",
    "statistics": "#a5d6ff", "healthcare": "#3fb950", "mathematics": "#d2a8ff",
}
DEFAULT_COLOR = "#8b949e"

titles = {}
for path in glob.glob(os.path.join(CONCEPTS, "*.md")):
    title = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = dom_re.search(text)
    dom = m.group(1).split(",")[0].strip() if m else "unknown"
    titles[title] = dom

G = nx.Graph()
for t, d in titles.items():
    G.add_node(t, domain=d)
for path in glob.glob(os.path.join(CONCEPTS, "*.md")):
    src = os.path.splitext(os.path.basename(path))[0]
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for m in link_re.finditer(text):
        tgt = m.group(1).strip()
        if tgt in titles and tgt != src:
            G.add_edge(src, tgt)

deg = dict(G.degree())
comps = sorted(nx.connected_components(G), key=len, reverse=True)

def unit_layout(nodes):
    sub = G.subgraph(nodes)
    p = nx.spring_layout(sub, k=0.5, iterations=250, seed=7)
    xs = np.array([p[n][0] for n in nodes]); ys = np.array([p[n][1] for n in nodes])
    xs = (xs - xs.min()) / (np.ptp(xs) or 1); ys = (ys - ys.min()) / (np.ptp(ys) or 1)
    return {n: np.array([x, y]) for n, x, y in zip(nodes, xs, ys)}

big = [c for c in comps if len(c) >= 3]
order = sorted(big, key=len, reverse=True)
pos, slots, colw = {}, [1, 2, 0, 3], 1.25
for i, comp in enumerate(order):
    lay = unit_layout(list(comp))
    s = np.sqrt(len(comp) / len(order[0]))
    ox = (slots[i] if i < len(slots) else i) * colw
    oy = (1 - s) / 2
    for n, xy in lay.items():
        pos[n] = np.array([ox + xy[0] * s, oy + xy[1] * s])
plotG = G.subgraph([n for c in big for n in c])

node_colors = [DOMAIN_COLORS.get(titles.get(n, ""), DEFAULT_COLOR) for n in plotG.nodes()]
node_sizes = [30 + deg[n] * 20 for n in plotG.nodes()]

plt.figure(figsize=(26, 13), facecolor="#0d1117")
ax = plt.gca(); ax.set_facecolor("#0d1117")
nx.draw_networkx_edges(plotG, pos, edge_color="#2d333b", width=0.6, alpha=0.6)
nx.draw_networkx_nodes(plotG, pos, node_color=node_colors, node_size=node_sizes,
                       linewidths=0.5, edgecolors="#0d1117", alpha=0.96)

hubs = [n for comp in order for n in sorted(comp, key=lambda n: deg[n], reverse=True)[:14]]
placed, labels = [], {}
for n in sorted(hubs, key=lambda n: deg[n], reverse=True):
    x, y = pos[n]
    if all((x - px) ** 2 + (y - py) ** 2 > 0.0016 for px, py in placed):
        labels[n] = n; placed.append((x, y))
nx.draw_networkx_labels(plotG, pos, labels=labels, font_size=9.5,
                        font_color="#e6edf3", font_weight="bold")

from matplotlib.lines import Line2D
present = {titles[n]: DOMAIN_COLORS[titles[n]] for n in plotG.nodes() if titles.get(n) in DOMAIN_COLORS}
legend = [Line2D([0], [0], marker='o', color='none', markerfacecolor=c, markersize=13,
                 label=d.capitalize()) for d, c in sorted(present.items())]
leg = ax.legend(handles=legend, loc="lower left", frameon=False, fontsize=14,
                labelcolor="#e6edf3", title="Domain", title_fontsize=15, ncol=len(legend))
leg.get_title().set_color("#e6edf3")

plt.title("my-wiki  ·  a personal knowledge graph", color="#e6edf3",
          fontsize=30, pad=18, fontweight="bold")
plt.axis("off"); plt.margins(0.02)
plt.tight_layout()
plt.savefig(OUT, dpi=100, facecolor="#0d1117", bbox_inches="tight", pad_inches=0.3)
print("wrote", OUT)
