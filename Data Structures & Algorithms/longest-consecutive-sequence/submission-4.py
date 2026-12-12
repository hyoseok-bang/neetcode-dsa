class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # # Brute Force Solution
        # num_set = set(nums)
        # max_length = 0
        # for num in nums:  # O(n)
        #     length = 0
        #     curr_num = num
        #     while curr_num in num_set:  # O(n)
        #         length += 1
        #         curr_num += 1
        #     max_length = max(max_length, length)
        # return max_length

        # Sorting
        if not nums:
            return 0
        nums.sort()
        length = 1
        max_length = 1
        for i in range(1, len(nums)):
            # skip duplicate numbers
            if nums[i] == nums[i-1]:
                continue
            # rest parameters if sequence ends
            if nums[i] > nums[i-1] + 1:
                length = 1
            else:
                length += 1
                max_length = max(max_length, length)
        return max_length
