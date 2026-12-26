class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        from collections import Counter
        f = Counter(bulbs)
        l=[]
        for i in f.keys():
            if f[i]%2!=0:
                l.append(i)
        l.sort()
        return l

        
        