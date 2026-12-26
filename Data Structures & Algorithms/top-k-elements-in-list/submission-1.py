class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
            
        new = sorted(count, key=lambda name: count[name], reverse=True)
        output = []
        for i in range(0, k):
            output.append(new[i])
        return output
        