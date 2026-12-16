# SPDX-License-Identifier: MIT
import gc
import os
from _heapq import heappop, heappush

gc.disable()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        a = list(map(int, f.read().split()))
    i = 1
    lines = []
    for _ in range(a[0]):
        n, m, s = a[i], a[i + 1], a[i + 2]
        i += 3
        adj = [[] for _ in range(n)]
        dist = [1 << 62] * n
        heap = []
        for _ in range(s):
            hub = a[i]
            i += 1
            dist[hub] = 0
            heap.append(hub)
        for _ in range(m):
            adj[a[i]].append(a[i + 1] << 20 | a[i + 2])
            i += 3
        count = 0
        total = 0
        while heap:
            p = heappop(heap)
            d = p >> 13
            u = p & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, nd << 13 | v)
        lines.append(f"{count} {total}")
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as f:
        f.write("\n".join(lines) + "\n")


main()
