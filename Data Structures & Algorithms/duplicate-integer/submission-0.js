class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let visited = [];
        for(let i=0; i<nums.length; i++) {
            if(!visited.includes(nums[i])) {
                visited.push(nums[i]);
            }
        }
        if(visited.length == nums.length) {
            return false
        } else {
            return true
        };
    }
}
