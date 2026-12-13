class Solution:
    def trap(self, height: List[int]) -> int:
        # determine l and r first, and then measure the amount of water using loop
        # how to determine left and right pointer?
        # initialize l = 0, r = l + 2
        # 


        # # Brute Force
        # # - For each index i, iterate the index to find greate l and r
        # # - Time complexity: O(n^2)
        # # - Space complexity: O(1)
        # water_amt = 0
        # for i in range(1, len(height) - 1):
        #     l_max_height = 0
        #     r_max_height = 0
        #     for j in range(i):
        #         l_max_height = max(l_max_height, height[j])
        #     for k in range(i+1, len(height)):
        #         r_max_height = max(r_max_height, height[k])
        #     amt_i = min(l_max_height, r_max_height) - height[i]
        #     if amt_i > 0:
        #         water_amt += amt_i
        # return water_amt

        # Prefix & Suffix Maximum
        prefix_max_height = [0] * len(height)
        suffix_max_height = [0] * len(height)
        water_amt = 0
        for i in range(len(height)):
            if i == 0 or i == len(height) - 1:
                prefix_max_height[i] = height[i]
                continue
            prefix_max_height[i] = max(height[i], prefix_max_height[i-1])
        for i in reversed(range(len(height))):
            # print(i, height[i])
            if i == 0 or i == len(height) - 1:
                suffix_max_height[i] = height[i]
                continue
            suffix_max_height[i] = max(height[i], suffix_max_height[i+1])
        for i in range(1, len(height)):
            # print(i, ":", prefix_max_height[i], height[i], suffix_max_height[i])
            water_i = min(prefix_max_height[i], suffix_max_height[i]) - height[i]
            if water_i > 0:
                water_amt += water_i
        return water_amt
        
