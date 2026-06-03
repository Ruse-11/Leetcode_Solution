class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = []
        j = 0
        while j < n:
            if nums[j] >= 0:
                break
            j += 1

        i = j - 1
        while i >= 0 and j < n:
            if -nums[i] <= nums[j]:
                ans.append(nums[i] ** 2)
                i -= 1
            else:
                ans.append(nums[j] ** 2)
                j += 1
        while i >= 0:
            ans.append(nums[i] ** 2)
            i -= 1
        while j < n:
            ans.append(nums[j] ** 2)
            j += 1
        return ans


'''
time complexity ---- O(nlogn)

O(n).....?

-5 -4 -3 -2 -1 0 1 2 3 4 5 
0 1 -1 2 -2 3 -3 4 -4 5 -5
------------------------------
-10       -x   0   y         10

 -5 -1  1 

1 2 3 4 5 6

1 4 9 16 25 36

-6 -5 -4 -3 -2 -1
36 25  16 9 4 1


x < x+1

x^2 < (x+1)^2

-4, -1, 0, 3, 10

0 3 10
0 9  100

-4 -1
16  1
1 16


when positive and negative combined ----> they merge alternatively 

any pattern in merging....?

-x   0   y
-10     9
9, 10
x > y
y, x


-5 -4 -2 0 1 10

0 1 2 4 5 ------remaining positive----- 10

left greatest negative ----- i
right minimum positive ----- j

-4 -3 -2 0 10 11 12
0
-12 -11 -10 0 2 3 4
'''