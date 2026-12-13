class Solution:
    def replaceDigits(self, s: str) -> str:
        alphabet='abcdefghijklmnopqrstuvwxyz'
        char_to_idx={ch: idx for idx ,ch in enumerate(alphabet)}
        idx_to_char={idx: ch for idx ,ch in enumerate(alphabet)}
        chars=list(s)
        for i in range(1,len(chars),2):
            shift_amount=int(chars[i])
            base_pos=char_to_idx[chars[i-1]]
            chars[i]=idx_to_char[base_pos+shift_amount]
        return "".join(chars)
