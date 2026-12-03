def toposort(before):  # before[v]: everything that must come before v
    after = [[] for _ in before]  # after[u]: everything that waits for u
    for v, earlier in enumerate(before):
        for u in earlier:
            after[u].append(v)
    need = list(map(len, before))  # need[v]: how many v still waits for
    ready = [v for v, count in enumerate(need) if not count]
    for u in ready:  # the list grows while we walk it
        for v in after[u]:
            need[v] -= 1
            if not need[v]:
                ready.append(v)
    return ready if len(ready) == len(before) else []  # a cycle leaves somebody waiting


class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        item_order = toposort(beforeItems)
        if not item_order:
            return []

        group_before = [set() for _ in range(next_group)]
        for v in range(n):
            gv = group[v]
            for u in beforeItems[v]:
                gu = group[u]
                if gu != gv:
                    group_before[gv].add(gu)

        group_order = toposort([list(s) for s in group_before])
        if not group_order:
            return []

        grouped_items = [[] for _ in range(next_group)]
        for v in item_order:
            grouped_items[group[v]].append(v)

        ans = []
        for g in group_order:
            ans.extend(grouped_items[g])
        return ans
