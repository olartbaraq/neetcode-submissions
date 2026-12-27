# class Solution:
#     def trap(self, height: List[int]) -> int:
#         waterCap = 0

#         for i in range(len(height)):
#             if i == 0:
#                 maxL = height[0]
#             elif i == len(height) - 1:
#                 maxR = height[len(height) - 1]
#             else:
#                 maxL = max(height[:i])
#                 maxR = max(height[i+1:])
#                 water = (min(maxL, maxR)) - height[i]
#                 if water <= 0:
#                     water = 0
#                 waterCap += water
#         return waterCap


class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        l, r = 0, len(height) - 1
        maxL, maxR = height[l], height[r]
        waterCap = 0
        while l < r:
            if maxL < maxR:
                l += 1
                maxL = max(maxL, height[l])
                waterCap += maxL - height[l]
            else:
                r -= 1
                maxR = max(maxR, height[r])
                waterCap += maxR - height[r]
        return waterCap