class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = collections.deque([])
        L, C = len(grid), len(grid[0]) 
        counter_fresh = 0
        for l in range(L):
            for c in range(C):
                if grid[l][c] == 2:
                    q.append([l,c])
                if grid[l][c] == 1:
                    counter_fresh += 1  

        time = 0
        directions = [(0,-1),(0,1),(-1,0),(1,0)]
        while q:
            lenq = len(q)
            contaminated = False
            for i in range(lenq):
                l,c = q.popleft()
                for li,ci in directions:
                    new_l =  l+li
                    new_c =  c+ci
                    
                    
                    if 0 <= new_l < L and 0 <= new_c < C:
                        if grid[new_l][new_c] == 1:
                            q.append([new_l, new_c])
                            grid[new_l][new_c] = 2
                            counter_fresh-=1
                            contaminated = True
            if contaminated == True: 
                time+=1
            
        return time if counter_fresh == 0 else -1

        




        