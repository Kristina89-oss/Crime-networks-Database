"""Draws images/network_then_now.png and images/financier_what_if.png from data/ and results/."""
import csv, math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx

H = os.path.dirname(os.path.abspath(__file__))
rd = lambda *p: list(csv.DictReader(open(os.path.join(H, *p), encoding="utf8")))
INK, MUTED, OFF, FREE, UNK = "#191919", "#666666", "#c9c9c9", "#f47230", "#257de0"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
A = {r["id"]: r for r in rd("data", "actors.csv")}
g = nx.Graph()
g.add_nodes_from(A)
g.add_edges_from((t["source"], t["target"]) for t in rd("data", "ties.csv"))
OUT = {"convicted", "arrested_or_charged", "dead"}
out = {v for v in A if A[v]["status_2026_12_23"] in OUT}
main = [v for c in nx.connected_components(g) if "rawa_majid" in c for v in c]
pos = nx.kamada_kawai_layout(g.subgraph(sorted(main)))
comps = sorted((sorted(c) for c in nx.connected_components(g) if "rawa_majid" not in c), key=lambda c: (-len(c), c))
width = [max(.16, .13 * len(c)) for c in comps]
x0, gap = -1.05, (2.1 - sum(width)) / max(1, len(comps) - 1)
for c, w in zip(comps, width):               # each separate group is drawn on its own small circle
    r = .15 if len(c) > 3 else .08
    if "tenezos" in c:                       # keep the labelled person at the top of the circle
        c = [c[0] if c[0] != "tenezos" else c[1], "tenezos"] + [v for v in c if v != "tenezos"][1:]
    for i, v in enumerate(c):
        t = 2 * math.pi * i / len(c)
        rr = r if len(c) > 1 else 0
        pos[v] = (x0 + w / 2 + .75 * rr * math.cos(t), -1.27 + rr * math.sin(t))
    x0 += w + gap
sizes = {v: 60 + 34 * g.degree(v) for v in A}
SHORT = {v: r["label"].replace(" (alias)", "").split()[-1] if "(alias)" not in r["label"] else r["label"].replace(" (alias)", "")
         for v, r in A.items() if not v.startswith("P")}


def color(v):
    s = A[v]["status_2026_12_23"]
    return OFF if s in OUT else FREE if s in ("at_large", "unidentified") else UNK


EN = dict(
    names={}, then="Everyone documented: {} people, {} ties", now="Not arrested, convicted or dead: {} people, {} ties",
    free="At large or unidentified", unk="Status not established", out="Arrested, convicted or dead",
    title="Most of the documented Foxtrot-era network is out of action; its leader is not",
    note="Status on 23 December 2026. Circle size = number of documented ties. Bottom: separate groups with no documented tie to the main one.",
    y="Median importance rank of 42", x="Other networks the money changer is assumed to serve",
    title2='"Jenny" ranks 13th on one inferred tie; serving more networks would change that', num="#{:.0f}",
    note2="Hypothesis: 300 random draws per point. Rank by how much the network fragments if removed.")
RU = dict(
    names={'"Jenny"': "«Jenny»", '"Agent 47"': "«Agent 47»", "Majid": "Маджид", "Shafie": "Шафи", "Mohdhi": "Мохдхи", "Abdo": "Абдо", "Namdar": "Намдар", "Shehab": "Шехаб",
           "Peykar": "Пейкар", "Araya": "Арайя", "Tenezos": "Тенезос"},
    then="Все, кто описан в источниках: {} человека, связей: {}", now="Не арестованы, не осуждены, живы: {} человек, связей: {}",
    free="На свободе или не установлен", unk="Статус неизвестен", out="Арестован, осуждён или мёртв",
    title="Большая часть известной сети времён Foxtrot выбыла, но её лидер на свободе",
    note="Статус на 23 декабря 2026 года. Размер круга = число известных связей. Внизу: группы, у которых нет известной связи с основной.",
    y="Место по важности из 42 (медиана)", x="Сколько ещё сетей, по предположению, обслуживает меняла",
    title2="«Jenny» сейчас 13-й: известна одна его связь. С новыми сетями он выше", num="{:.0f}-е",
    note2="Гипотеза: 300 случайных вариантов на точку. Место по тому, насколько сеть распадётся без человека.")


