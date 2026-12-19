from collections import Counter

def solution(participant, completion):
    d = Counter(participant) - Counter(completion)
    for name in d:
        return name