def solution(progresses, speeds):
    answer = []
    release_day = 0
    
    for p, s in zip(progresses, speeds):
        task = (100 - p + s - 1) // s
        if task > release_day:
            answer.append(1)
            release_day = task
        else:
            answer[-1] += 1
    
    return answer