class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        output = []
        prefix = [0] * n
        suffix = [0] * n

        # prefix -1
        for i in range(n): #0,1,2,3
            if i == 0:
                prefix[i] = 1
            else:
                prefix[i] = prefix[i-1] * nums[i-1]
        
        #suffix backwards
        for j in range(n-1, -1, -1):
            if j == n-1:
                suffix[j] = 1
            else:
                suffix[j] = suffix[j+1] * nums[j+1]
        
        return [a * b for a, b in zip(suffix, prefix)]
