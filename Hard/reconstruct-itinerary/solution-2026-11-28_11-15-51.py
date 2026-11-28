class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        
        # adj list. 
        tickets.sort(reverse = True)
        adjList = defaultdict(list)
        for src, dst in tickets:
            adjList[src].append(dst)
        
        res = []
        def dfs(src):
            if not adjList[src]:
                res.append(src)
                return 
            while adjList[src]:
                node = adjList[src].pop()
                dfs(node)
            res.append(src)

        dfs("JFK")
        return res[::-1]