class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        frequency = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = count.get(num,0) + 1
        
        for n,i in count.items():
            frequency[i].append(n)

        res = []
        for i in range(len(frequency), 0, -1):
            if len(res) < k:
                res = res + (frequency[i-1])

        return res
