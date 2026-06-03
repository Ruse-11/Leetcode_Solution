class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s == "":
            return True
        index = 0
        for char in t:
            if char == s[index]:
                index += 1
                if index == len(s):
                    return True
        return False


'''

subarray   vs   subsequence 

s = "abc"
t = "abdtc"


a b d f g h   6 characters

afg
a
""
g h

abd
abf

s = "abc", t = "ahbgdc"

e z x a a a h b a g d c

a a a b a c  ""

1st character found
move to 2nd character 
2nd character found
move to 3rd character
3rd character found
move to 4th character

left most character ---> first occurance 

a b

a a a a a a a h h o e b

'''