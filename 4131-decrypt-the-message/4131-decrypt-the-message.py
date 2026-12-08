class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split(" ")

        res = ""
        for i in range(len(tokens)):
            curr_token = tokens[i]

            # First find the number of position we need to go backward
            idx = -1
            for j in range(len(curr_token)):
                if curr_token[j] == '#':
                    idx = j
                    break

            pos = int(curr_token[idx + 1 : len(curr_token)])
            value = curr_token[0 : idx]

            curr_decrypted = ""
            for ch in value:
                base = ord('a')
                shifted_pos = (ord(ch) - base - pos) % 26
                curr_decrypted += chr(base + shifted_pos)                

            if i == len(tokens) - 1: res += curr_decrypted
            else: res += curr_decrypted + " "

        return res
        