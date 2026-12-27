class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = []
        for s in strs:
            ans.append(f"{len(s)}#{s}")
        return "".join(ans)

    def decode(self, s: str) -> List[str]:
        ans = []
        n = len(s)
        i = 0
        length_str = ""
        while i < n:
            if s[i] != "#":
                length_str += s[i]
            else:
                length = int(length_str)
                ans.append(s[i + 1: i + 1 + length])
                i += length
                length_str = ""
            i += 1
        return ans
