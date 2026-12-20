class Solution {
    private static final int MOD = 1_000_000_007;

    private int solve(int[] nums, int curr, int prev, int[][] dp) {
        if (curr >= nums.length) {
            return 1;
        }

        if (dp[curr][prev] != -1) {
            return dp[curr][prev];
        }

        int res = 0;
        for (int i = Math.max(1, prev - 1); i <= Math.min(nums[curr], prev + 1); i++) {
            res = (res + solve(nums, curr + 1, i, dp)) % MOD;
        }

        dp[curr][prev] = res;
        return res;
    }

    public int countGoodArrays(int[] nums) {
        int n = nums.length;
        int[][] dp = new int[n + 1][101];
        for (int[] row : dp) {
            Arrays.fill(row, -1);
        }

        int res = 0;
        for (int i = 1; i <= nums[0]; i++) {
            res = (res + solve(nums, 1, i, dp)) % MOD;
        }

        return res;
    }
}
