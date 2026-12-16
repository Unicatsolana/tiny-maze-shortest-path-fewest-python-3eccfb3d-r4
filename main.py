import os
import re

for name in os.listdir("/input"):
    output = open("/output/" + name[:-2] + "out", "w")
    text = open("/input/" + name).read()
    for maze in re.split(r"\d+", text)[3::2]:
        width = maze.find("\n", 1)
        maze += "#" * width
        start = maze.find("S")
        end = maze.find("E")
        steps = (1, -1, width, -width)
        frontier = {end}
        previous = frontier
        distance = 0
        while frontier and start not in frontier:
            frontier, previous = {
                cell + step
                for cell in frontier
                for step in steps
                if maze[cell + step] > "#"
            } - previous, frontier
            distance += 1
        print(distance if frontier else -1, file=output)
    output.close()
