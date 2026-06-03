class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False
        freq_ransom = [0] * 26
        freq_magazine = [0] * 26
        for i in range(len(magazine)):
            freq_magazine[ord(magazine[i]) - 97] += 1
            if i < len(ransomNote):
                freq_ransom[ord(ransomNote[i]) - 97] += 1
        for i in range(26):
            if freq_ransom[i] > freq_magazine[i]:
                return False
        return True
