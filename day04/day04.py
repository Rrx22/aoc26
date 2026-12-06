
barcodes = open("./day04.txt").read().splitlines()

def isValidProposal(proposal, barcode):
    for i in range(len(proposal)):
        if (barcode[i] == "?"):
            continue
        if (barcode[i] != proposal[i]):
            return False
    return True

totalCost = 0
for barcode in barcodes:

    print("-------")
    print(f"{barcode=}")
    max = len(barcode)
    d = set(barcode) - {"?"}

    for p in range (1, max + 1):
        instruction = ""
        for j in range(p):
            spots = barcode[j::p]
            colors = set(spots) - {"?"}
            if (colors):
                instruction += colors.pop()
            else:
                instruction += "r"
            # print(f"{p}-{j}, {instruction=}, {spots=}, {colors=}")
        proposal = (instruction * (max // p + 1))[:max]
        # print(f"{proposal=}")
        if (isValidProposal(proposal, barcode)):
            cost = len(instruction)
            totalCost += cost
            print(f"{cost=}, {instruction=}, {proposal=}")
            break

print(f"\n{totalCost=}")




# print(barcodes)


# rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???
