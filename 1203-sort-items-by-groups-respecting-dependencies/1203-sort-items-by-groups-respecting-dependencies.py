from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:
        # Give each ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_adj = [[] for _ in range(n)]
        group_adj = [[] for _ in range(m)]
        item_deg = [0] * n
        group_deg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_adj[b].append(i)
                item_deg[i] += 1

                if group[b] != group[i]:
                    group_adj[group[b]].append(group[i])
                    group_deg[group[i]] += 1

        def topo_sort(adj, deg):
            order = [u for u in range(len(adj)) if deg[u] == 0]
            for u in order:  # order grows while we iterate (BFS queue)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        order.append(v)
            return order if len(order) == len(adj) else []  # [] means cycle

        items = topo_sort(item_adj, item_deg)
        groups = topo_sort(group_adj, group_deg)
        if not items or not groups:
            return []

        bucket = [[] for _ in range(m)]
        for i in items:
            bucket[group[i]].append(i)

        return [i for g in groups for i in bucket[g]]