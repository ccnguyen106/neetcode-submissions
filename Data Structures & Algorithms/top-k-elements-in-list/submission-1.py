class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # dict to keep track of frequency
        # index sorted dictionary?

        #dict to count indexes
        #count index
        counter = {}

        for index, num in enumerate(nums):
            if num not in counter:
                counter[num] = [index]
            else:
                counter[num].append(index)
        
        counter = sorted(counter.items(), key = lambda x: len(x[1]), reverse = True)

        # return counter[:k]
        return [k for k,v in counter[:k]]