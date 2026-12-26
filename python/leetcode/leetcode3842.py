# https://leetcode.com/problems/toggle-light-bulbs

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        onBulbs = set()
        
        for bulb in bulbs:
            if bulb in onBulbs:
                onBulbs.remove(bulb)
            else:
                onBulbs.add(bulb)
        
        return sorted(onBulbs)
