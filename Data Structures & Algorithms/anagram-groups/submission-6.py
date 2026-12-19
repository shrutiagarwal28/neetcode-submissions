class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        string_dict = defaultdict(list)
        op = []

        for word in strs:
            key = [0] * 26
            for char in word:
                key[ord(char) - ord('a')] += 1
            string_dict[tuple(key)].append(word)

        for key, val in string_dict.items():
            op.append(val)

        return op