class Solution:
    def rob(self, nums: List[int]) -> int:
        rob, holder = 0, 0

        for n in nums:
            tmp = max(rob + n, holder)
            rob = holder
            holder = tmp

        return holder