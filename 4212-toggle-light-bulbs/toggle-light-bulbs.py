class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hasX=0
        for b in bulbs:
            hasX^=1<<b
        j, mask=0, hasX
        while mask:
            i=(mask & -mask).bit_length()-1
            bulbs[j]=i
            mask&=(mask-1)
            j+=1
        return bulbs[:j]