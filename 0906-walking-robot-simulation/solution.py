class Solution:
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d, x, y = 0, 0, 0
        obstacles = set(map(tuple, obstacles))
        max_dist = 0

        for command in commands:
            if command == -1:
                d = (d + 1) % 4
            elif command == -2:
                d = (d - 1) % 4
            else:
                dx, dy = dirs[d]

                for _ in range(command):
                    new_x, new_y = x + dx, y + dy
                
                    if (new_x, new_y) in obstacles:
                        break
                    
                    x, y = new_x, new_y
                    max_dist = max(max_dist, x**2 + y**2)
        
        return max_dist
