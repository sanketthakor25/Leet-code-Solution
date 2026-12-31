# class Solution(object):
#     def addDigits(self, num):
#         total = 0
#         for char in str(abs(num)):
#             total += int(char)
#         num = total
#         return total   
# num = 11
# sol = Solution()
# total = sol.addDigits(num)
# print("add:\t",total)       
        
class Solution(object):
    def addDigits(self, num):
        num = abs(num)
        while num >= 10:
            total = 0
            for char in str(num):
                total += int(char)
            num = total
        return num

num = 38
sol = Solution()
result = sol.addDigits(num)
print("add:\t", result)  # add:	 2