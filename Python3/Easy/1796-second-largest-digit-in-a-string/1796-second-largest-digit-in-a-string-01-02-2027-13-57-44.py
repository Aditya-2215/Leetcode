class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted({int(ch) for ch in s if ch.isdigit()})
        return digits[-2] if len(digits) >= 2 else -1