n = int(input("Enter no. of lines : "))
program = []
print("Enter .ASM Program : ")
for i in range(n):
    line = input().split()
    program.append(line)

extdef = []
extref = []
symbol_table = {}
locctr = 0

for line in program:
    if len(line)>1 and line[1] == "START":
        locctr = int(line[-1], 16)
    
    elif line[0] == "EXTDEF":
        extdef = line[1].split(',')

    elif line[0] == "EXTREF":
        extref = line[1].split(',')
    
    elif line[0] == "END":
        break

    else:
        if len(line) == 3:
            label = line[0]
            if label != '-':
                symbol_table[label] = locctr
        locctr += 3

print("\nD Record")
print("D", end="")
for e in extdef:
    value = symbol_table.get(e, 0)
    print(f"^{e}^{value:06X}", end="")

print("\nR Record")
print("R", end="")
for e in extref:
    print(f"^{e}", end="")

print("\nLocal Symbol Table")
print("Symbol Name\tValue")
print("----------------------")
for s in symbol_table:
    print(f"{s}\t\t{symbol_table[s]:06X}")