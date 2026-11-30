class Solution(object):
    def uniqueOccurrences(self, arr):
        nums = set(arr)
        count = {}
        for num in nums:
            if arr.count(num) not in count.values():
                count[num] = arr.count(num)
            else:
                return False
        return True