class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        l = 0  # l, r ----> window construct
        seen = set()
        maxi = 0
        for r in range(n):  # n times
            if s[r] not in seen:
                seen.add(s[r])
            else:
                while s[l] != s[r]:  # l -----> r-1 ntimes
                    seen.remove(s[l])
                    l += 1
                l += 1
            curr_len = r - l + 1
            maxi = max(maxi, curr_len)

        return maxi


'''

time complexity ---> O(n^3) ----> O(n^2)

50,000

O(n)

Sliding window

window ---> left and right

a b c a b c b b
a b c d e f g a
b a d c f
0 1 2 3 4

r-l+1 = 4+1 = 5
ans = 3
a len = 1
a b len = 2
a b c len = 3
a b c a
b c a len = 3
c a b len = 3
c a b c invalid
a b c len = 3

there is no need to generate all substrings ---> we need to focus only on valid substrings 

who focus on this valid substring....?
    sliding "window"

template :
  right expand
  while invalid
    left += 1
  ---- state reach-----
  current length = r-l+1
  maxi = max(maxi, curr_length)
return maxi

--- s[r]
'''