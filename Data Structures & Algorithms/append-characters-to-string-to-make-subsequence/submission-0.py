from collections import deque



class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
       queue = deque(t)
       for char in s:
            if len(queue) == 0:
                return 0
            if char == queue[0]:
                queue.popleft()
            
       return len(queue)