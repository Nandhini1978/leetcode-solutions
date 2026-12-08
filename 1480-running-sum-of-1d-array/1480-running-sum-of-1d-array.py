class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res=[]
        ans=0
        for i in nums:
            ans=ans+i
            res.append(ans)
        return res