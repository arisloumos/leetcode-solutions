class Solution(object):
    def maxOperations(self, nums, k):
        seen = {}
        c = 0
        for num in nums:
            needed = k - num
            if needed in seen and seen[needed] > 0:
                c += 1
                seen[needed] -= 1
            else:
                if num in seen:
                    seen[num] += 1
                else:
                    seen[num] = 1
        return c