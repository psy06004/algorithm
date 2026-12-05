import java.util.*;

class Solution {
    public int[] solution(int[] numbers) {
        Deque<Integer> stack = new ArrayDeque<>();
        int[] answer = new int[numbers.length];
        Arrays.fill(answer, -1);
        int idx = 0;
        
        for(int a : numbers) {
            
            while(!stack.isEmpty() && numbers[stack.peek()] < a) {
                answer[stack.pop()] = a;
            }
            
            stack.push(idx);
            idx++;
        }
        return answer;
    }
}