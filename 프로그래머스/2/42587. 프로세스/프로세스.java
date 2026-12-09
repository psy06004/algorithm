import java.util.*;

class Solution {
    public int solution(int[] priorities, int location) {
        Queue<int[]> q = new ArrayDeque<>();
        Queue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());
        
        for(int i = 0; i < priorities.length; i++) {
            q.add(new int[]{priorities[i], i});
            pq.add(priorities[i]);
        }
        
        int answer = 0;
        while(true) {
            int[] curr = q.poll();
            if(curr[0] == pq.peek()) {
                pq.poll();
                answer++;
                if(curr[1] == location) break;
            }else {
                q.add(curr);
            } 
        }
        return answer;
    }
}