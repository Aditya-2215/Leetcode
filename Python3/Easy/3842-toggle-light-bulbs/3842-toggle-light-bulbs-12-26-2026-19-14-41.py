class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq=Counter(bulbs)
        return [x for x in range(1,101) if freq[x]%2==1]