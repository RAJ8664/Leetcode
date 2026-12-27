class Solution {
    public long findPermutationDifference(String s, String t) {
        int[] head = new int[65536];      
        int[] next = new int[t.length()]; 
        Arrays.fill(head, -1);

        for (int i = t.length() - 1; i >= 0; i--) {
            char c = t.charAt(i);
            next[i] = head[c];
            head[c] = i;
        }

        long res = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            int j = head[c];
            res += Math.abs(i - j);
            head[c] = next[j];           
        }
        return res;
    }
}