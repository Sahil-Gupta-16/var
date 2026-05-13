n = int(input("Enter no of TAC statements : "))

tac = []
print("Enter TAC statements : ")
for i in range(n):
    stmt = input()
    tac.append(stmt)

leaders = [1]
for i in range(1, n+1):
    stmt = tac[i-1]

    # goto
    if "goto" in stmt:
        target = int(stmt.split()[-1])
        # target of goto
        if target not in leaders:
            leaders.append(target)
        # next of goto
        if (i+1)<n and (i+1) not in leaders:
            leaders.append(i+1)

leaders.sort()

print("\n__BASIC BLOCKS__\n")
for i in range(len(leaders)):
    start = leaders[i]

    if i == len(leaders) - 1:
        end = n+1
    else:
        end = leaders[i+1]
    
    print(f"Basic Block {i+1} :")
    for j in range(start, end):
        print(f"{j}) {tac[j-1]}")
    print()

print(f"Total Basic Blocks = {len(leaders)}")