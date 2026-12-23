# -*- coding: utf-8 -*-
"""
Foxtrot / Rumba network: who holds it together, are they still active,
and how much of the picture is an effect of press coverage.

Input : data/actors.csv, data/ties.csv
Output: results/*.csv, results/summary.json
Run   : python analysis.py        (needs numpy, networkx, scipy)
"""
import csv, itertools, json, math, os, random
from collections import defaultdict
import networkx as nx
import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261223
ONE_WAY = {"command", "resource"}          # superior -> subordinate, supplier -> receiver
ROLES = ["coordinator", "itinerant", "representative", "gatekeeper", "liaison"]
OUT_OF_ACTION = {"convicted", "arrested_or_charged", "dead"}


def read(name):
    with open(os.path.join(HERE, "data", name), encoding="utf8") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with open(os.path.join(HERE, "results", name), "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def graph(actors, ties):
    g = nx.Graph()
    g.add_nodes_from(actors)
    for s, t, _, w in ties:
        g.add_edge(s, t, weight=w)
    return g


def arcs(ties):
    a = set()
    for s, t, kind, _ in ties:
        a.add((s, t))
        if kind not in ONE_WAY:
            a.add((t, s))
    return a


def frag(g):
    """Borgatti's distance-weighted fragmentation: 0 = everyone adjacent, 1 = nobody connected."""
    n = g.number_of_nodes()
    if n < 2:
        return 1.0
    ix = {v: i for i, v in enumerate(g)}
    adj = [0] * n
    for s, t in g.edges():
        adj[ix[s]] |= 1 << ix[t]
        adj[ix[t]] |= 1 << ix[s]
    tot = 0.0
    for i in range(n):                       # breadth-first search on bit masks
        seen = front = 1 << i
        d = 0
        while front:
            d += 1
            nxt = 0
            while front:
                low = front & -front
                nxt |= adj[low.bit_length() - 1]
                front ^= low
            front = nxt & ~seen
            seen |= front
            tot += bin(front).count("1") / d
    return 1 - tot / (n * (n - 1))


def without(g, s):
    h = g.copy()
    h.remove_nodes_from(s)
    return h


def role(a, b, c):
    if a == b == c: return "coordinator"
    if a == c: return "itinerant"
    if a == b: return "representative"
    if b == c: return "gatekeeper"
    return "liaison"


def two_paths(actors, ar):
    ins, outs = defaultdict(list), defaultdict(list)
    for s, t in ar:
        outs[s].append(t)
        ins[t].append(s)
    return {v: [(i, k) for i in ins[v] for k in outs[v] if i != k] for v in actors}


def brokerage(paths, grp):
    r = {v: dict.fromkeys(ROLES, 0) for v in paths}
    for v, pp in paths.items():
        for i, k in pp:
            r[v][role(grp[i], grp[v], grp[k])] += 1
    return r


def brokerage_test(actors, ties, grp, nperm=10000, seed=SEED):
    """Gould-Fernandez roles with a label-permutation test (topology fixed) and BH correction."""
    rnd = random.Random(seed)
    actors = sorted(actors)
    paths = two_paths(actors, arcs(ties))
    obs = brokerage(paths, grp)
    active = {v: p for v, p in paths.items() if p}
    ge = {(v, r): 0 for v in active for r in ROLES}
    labels = [grp[a] for a in actors]
    for _ in range(nperm):
        rnd.shuffle(labels)
        b = brokerage(active, dict(zip(actors, labels)))
        for v in active:
            for r in ROLES:
                ge[v, r] += b[v][r] >= obs[v][r]
    tests = [(v, r, obs[v][r], (ge[v, r] + 1) / (nperm + 1)) for v in active for r in ROLES if obs[v][r]]
    tests.sort(key=lambda x: x[3])
    m, q, cur = len(tests), {}, 1.0
    for rank in range(m, 0, -1):
        v, r, _, p = tests[rank - 1]
        cur = min(cur, p * m / rank)
        q[v, r] = cur
    return obs, [(v, r, n, p, q[v, r]) for v, r, n, p in tests]


def best_set(g, k):
    """Key Player Problem (KPP-Neg), exhaustive."""
    return max(itertools.combinations(sorted(g), k), key=lambda s: frag(without(g, s)))


def rank_of(d, v, high=True):
    x = d[v]
    return 1 + sum((y > x) if high else (y < x) for y in d.values())


def main():
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    A = {r["id"]: r for r in read("actors.csv")}
    T = [(r["source"], r["target"], r["kind"], int(r["evidence_strength"])) for r in read("ties.csv")]
    grp = {a: r["network"] for a, r in A.items()}
    st = {a: r["status_2026_12_23"] for a, r in A.items()}
    cov = {a: int(r["records_mentioning"]) for a, r in A.items()}
    lab = {a: r["label"] for a, r in A.items()}
    g = graph(A, T)
    S = {"actors": len(A), "ties": g.number_of_edges()}

    # 1. five ways of finding key people -------------------------------------
    deg = dict(g.degree())
    btw = nx.betweenness_centrality(g)
    con = {v: c for v, c in nx.constraint(g, weight="weight").items() if c == c}
    obs, tests = brokerage_test(A, T, grp)
    brk = {v: sum(obs[v].values()) for v in A}
    base = frag(g)
    gain = {v: frag(without(g, [v])) - base for v in A}
    connected2 = {v: con[v] for v in con if deg[v] >= 2}
    tops = {
        "degree": sorted(A, key=lambda v: -deg[v])[:6],
        "betweenness": sorted(A, key=lambda v: -btw[v])[:6],
        "structural_holes": sorted(connected2, key=lambda v: con[v])[:6],
        "brokerage": sorted(A, key=lambda v: -brk[v])[:6],
        "removal_effect": sorted(A, key=lambda v: -gain[v])[:6],
    }
    rows = [dict(id=v, label=lab[v], network=grp[v], status=st[v], records_mentioning=cov[v], degree=deg[v],
                 betweenness=round(btw[v], 4), constraint=round(con[v], 3) if v in con else "",
                 two_paths=brk[v], removal_effect=round(gain[v], 4),
                 methods_in_top6=sum(v in t for t in tops.values())) for v in A]
    rows.sort(key=lambda r: (-r["methods_in_top6"], -r["degree"]))
    write("key_people.csv", rows)
    union = sorted({v for t in tops.values() for v in t}, key=lambda v: (-sum(v in t for t in tops.values()), v))
    S["top6"] = {k: [lab[v] for v in t] for k, t in tops.items()}
    S["union"] = [[lab[v], st[v], sum(v in t for t in tops.values())] for v in union]
    write("brokerage_tests.csv", [dict(id=v, label=lab[v], role=r, two_paths=n, p=round(p, 4), p_bh=round(q, 4))
                                  for v, r, n, p, q in tests])
    S["brokerage_significant_after_BH"] = [[lab[v], r, round(p, 4), round(q, 4)] for v, r, n, p, q in tests if q < .05]
    S["best_sets"] = {k: [lab[v] for v in best_set(g, k)] for k in (1, 2, 3)}

    # 2. what is left --------------------------------------------------------
    c = defaultdict(int)
    for v in A: c[st[v]] += 1
    S["status_counts"] = dict(c)
    layer = defaultdict(lambda: [0, 0])
    for v, r in A.items():
        if r["network"] == "foxtrot":
            layer[r["layer"]][0] += 1
            layer[r["layer"]][1] += st[v] in OUT_OF_ACTION
    S["foxtrot_layers_total_out"] = dict(layer)
    gone = [v for v in A if st[v] in OUT_OF_ACTION]
    left = without(g, gone)
    rnd = random.Random(SEED)
    S["after_removals"] = dict(removed=len(gone), left=len(left), ties_left=left.number_of_edges(),
                               left_people=[[lab[v], st[v], left.degree(v)] for v in left])
    S["majid_contacts"] = dict(total=deg["rawa_majid"], out=sum(st[v] in OUT_OF_ACTION for v in g["rawa_majid"]),
                               remaining=[[lab[v], st[v], g["rawa_majid"][v]["weight"]] for v in g["rawa_majid"]
                                          if st[v] not in OUT_OF_ACTION])
    S["fragmentation"] = dict(start=round(base, 3), all_out_removed=round(frag(left), 3),
                              only_majid_removed=round(frag(without(g, ["rawa_majid"])), 3),
                              all_out_and_majid=round(frag(without(g, gone + ["rawa_majid"])), 3))

    # does it still exist as a network? the same measures before and after removals
    def snapshot(h, ties):
        sub = [t for t in ties if t[0] in h and t[1] in h]
        paths = two_paths(list(h), arcs(sub))
        d, b = dict(h.degree()), nx.betweenness_centrality(h)
        big = max(nx.connected_components(h), key=len)
        fox = [v for v in h if grp[v] == "foxtrot"]
        return dict(people=len(h), ties=h.number_of_edges(), largest_group=len(big),
                    foxtrot_people=len(fox), foxtrot_internal_ties=h.subgraph(fox).number_of_edges(),
                    majid_ties=d["rawa_majid"], majid_betweenness=round(b["rawa_majid"], 3),
                    majid_two_paths=len(paths["rawa_majid"]), all_two_paths=sum(map(len, paths.values())),
                    majid_effective_size=round(nx.effective_size(h, ["rawa_majid"])["rawa_majid"], 2) if d["rawa_majid"] else 0)
    solid = [t for t in T if t[3] >= 2]
    snaps = {"before": snapshot(g, T), "after": snapshot(left, T),
             "after_without_inferred_ties": snapshot(without(graph(A, solid), gone), solid)}
    write("then_now.csv", [dict(measure=k, **{n: s[k] for n, s in snaps.items()}) for k in snaps["before"]])
    S["then_now"] = snaps

    # 3. visibility ----------------------------------------------------------
    ids = sorted(A)
    rho = spearmanr([cov[v] for v in ids], [deg[v] for v in ids])
    ids2 = [v for v in ids if v != "rawa_majid"]
    rho2 = spearmanr([cov[v] for v in ids2], [deg[v] for v in ids2])
    S["coverage_vs_degree"] = dict(rho=round(rho[0], 3), p=float("%.2g" % rho[1]), without_majid=round(rho2[0], 3),
                                   p_without=float("%.2g" % rho2[1]))
    m_ties = [t for t in T if "rawa_majid" in t[:2]]
    others = [t for t in T if "rawa_majid" not in t[:2]]
    S["majid"] = dict(degree=deg["rawa_majid"], records=cov["rawa_majid"],
                      next_degree=max(d for v, d in deg.items() if v != "rawa_majid"),
                      inferred_ties=sum(t[3] == 1 for t in m_ties))
    vis = []
    for keep in range(len(m_ties), 1, -1):
        r_d = r_b = r_f = 0
        n = 1 if keep == len(m_ties) else 400
        for _ in range(n):
            h = graph(A, others + rnd.sample(m_ties, keep))
            r_d += rank_of(dict(h.degree()), "rawa_majid") == 1
            b = nx.betweenness_centrality(h)
            r_b += rank_of(b, "rawa_majid") == 1
        vis.append(dict(majid_ties_kept=keep, first_by_degree=round(r_d / n, 3), first_by_betweenness=round(r_b / n, 3)))
    write("majid_equal_coverage.csv", vis)
    strong = graph(A, [t for t in T if t[3] >= 2])
    court = graph(A, [t for t in T if t[3] == 3])
    S["majid_strict_evidence"] = {
        n: dict(degree=h.degree("rawa_majid"), rank_degree=rank_of(dict(h.degree()), "rawa_majid"),
                rank_betweenness=rank_of(nx.betweenness_centrality(h), "rawa_majid"))
        for n, h in (("police_press_court", strong), ("court_only", court))}

    # 4. the financier -------------------------------------------------------
    S["jenny"] = dict(degree=deg["jenny"], evidence=[t[3] for t in T if "jenny" in t[:2]],
                      betweenness=round(btw["jenny"], 4), two_paths=brk["jenny"],
                      rank_betweenness=rank_of(btw, "jenny"), removal_effect=round(gain["jenny"], 4),
                      rank_removal=rank_of(gain, "jenny"), records=cov["jenny"])
    bosses = defaultdict(list)
    for v, r in A.items():
        if r["layer"] == "instigator" and r["network"] != "foxtrot": bosses[r["network"]].append(v)
    nets = sorted(bosses)
    fin = []
    for m in range(0, 7):
        rb, rf = [], []
        for _ in range(1 if m == 0 else 300):
            extra = [("jenny", rnd.choice(bosses[x]), "resource", 1) for x in rnd.sample(nets, m)]
            h = graph(A, T + extra)
            b = nx.betweenness_centrality(h)
            f0 = frag(h)
            rb.append(rank_of(b, "jenny"))
            gn = {v: frag(without(h, [v])) - f0 for v in A if h.degree(v)}
            rf.append(rank_of(gn, "jenny"))
        fin.append(dict(other_networks_served=m, median_rank_betweenness=float(np.median(rb)),
                        median_rank_removal_effect=float(np.median(rf)),
                        share_top3_removal=round(float(np.mean([x <= 3 for x in rf])), 3)))
    write("financier_what_if.csv", fin)
    S["financier_what_if"] = fin

    with open(os.path.join(HERE, "results", "summary.json"), "w", encoding="utf8") as f:
        json.dump(S, f, ensure_ascii=False, indent=1)
    print(json.dumps(S, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
