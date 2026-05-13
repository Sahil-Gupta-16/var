n = int(input("Enter no. of lines : "))
program = []
print("Enter Program : ")
for i in range(n):
    line = input().split()
    program.append(line)

optab = {"LDA":3, "STA":3, "ADD":3, "SUB":3, "JMP":3}
symbol_table = {}

program_name = program[0][0]
start = int(program[0][2], 16)
locctr = start

for line in program[1:]:
    if line[0] == "END":
        break

    if len(line) == 3:
        label = line[0]
        if label != "-":
            symbol_table[label] = hex(locctr)[2:].upper()
        opcode = line[1]

    else:
        opcode = line[0]
    
    if opcode in optab:
        locctr += optab[opcode]

    elif opcode == "WORD":
        locctr += 3

    elif opcode == "RESW":
        locctr += 3 * int(line[-1])

    elif opcode == "RESW":
        locctr += int(line[-1])
    
    elif opcode == "BYTE":
        operand = line[-1]
        if operand.startswith("C"):
            locctr += len(operand) - 3
        elif operand.startswith("X"):
            locctr += 1

length = locctr - start

print("H Record : ")
print(f"H^{program_name}^{hex(start)[2:].upper()}^{hex(length)[2:].upper()}")

print("E Record : ")
print(f"E^{hex(start)[2:].upper()}")

print("Symbol Table : ")
print("Symbol \t Value")
print("---------------------")
for s in symbol_table:
    print(f"{s} \t {symbol_table[s]}")
