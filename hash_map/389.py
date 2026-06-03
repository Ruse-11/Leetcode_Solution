class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        d = {}
        for char in s:
            if char not in d:
                d[char] = 0
            d[char] += 1

        for char in t:
            if char not in d or d[char] == 0:
                return char
            else:
                d[char] -= 1


'''
lookup --- O(1)
key ---> character in s
value ---> how many times element appeared
a:2 b:1 c:1 d:1

s = "abcda"   m
t = "abcda -c-"  n
O(n*1) ---> O(n^2) ---> O(n)


s = "aa"
t = "aaa"


'''