class Solution(object):
    def plusOne(self, digits):
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] == 9:
                digits[i] = 0
            else:
                digits[i] += 1
                return digits
        return [1] + digits  # all were 9s

sol = Solution()
print(sol.plusOne([9,9,9,9]))  # [1,0,0,0,0]   