
barcodes = open("./day04.txt").read().splitlines()
# part 2 - make the file one line 
# (and as a list --> for minimal code changes)
barcodes = ["".join(barcodes)]

def isValidProposal(proposal, barcode):
    for i in range(len(proposal)):
        if (barcode[i] == "?"):
            continue
        if (barcode[i] != proposal[i]):
            return False
    return True

def getCheapestInstruction(barcode):
    max = len(barcode)
    for p in range (1, max + 1):
            instruction = ""
            
            for j in range(p):
                spots = barcode[j::p]
                colors = set(spots) - {"?"}
                # print(f"{p}-{j}, {spots=}, {colors=}", end="")
                if (colors):
                    instruction += colors.pop()
                else:
                    instruction += "r"
                # print(f"{instruction=}")
            
            proposal = (instruction * (max // p + 1))[:max]
            # print(f"{proposal=}")
            if (isValidProposal(proposal, barcode)):
                cost = len(instruction)
                # print(f"{cost=}, {instruction=}, {proposal=}")
                return cost
    raise Exception("Ho Ho Ho! Should never happen!")


totalCost = 0
for barcode in barcodes:
    # print("\n-------")
    # print(f"{barcode=}")
    totalCost += getCheapestInstruction(barcode)

print(f"\n{totalCost=}")
