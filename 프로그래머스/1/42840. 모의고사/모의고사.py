def solution(answers):
    ans1 = [1, 2, 3, 4, 5]
    ans2 = [2, 1, 2, 3, 2, 4, 2, 5]
    ans3 = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    score = [0, 0, 0]
    for i, s in enumerate(answers):
        if s == ans1[i%5]:
            score[0] = score[0] + 1
        if s == ans2[i%8]:
            score[1] = score[1] + 1
        if s == ans3[i%10]:
            score[2] = score[2] + 1
    best = max(score)
    answer = [i+1 for i, s in enumerate(score) if s == best]
    return answer