class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        ans = 0

        pos_speed = []

        for i in range(len(position)):
            pos_speed.append([position[i], speed[i]])

        pos_speed.sort(reverse=True)

        stack = []
        #print(pos_speed)
        for i in range(len(pos_speed)):
            dist = target - pos_speed[i][0]
            time = dist / pos_speed[i][1]

            if stack and stack[-1] >= time:
                continue
            else:
                stack.append(time)

        ans = len(stack)
        return ans