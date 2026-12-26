class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sort
        # check i+1 is n+1 from i
        # if i = i+1, ignore
        # have highest sequence tracked
        if nums == []:
            return 0
        new = sorted(nums)
        longest = 1
        curr = 1
        for i in range(len(new)):
            if new[i] == new[i-1] + 1:
                curr += 1
            elif new[i] == new[i-1]:
                pass
            else:
                curr = 1
            if curr > longest:
                longest = curr
        return longest
