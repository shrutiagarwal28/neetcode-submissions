class Solution:

    def encode(self, strs: List[str]) -> str:
        op = []
        for word in strs:
            op.append(str(len(word)))
            op.append("#")
            for char in word:
                op.append(char)
        
        # print("".join(op))
        return "".join(op)

    def decode(self, s: str) -> List[str]:
        op = []
        i = 0
        
        while i < len(s):
            word_len = ""
            while s[i] != "#":
                word_len = word_len + s[i]
                i += 1
            word_len = int(word_len)
            i += 1
            word = s[i:i+word_len]
            # print(word)
            op.append(word)
            i += word_len
        return op




