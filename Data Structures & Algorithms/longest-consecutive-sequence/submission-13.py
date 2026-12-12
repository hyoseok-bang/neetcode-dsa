class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # # Brute Force Solution
        # num_set = set(nums)  # O(n)
        # max_length = 0
        # for num in nums:  # O(n)
        #     length = 0
        #     curr_num = num
        #     while curr_num in num_set:  # O(n)
        #         length += 1
        #         curr_num += 1
        #     max_length = max(max_length, length)
        # return max_length

        # # Sorting
        # if not nums:
        #     return 0
        # nums.sort()  # O(nlogn)
        # length = 1
        # max_length = 1
        # for i in range(1, len(nums)):  # O(n)
        #     # skip duplicate numbers
        #     if nums[i] == nums[i-1]:
        #         continue
        #     # rest parameters if sequence ends
        #     if nums[i] > nums[i-1] + 1:
        #         length = 1
        #     # count length if not
        #     else:
        #         length += 1
        #         max_length = max(max_length, length)
        # return max_length

        # Hash Set
        if not nums:
            return 0
        num_set = set(nums)  # O(n)
        max_length = 0
        length = 0
        for num in num_set:  # O(n)
            if num - 1 in num_set:
                continue
            # if num is a new starting number, start counting
            # length += 1  # doesn't need since the while loop count num itself as well
            while num + length in num_set:  # O(n)
                length += 1            
            max_length = max(max_length, length)
            length = 1
        return max_length

