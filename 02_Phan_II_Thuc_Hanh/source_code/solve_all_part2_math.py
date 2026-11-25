import math
from collections import Counter

print("=== EX1: KNN 1D ===")
x_ex1 = [0.5, 3.0, 4.5, 4.6, 4.9, 5.2, 5.3, 5.5, 7.0, 9.5]
y_ex1 = ['-', '-', '+', '+', '+', '-', '-', '+', '-', '-']
z = 5.0
dists_ex1 = sorted([(abs(xi - z), i+1, xi, yi) for i, (xi, yi) in enumerate(zip(x_ex1, y_ex1))])
for d, idx, xi, yi in dists_ex1:
    print(f"  Point #{idx}: x={xi}, y={yi}, |x-5.0|={d:.1f}")
for k in [1, 3, 5, 9]:
    neighbors = dists_ex1[:k]
    counts = Counter(n[3] for n in neighbors)
    pred = '+' if counts['+'] > counts['-'] else '-'
    print(f"  k={k}: +={counts['+']}, -={counts['-']} -> Pred = {pred}")

print("\n=== EX2: KNN 2D ===")
data_ex2 = [
    (4, 3, '+'),
    (3, 7, '+'),
    (7, 4, '+'),
    (4, 1, '+'),
    (6, 5, '+'),
    (5, 6, '+'),
    (3, 7, '+'),
    (6, 2, '+'),
    (4, 6, '-'),
    (4, 4, '-'),
    (5, 8, '-'),
    (7, 8, '-'),
    (7, 6, '-'),
    (4, 10, '-'),
    (9, 7, '-'),
    (5, 4, '-'),
    (8, 5, '-'),
    (6, 6, '-'),
    (7, 4, '-'),
    (8, 8, '-'),
]
qx, qy = 7, 5
dists_ex2 = sorted([(math.hypot(x - qx, y - qy), i+1, x, y, c) for i, (x, y, c) in enumerate(data_ex2)])
for rank, (d, idx, x, y, c) in enumerate(dists_ex2, 1):
    print(f"  Rank {rank:2d} (Row {idx:2d}): ({x},{y}) class={c}, d={d:.4f} (d^2={(x-qx)**2+(y-qy)**2})")
for k in [1, 3, 5, 9]:
    neighbors = dists_ex2[:k]
    counts = Counter(n[4] for n in neighbors)
    print(f"  k={k}: +={counts['+']}, -={counts['-']}")

print("\n=== EX4: NAIVE BAYES BINARY ===")
records_ex4 = [
    (1, 0, 0, 0, '+'),
    (2, 0, 0, 1, '-'),
    (3, 0, 1, 1, '-'),
    (4, 0, 1, 1, '-'),
    (5, 0, 0, 1, '+'),
    (6, 1, 0, 1, '+'),
    (7, 1, 0, 1, '-'),
    (8, 1, 0, 1, '-'),
    (9, 1, 1, 1, '+'),
    (10, 1, 0, 1, '+'),
]
for cls in ['+', '-']:
    sub = [r for r in records_ex4 if r[4] == cls]
    n = len(sub)
    pa1 = sum(r[1] == 1 for r in sub) / n
    pb1 = sum(r[2] == 1 for r in sub) / n
    pc1 = sum(r[3] == 1 for r in sub) / n
    print(f"  Class {cls} (n={n}): P(A=1|{cls})={pa1}, P(B=1|{cls})={pb1}, P(C=1|{cls})={pc1}")
    print(f"             P(A=0|{cls})={1-pa1}, P(B=0|{cls})={1-pb1}, P(C=0|{cls})={1-pc1}")

print("\n=== EX6 & EX8: DECISION TREE (9 INSTANCES) ===")
dt_9 = [
    (1, 'T', 'T', 1.0, '+'),
    (2, 'T', 'T', 6.0, '+'),
    (3, 'T', 'F', 5.0, '-'),
    (4, 'F', 'F', 4.0, '+'),
    (5, 'F', 'T', 7.0, '-'),
    (6, 'F', 'T', 3.0, '-'),
    (7, 'F', 'F', 8.0, '-'),
    (8, 'T', 'F', 7.0, '+'),
    (9, 'F', 'T', 5.0, '-'),
]
def entropy(labels):
    n = len(labels)
    if n == 0: return 0.0
    c = Counter(labels)
    return -sum((v/n)*math.log2(v/n) for v in c.values() if v > 0)

