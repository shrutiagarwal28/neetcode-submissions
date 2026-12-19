class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_dict = collections.defaultdict(int)

        for letter in s:
            letter_dict[letter] += 1
        
        for letter in t:
            letter_dict[letter] -= 1
            if letter_dict[letter] < 0:
                return False

        for val in letter_dict.values():
            if val != 0:
                return False
        
        return True

        # T.C. : O(n)