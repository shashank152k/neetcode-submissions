class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s))
            encoded_str += s
            encoded_str += "*"
        return encoded_str

    def decode(self, s: str) -> List[str]:
        print(s)
        strs = []
        i = 0
        n = len(s)
        while True:
            print(i, n)
            if n <= i:
                return strs
            l = int(s[i])
            st = ""
            for ch in s[i+1:i+l+1]:
                st += ch
            i += l + 2
            strs.append(st)
            
