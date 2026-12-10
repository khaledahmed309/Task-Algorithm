
BUILDINGS = ['A','B','C','D','E']
CABLES = [
('A','B',4), ('A','C',3),
('B', 'C',2), ('B','D',5),
('C','D',3), ('C','E',6),
 ('D','E',2)
]

def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

def kruskal():
    parent = {x: x for x in BUILDINGS}
    result = []
    total = 0

    for u, v, w in sorted(CABLES, key=lambda x: x[2]):
        a, b = find(parent, u), find(parent, v)
        if a != b:
            parent[a] = b
            result.append((u, v, w))
            total += w

    return result, total

def prim():
    visited = {BUILDINGS[0]}
    result = []
    total = 0

    while len(visited) < len(BUILDINGS):
        for u, v, w in sorted(CABLES, key=lambda x: x[2]):
            if (u in visited) != (v in visited):
                result.append((u, v, w))
                visited.update([u, v])
                total += w
                break

    return result, total

k_edges, k_total = kruskal()
p_edges, p_total = prim()

print("Kruskal:", k_edges)
print("Total cost:", k_total)

print("\nPrim:", p_edges)
print("Total cost:", p_total)
