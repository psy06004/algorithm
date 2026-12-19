def solution(array, commands):
    answer = []
    for i, j, k in commands:
        newArr = sorted(array[i-1:j])
        answer.append(newArr[k-1])
    return answer