class Solution:
    def minimumRecolors(self, s: str, k: int) -> int:
        n = len(s)
        w = 0
        for i in range(k):  # 0 - k-1
            if s[i] == 'W':
                w += 1
        mini = w
        for i in range(1, n - k + 1):
            j = i + k - 1
            if s[i - 1] == 'W':
                w -= 1
            if s[j] == 'W':
                w += 1
            mini = min(mini, w)
        return mini


'''
time complexity ----> n*k ------> REDUCES TO ---> O(N)
k = 3
        B
W W W B W B B 
B B B B B B B
0           6 n =7

K = 3

W W W B W 

LEFT MOST CHARACTER EXIT -------- RIGHT CHARACTER INSIDE
W = 2-1 = 1+1 = 2


all valid substring -----> length k------> how many black and white 

making all substring to black ---> storing no of operation ----> pick minimum

mini = n+1


for i in range(n-k+1):
    w = 0
    for j in range(i, i+k):
        if s[j] == 'W':
            w += 1
    curr = w 2
    mini = min(mini, curr)
return mini


FIXED SIZE SLIDING WINDOW

'''