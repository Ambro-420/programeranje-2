# probamo najdt aritmetičen izraz ki se bo evalveru v npr 2026
NUMS = "123456789"
NUMS = ["1", "2", "10", "11"]
OPS = "+-*/"
VAL = 2026

def generiraj(izraz, NUMS, OPS):
    if not NUMS:
        return [izraz]
    izrazi = generiraj(izraz + NUMS[0], NUMS[1:], OPS)
    for op in OPS:
        izrazi.extend(generiraj(izraz + op + NUMS[0], NUMS[1:], OPS))
    return izrazi

izrazi = generiraj(NUMS[0], NUMS[1:], OPS)

for izr in izrazi:
    if eval(izr) == VAL:
        print(VAL, "=", izr)

