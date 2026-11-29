class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        
        adj = defaultdict(list)
        tickets.sort(reverse=True)
        for src, dst in tickets:
            adj[src].append(dst)
        
        res = []

        def dfs(src):
            if not adj[src]:
                res.append(src)
                return
            while adj[src]:
                node = adj[src].pop()
                dfs(node)
            res.append(src)
            return
        
        dfs("JFK")
        return res[::-1]