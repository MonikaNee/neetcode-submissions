class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res = []
        hm = {}

        for n in nums:
            hm[n] = 1 + hm.get(n, 0)
        maxlen = len(nums)/3
        for n, frq in hm.items():
            if frq > maxlen:
                res.append(n)
        return res