def gini(labels):
    n = len(labels)
    if n == 0: return 0.0
    c = Counter(labels)
    return 1.0 - sum((v/n)**2 for v in c.values())

all_y = [r[4] for r in dt_9]
H_total = entropy(all_y)
G_total = gini(all_y)
print(f"  Total: +=4, -=5 -> Entropy = {H_total:.4f}, Gini = {G_total:.4f}")
for idx, name in [(1, 'a1'), (2, 'a2')]:
    vals = sorted(set(r[idx] for r in dt_9))
    w_ent = 0.0
    w_gini = 0.0
    for v in vals:
        sub_y = [r[4] for r in dt_9 if r[idx] == v]
        print(f"    {name}={v}: n={len(sub_y)}, +={sub_y.count('+')}, -={sub_y.count('-')}, H={entropy(sub_y):.4f}, Gini={gini(sub_y):.4f}")
        w_ent += (len(sub_y)/len(dt_9)) * entropy(sub_y)
        w_gini += (len(sub_y)/len(dt_9)) * gini(sub_y)
    print(f"  -> {name}: Weighted_H={w_ent:.4f}, IG={H_total - w_ent:.4f}, Weighted_Gini={w_gini:.4f}")

unique_a3 = sorted(set(r[3] for r in dt_9))
thresholds = [(unique_a3[i] + unique_a3[i+1])/2 for i in range(len(unique_a3)-1)]
print("  Continuous a3 candidate midpoints:", thresholds)
for t in thresholds:
    left_y = [r[4] for r in dt_9 if r[3] <= t]
    right_y = [r[4] for r in dt_9 if r[3] > t]
    w_ent = (len(left_y)/9)*entropy(left_y) + (len(right_y)/9)*entropy(right_y)
    w_gini = (len(left_y)/9)*gini(left_y) + (len(right_y)/9)*gini(right_y)
    print(f"    a3 <= {t:.1f}: Left(+={left_y.count('+')},-={left_y.count('-')}), Right(+={right_y.count('+')},-={right_y.count('-')}) -> IG={H_total - w_ent:.4f}, Gini={w_gini:.4f}")

print("\n=== EX7 (PAGE 7): DECISION TREE 20 CUSTOMERS ===")
dt_20 = [
    (1, 'M', 'Family', 'Small', 'C0'),
    (2, 'M', 'Sports', 'Medium', 'C0'),
    (3, 'M', 'Sports', 'Medium', 'C0'),
    (4, 'M', 'Sports', 'Large', 'C0'),
    (5, 'M', 'Sports', 'Extra Large', 'C0'),
    (6, 'M', 'Sports', 'Extra Large', 'C0'),
    (7, 'F', 'Sports', 'Small', 'C0'),
    (8, 'F', 'Sports', 'Small', 'C0'),
    (9, 'F', 'Sports', 'Medium', 'C0'),
    (10, 'F', 'Luxury', 'Large', 'C0'),
    (11, 'M', 'Family', 'Large', 'C1'),
    (12, 'M', 'Family', 'Extra Large', 'C1'),
    (13, 'M', 'Family', 'Medium', 'C1'),
    (14, 'M', 'Luxury', 'Extra Large', 'C1'),
    (15, 'F', 'Luxury', 'Small', 'C1'),
    (16, 'F', 'Luxury', 'Small', 'C1'),
    (17, 'F', 'Luxury', 'Medium', 'C1'),
    (18, 'F', 'Luxury', 'Medium', 'C1'),
    (19, 'F', 'Luxury', 'Medium', 'C1'),
    (20, 'F', 'Luxury', 'Large', 'C1'),
]
print(f"  Overall Gini = {gini([r[4] for r in dt_20]):.4f}")
for idx, name in [(0, 'Customer ID'), (1, 'Gender'), (2, 'Car Type'), (3, 'Shirt Size')]:
    vals = sorted(set(r[idx] for r in dt_20))
    wg = 0.0
    for v in vals:
        sub = [r[4] for r in dt_20 if r[idx] == v]
        wg += (len(sub)/20) * gini(sub)
        if name != 'Customer ID':
            print(f"    {name}={v}: n={len(sub)}, C0={sub.count('C0')}, C1={sub.count('C1')}, Gini={gini(sub):.4f}")
    print(f"  -> {name} Weighted Gini = {wg:.4f}")

