class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        gid = m
        for i in range(n):
            if group[i] == -1:
                group[i] = gid
                gid += 1
        G = gid

        itemAdj = [[] for _ in range(n)]
        groupAdj = [[] for _ in range(G)]
        for cur in range(n):
            curG = group[cur]
            for pre in beforeItems[cur]:
                itemAdj[pre].append(cur)
                preG = group[pre]
                if preG != curG:
                    groupAdj[preG].append(curG)

        def topoDFS(adj: list[list[int]], N: int) -> list[int]:
            UNVISITED, VISITING, DONE = 0, 1, 2
            state = [UNVISITED] * N
            order = []
            for s in range(N):
                if state[s] != UNVISITED:
                    continue
                st = [[s, 0]]
                while st:
                    v = st[-1][0]
                    idx = st[-1][1]
                    if state[v] == UNVISITED:
                        state[v] = VISITING
                    if idx < len(adj[v]):
                        nb = adj[v][idx]
                        st[-1][1] += 1
                        if state[nb] == UNVISITED:
                            st.append([nb, 0])
                        elif state[nb] == VISITING:
                            return []
                    else:
                        state[v] = DONE
                        order.append(v)
                        st.pop()
            order.reverse()
            return order

        groupOrder = topoDFS(groupAdj, G)
        if not groupOrder:
            return []
        itemOrder = topoDFS(itemAdj, n)
        if not itemOrder:
            return []

        itemsInGroup = [[] for _ in range(G)]
        for it in itemOrder:
            itemsInGroup[group[it]].append(it)

        ans = []
        for g in groupOrder:
            ans.extend(itemsInGroup[g])
        return ans