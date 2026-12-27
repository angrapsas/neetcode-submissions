class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
  #      seen = {}

  #      for i, n in enumerate(nums):
  #          goal = target - n
  #          if goal in seen:
  #              return [seen[n], i]
  #          seen[n] = i

        output = []
        sort = sorted(nums)
        for i in range(len(sort)):
            if i > 0 and sort[i] == sort[i-1]:
                continue
            f = i + 1
            b = len(sort) -1
            first = sort[i]
            goal = 0 - first
            while f < b:
                if sort[f] + sort[b] < goal:
                    f += 1
                elif sort[f] + sort[b] > goal:
                    b -= 1
                else:
                    output.append([first, sort[f], sort[b]])
                    f += 1
                    b -= 1
                    while f < b and sort[f] == sort[f-1]:
                        f += 1
                
              
        return output

                