def draw(L, suf):
    fig, ax = plt.subplots(1, 2, figsize=(15, 8.2), facecolor="white")
    for k, a in enumerate(ax):
        a.set_axis_off()
        gone = out if k else set()
        e = [x for x in g.edges if not gone & set(x)]
        nx.draw_networkx_edges(g, pos, edgelist=e, ax=a, edge_color="#8c8c8c", width=1.4)
        if k:
            nx.draw_networkx_nodes(g, pos, nodelist=sorted(out), ax=a, node_color="white", edgecolors="#d6d6d6",
                                   node_size=[sizes[v] for v in sorted(out)])
        show = [v for v in A if v not in gone]
        nx.draw_networkx_nodes(g, pos, nodelist=show, ax=a, node_color=[color(v) if k else "#8c8c8c" for v in show],
                               edgecolors="white", linewidths=2, node_size=[sizes[v] for v in show])
        for v, s in SHORT.items():
            if v in gone:
                continue
            a.annotate(L["names"].get(s, s), pos[v], xytext=(0, 7 + sizes[v] ** .5 / 2), textcoords="offset points", ha="center", fontsize=10.5,
                       color=INK, bbox=dict(fc="white", ec="none", pad=.8, alpha=.8))
        a.set_ylim(-1.5, 1.18)
        a.set_xlim(-1.18, 1.18)
    left_ties = sum(not out & set(x) for x in g.edges)
    ax[0].set_title(L["then"].format(len(A), g.number_of_edges()), loc="left", fontsize=13)
    ax[1].set_title(L["now"].format(len(A) - len(out), left_ties), loc="left", fontsize=13)
    hd = [plt.Line2D([], [], marker="o", ls="", ms=10, mfc=c, mec=m, label=l) for c, m, l in
          ((FREE, "white", L["free"]), (UNK, "white", L["unk"]), ("white", "#c4c4c4", L["out"]))]
    ax[1].legend(handles=hd, loc="lower left", bbox_to_anchor=(0, .94), ncol=3, columnspacing=1.2, handletextpad=.2, frameon=False, fontsize=10.5)
    fig.suptitle(L["title"], x=.02, ha="left", fontsize=17, weight="bold")
    fig.text(.02, .02, L["note"],
             fontsize=10, color=MUTED)
    fig.tight_layout(rect=(0, .04, 1, .95))
    fig.savefig(os.path.join(H, "images", "network_then_now%s.png" % suf), dpi=130)

    W = rd("results", "financier_what_if.csv")
    fig, a = plt.subplots(figsize=(9, 4.8), facecolor="white")
    x = [int(r["other_networks_served"]) for r in W]
    y = [float(r["median_rank_removal_effect"]) for r in W]
    a.plot(x, y, color=UNK, lw=2, ls="--", marker="o", ms=9, mec="white", mew=2)
    for i, j in zip(x, y):
        a.annotate(L["num"].format(j), (i, j), xytext=(8, -14 if i < 3 else -16), textcoords="offset points", fontsize=11)
    a.set_ylim(15, 0)
    a.set_yticks([1, 5, 10, 15])
    a.set_xticks(x)
    a.set_ylabel(L["y"], color=MUTED)
    a.set_xlabel(L["x"], color=MUTED)
    a.tick_params(colors=MUTED, length=0)
    a.grid(axis="y", color="#e6e6e6")
    a.set_axisbelow(True)
    for s in a.spines.values():
        s.set_visible(False)
    fig.suptitle(L["title2"], x=.03, ha="left", fontsize=12.5, weight="bold")
    fig.text(.03, .015, L["note2"],
             fontsize=9, color=MUTED)
    fig.tight_layout(rect=(0, .04, 1, .97))
    fig.savefig(os.path.join(H, "images", "financier_what_if%s.png" % suf), dpi=130)
    plt.close("all")


draw(EN, "")
draw(RU, "_ru")
