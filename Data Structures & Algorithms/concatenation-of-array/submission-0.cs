public class Solution {
    public int[] GetConcatenation(int[] nums) {
        int len = nums.Length;
        int[] ans = new int[2 * len];
        int i = 0;

        while (i < len) {
            ans[i] = nums[i];
            ans[i+len] = nums[i];
            i++;
        }
        return ans;
    }
}