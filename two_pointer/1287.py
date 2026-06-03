class Solution:
    def findSpecialInteger(self, nums: List[int]) -> int:
        n = len(nums)
        target = int(n * 0.25 + 1)
        i = 0
        while i < n:
            start = nums[i]  # nums[i] --> current number
            k = i + 1
            for j in range(i + 1, n):  # right side of start
                if nums[j] != start:
                    break
                k += 1
            freq = (k - i)
            if freq >= target:
                return start
            i = j

            '''
            1 1 2 2 2
            while nums[i] != start:
                i += 1
            '''
        return -1


'''
arr ---> array

len = n

more than 25% ---> (n * 0.25) + 1 


2.5 ----> 2+1

10 * 0.25 = 2.5 --> >= 3


[1, 2, 2, 6, 6, 6, 6, 7, 10]


1 2 2  6
0 1 2  3

1 - 3 = 2


num .............. num != x ---> x

1  2  3   4   5(different)

frequency of num = 5-1 = 4

1 1 1 1 1 1

1 1 2 2 2 2 




n = 9
target = 3
1 --> 1
2 --> 0
6 --> 4
7 --> 4
10 -->0

'''