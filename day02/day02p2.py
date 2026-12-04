

waypoints = "roygbvroygbvroygbvroygbv"
program = list(
    open("./day02.txt").read()
    # "rybryb" #expecte result: rrbbyy
    )

def steps_to(letter, i):
    """How many steps from position i to the next `letter`, wrapping around."""
    nextIdx = waypoints.find(letter, i+1)
    if nextIdx == -1:
        # walk to the end, then continue from the start
        return len(waypoints) - i + waypoints.find(letter)
    return nextIdx - i


print("Old program:", "".join(program))

pos = 0
for i in range(len(program)):
    availableLetters = "".join(dict.fromkeys(program[i:]))
    availableLetter = max(availableLetters, key=lambda letter: steps_to(letter, pos))

    swapIdx = program.index(availableLetter, i)
    program[i], program[swapIdx] = program[swapIdx], program[i]

    pos = (pos + steps_to(availableLetter, pos)) % len(waypoints)
print("\nRun the following program in the p1 script:")
print("".join(program))


