from collections import deque

def solution(progresses, speeds):
    answer = []
    q = deque()
    
    for p, s in zip(progresses, speeds):
        q.append([p, s])
    
    while q:
        num = 0
        for task in q:
            task[0] += task[1]
            
        while q and q[0][0] >= 100:
            q.popleft()
            num += 1
            
        if num > 0:
            answer.append(num)
    
    return answer