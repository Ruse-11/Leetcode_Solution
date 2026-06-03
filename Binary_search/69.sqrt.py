class Solution(object):
    def mySqrt(self, x):
        l, r = 0, x
        while l <= r:
            mid = (l+r) // 2
            if mid*mid == x:
                return mid
            elif mid*mid < x:
                l = mid + 1
            else:
                r = mid - 1
        return r # for decimal square root
    '''
    understanding for decimal, given 8
    0 1 2 3 4 5 6 7 8 
    l = 0 r = 8 mid = 4
    4*4 = 16 > 8
    l = 0 r = 3 mid = 1
    1*1 = 1 < 8
    l = 2 r= 3 mid = 2
    2*2 = 4 < 8
    l = 3 r = 3 mid = 3
    3*3 = 9 > 8
    l = 3 r = 2
    since l > r loop terminates..... look at r = 2, hence answer is rounded to 2
    '''
'''

4 -> 2 

16 -> 4

36 -> 6

64 -> 8

196 -> 14


64  70  81

8 <  x  <  9

64 -> 8

(x)^1/2 = ans

x = ans^2

8*8 -> 64

x*x ---> sqr of x

sqrt(75)

1*1 = 1
2*2 = 4
3*3 = 9
4*4 = 16
5*5 = 25
6*6 = 36
7*7 = 49
8*8 = 64
--------( 8 < x < 9)
9*9 = 81 ( > 75)

10*10 = 100
11 *11 = 121



O(sqrt(n))

binary search --> O(logn)

ans = 8

1 2 3 4 5 6 7 8 9 10

1 4 9 16 25 36 49 64 81 100

        5*5 = 25
            = 49
        6 7 8 9 10
            64

l, r = 0, n-1
int target
nums
while l <= r:
    mid = (l+r) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        r = mid - 1
    else:
        l = mid + 1

core principle --> answer may be at left or right

'''
