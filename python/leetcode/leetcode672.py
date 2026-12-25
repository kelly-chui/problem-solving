# https://leetcode.com/problems/bulb-switcher-ii

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        stateSet = set()

        for button1 in range(2):
            for button2 in range(2):
                for button3 in range(2):
                    for button4 in range(2):
                        pressedCount = button1 + button2 + button3 + button4
                        if pressedCount > presses:
                            continue
                        if presses % 2 != pressedCount % 2:
                            continue
                        bulb1 = (button1 + button3 + button4) % 2
                        bulb2 = (button1 + button2) % 2
                        bulb3 = (button1 + button3) % 2
                        bulb4 = (button1 + button2 + button4) % 2
                        bulb5 = (button1 + button3) % 2
                        bulb6 = (button1 + button2) % 2
                        state = (bulb1, bulb2, bulb3, bulb4, bulb5, bulb6)
                        stateSet.add(state[:n])
        
        return len(stateSet)
                        
#     1 2 3 4 5 6
# 1   o o o o o o
# 2   x o x o x o
# 3   o x o x o x
# 4   o x x o x x
