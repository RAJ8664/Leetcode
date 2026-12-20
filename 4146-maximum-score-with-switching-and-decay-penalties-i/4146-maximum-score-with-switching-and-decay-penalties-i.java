class Solution {
    private long solve(int currIdx, int prevState, long[][][] dp, boolean[][][] vis, int[][] events, int[][] cost, int[] decay, int k) {
        if (currIdx >= events.length)
            return 0L;

        if (vis[currIdx][prevState + 1][k])
            return dp[currIdx][prevState + 1][k];

        long res;
        if (prevState == -1) {
            long op1 = events[currIdx][0] + solve(currIdx + 1, 0, dp, vis, events, cost, decay, 1);
            long op2 = events[currIdx][1] + solve(currIdx + 1, 1, dp, vis, events, cost, decay, 1);
            long op3 = events[currIdx][2] + solve(currIdx + 1, 2, dp, vis, events, cost, decay, 1);
            res = Math.max(op1, Math.max(op2, op3));
        } else if (prevState == 0) {
            long op1 = (events[currIdx][0] - (long) decay[0] * k)
                       + solve(currIdx + 1, 0, dp, vis, events, cost, decay, k + 1);
            long op2 = (events[currIdx][1] - (long) cost[prevState][1])
                       + solve(currIdx + 1, 1, dp, vis, events, cost, decay, 1);
            long op3 = (events[currIdx][2] - (long) cost[prevState][2])
                       + solve(currIdx + 1, 2, dp, vis, events, cost, decay, 1);
            res = Math.max(op1, Math.max(op2, op3));
        } else if (prevState == 1) {
            long op1 = (events[currIdx][0] - (long) cost[prevState][0])
                       + solve(currIdx + 1, 0, dp, vis, events, cost, decay, 1);
            long op2 = (events[currIdx][1] - (long) decay[1] * k)
                       + solve(currIdx + 1, 1, dp, vis, events, cost, decay, k + 1);
            long op3 = (events[currIdx][2] - (long) cost[prevState][2])
                       + solve(currIdx + 1, 2, dp, vis, events, cost, decay, 1);
            res = Math.max(op1, Math.max(op2, op3));
        } else if (prevState == 2) {
            long op1 = (events[currIdx][0] - (long) cost[prevState][0])
                       + solve(currIdx + 1, 0, dp, vis, events, cost, decay, 1);
            long op2 = (events[currIdx][1] - (long) cost[prevState][1])
                       + solve(currIdx + 1, 1, dp, vis, events, cost, decay, 1);
            long op3 = (events[currIdx][2] - (long) decay[2] * k)
                       + solve(currIdx + 1, 2, dp, vis, events, cost, decay, k + 1);
            res = Math.max(op1, Math.max(op2, op3));
        } else
            return 0L;

        vis[currIdx][prevState + 1][k] = true;
        dp[currIdx][prevState + 1][k] = res;
        return res;
    }

    public long maxScore(int[][] events, int[][] transitionCost, int[] decay) {
        int n = events.length;

        long[][][] dp = new long[n + 1][4][n + 1];
        boolean[][][] vis = new boolean[n + 1][4][n + 1];

        return solve(0, -1, dp, vis, events, transitionCost, decay, 1);
    }
}
