def solution(participant, completion):
    cnt = {}
    for x in participant:
        cnt[x] = cnt.get(x, 0) + 1
    for x in completion:
        cnt[x] = cnt[x] - 1
    for name, i in cnt.items():
        if cnt[name] > 0:
            return name