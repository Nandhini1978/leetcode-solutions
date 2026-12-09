class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        total=sum(nums[:k])
        max_sum=total
        for i in range(k,len(nums)):
            total+=nums[i]
            total-=nums[i-k]
            max_sum =max(total,max_sum)
        return max_sum/float(k)

