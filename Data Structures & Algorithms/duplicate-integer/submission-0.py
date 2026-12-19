class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_dict = {}
        for i in nums:
            if i in seen_dict:
                seen_dict[i] += 1
                return True
            else:
                seen_dict[i] = 1
        return False
