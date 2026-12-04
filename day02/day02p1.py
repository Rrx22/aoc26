

waypoints = "roygbvroygbvroygbvroygbv"
program = open("./day02.txt").read()

# program = "obbvb"
# program = "roygbv"
# program = "vbgyor"
# program = "vvvvvv"

print("waypoints:", waypoints)
print("program:", program)

steps = 0
idx = waypoints.find("r")
print("start:", idx)

for char in program:
    currentSteps = 0
    nextIdx = waypoints.find(char, idx+1)
    if nextIdx == -1:
        currentSteps = len(waypoints) - idx
        idx = 0
        nextIdx = waypoints.find(char, idx)
    steps += nextIdx - idx + currentSteps
    print(
        "char:", char, 
        ", currentSteps:", currentSteps,
        ", nextIdx:", nextIdx, 
        ", idx:", idx,
        ", steps:", steps
        )
    idx = nextIdx

print("Steps:", steps)

