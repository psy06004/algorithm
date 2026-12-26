from collections import deque

def solution(progresses, speeds):
    q = deque()
    answer = []
    
    for x in progresses:
        q.append(x)
    
    day = 0
    for x in speeds:
        task = (100 - q[0] + x - 1) // x
        if task > day:
            answer.append(1)
            day = task
        else:
            answer[-1] += 1
        q.popleft()
    
    return answer