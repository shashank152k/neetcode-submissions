class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = "".join(f"{len(s)}*{s}" for s in strs)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        n = len(s)
        while i < n:
            j = i
            while s[j] != '*':
                j += 1
            l = int(s[i:j])
            strs.append(s[j+1:j+l+1])
            i = j + l + 1
        return strs
            
