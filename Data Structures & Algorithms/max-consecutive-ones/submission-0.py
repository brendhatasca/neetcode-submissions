class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr = 0
        highest = 0

        for num in nums:
            if num == 1:
                curr += 1
                print('curr', curr)
                if (curr > highest):
                    highest = curr
                    print(highest)
            else:
                curr = 0

        return highest