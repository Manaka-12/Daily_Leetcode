class UnionFind:
    def __init__(self, size: int):
        self.root = [i for i in range(size)]
        self.rank = [1 for _ in range(size)]
    
    def find(self, x: int) -> int:
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]

    def union(self, x: int, y: int) -> None:
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            if self.rank[root_x] > self.rank[root_y]:
                self.root[root_y] = root_x
            elif self.rank[root_x] < self.rank[root_y]:
                self.root[root_x] = root_y
            else:
                self.root[root_y] = root_x
                self.rank[root_x] += 1

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)         
        uf = UnionFind(n)   
        
        for x, y in pairs:
            uf.union(x, y)
        
        group = defaultdict(list)
        for i in range(n):
            root = uf.find(i)
            group[root].append(s[i])
            
        for i in group:
            group[i].sort(reverse=True)
                 
        ans = []
        for i in range(n):
            ans.append(group[uf.find(i)].pop())        
        return ''.join(ans) 