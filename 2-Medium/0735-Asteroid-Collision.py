class Solution(object):
    def asteroidCollision(self, asteroids):
        stack = []
        for i in range(len(asteroids)):
            if not stack:
                stack.append(asteroids[i])
            elif asteroids[i] < 0 and stack[-1] > 0:
                alive = True
                while stack and alive and asteroids[i] < 0 and stack[-1] > 0:
                    if abs(asteroids[i]) > abs(stack[-1]):
                        stack.pop()
                    elif abs(asteroids[i]) == abs(stack[-1]):
                        stack.pop()
                        alive = False
                    else:
                        alive = False
                if alive:
                    stack.append(asteroids[i])
            else:
                stack.append(asteroids[i])  
        return stack