print("\n=== EX7 (PAGE 8): K-MEANS (k=3) ===")
pts_km = {
    'A1': (2, 10), 'A2': (2, 5), 'A3': (8, 4), 'A4': (5, 8),
    'A5': (7, 5), 'A6': (6, 4), 'A7': (1, 2), 'A8': (4, 9)
}
centroids = [pts_km['A1'], pts_km['A4'], pts_km['A7']]
for it in range(1, 5):
    clusters = {0: [], 1: [], 2: []}
    print(f"  Iteration {it}, Centroids = {centroids}")
    for name, (px, py) in pts_km.items():
        ds = [math.hypot(px - cx, py - cy) for cx, cy in centroids]
        best = ds.index(min(ds))
        clusters[best].append(name)
        print(f"    {name}({px},{py}): d1={ds[0]:.4f}, d2={ds[1]:.4f}, d3={ds[2]:.4f} -> C{best+1}")
    new_centroids = []
    for c_idx in range(3):
        members = [pts_km[m] for m in clusters[c_idx]]
        mx = sum(p[0] for p in members)/len(members)
        my = sum(p[1] for p in members)/len(members)
        new_centroids.append((mx, my))
    print(f"    Clusters: {clusters}")
    print(f"    New Centroids: {[(round(x,4), round(y,4)) for x,y in new_centroids]}")
    if new_centroids == centroids:
        print("    CONVERGED!")
        break
    centroids = new_centroids

print("\n=== EX8 & EX9: ASSOCIATION RULES ===")
txs = [
    (1, '0001', {'a', 'd', 'e'}),
    (1, '0024', {'a', 'b', 'c', 'e'}),
    (2, '0012', {'a', 'b', 'd', 'e'}),
    (2, '0031', {'a', 'c', 'd', 'e'}),
    (3, '0015', {'b', 'c', 'e'}),
    (3, '0022', {'b', 'd', 'e'}),
    (4, '0029', {'c', 'd'}),
    (4, '0040', {'a', 'b', 'c'}),
    (5, '0033', {'a', 'd', 'e'}),
    (5, '0038', {'a', 'b', 'e'}),
]
for target in [{'e'}, {'b', 'd'}, {'b', 'd', 'e'}]:
    cnt = sum(target.issubset(t[2]) for t in txs)
    print(f"  [By Transaction ID (N=10)] {sorted(target)}: count={cnt}, s={cnt/10:.2f}")
s_e = sum({'e'}.issubset(t[2]) for t in txs)/10
s_bd = sum({'b','d'}.issubset(t[2]) for t in txs)/10
s_bde = sum({'b','d','e'}.issubset(t[2]) for t in txs)/10
print(f"  [By Tx] conf({{b,d}}->{{e}}) = {s_bde/s_bd:.4f}, conf({{e}}->{{b,d}}) = {s_bde/s_e:.4f}")

cust_baskets = {}
for cid, tid, items in txs:
    cust_baskets.setdefault(cid, set()).update(items)
for cid, b in sorted(cust_baskets.items()):
    print(f"  Customer {cid} merged basket: {sorted(b)}")
for target in [{'e'}, {'b', 'd'}, {'b', 'd', 'e'}]:
    cnt = sum(target.issubset(b) for b in cust_baskets.values())
    print(f"  [By Customer ID (N=5)] {sorted(target)}: count={cnt}, s={cnt/5:.2f}")
sc_e = sum({'e'}.issubset(b) for b in cust_baskets.values())/5
sc_bd = sum({'b','d'}.issubset(b) for b in cust_baskets.values())/5
sc_bde = sum({'b','d','e'}.issubset(b) for b in cust_baskets.values())/5
print(f"  [By Cust] conf({{b,d}}->{{e}}) = {sc_bde/sc_bd:.4f}, conf({{e}}->{{b,d}}) = {sc_bde/sc_e:.4f}")
