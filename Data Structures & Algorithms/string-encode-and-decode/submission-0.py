class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = []
        for s in strs:
            ans.append(str(len(s)))
            ans.append("#")
            ans.append(s)
        return "".join(ans)

    def decode(self, s: str) -> List[str]:
        ans = []
        n = len(s)
        i = 0
        length = ""

        while i < n:
            if s[i] != '#':
                length = length + s[i]
                print(length)
            else:
                print(s[i + 1:i+1+int(length)])
                ans.append(s[i + 1:i + 1 + int(length)])
                i = i + int(length)
                length = ""
            i = i + 1
        return ans
