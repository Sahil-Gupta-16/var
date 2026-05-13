n = int(input("Enter no. of lines : "))
program = []
print("Enter .ASM Program : ")
for i in range(n):
    line = input().split()
    program.append(line)

deftab = []
nametab = []

i = 0
while i<n:
    if len(program[i]) > 1 and program[i][1] == "MACRO":
        macro_name = program[i][0]
        start = len(deftab) + 1
        deftab.append(program[i])
        i += 1

        while program[i][0] != "MEND":
            deftab.append(program[i])
            i += 1
        deftab.append(program[i])

        end = len(deftab)
        nametab.append([macro_name, start, end])
    i += 1

print("__DEFTAB__")
print("Index \tLabel \tMnemonic \tOperand")
print("----------------------------------------")
for i in range(len(deftab)):
    line = deftab[i]
    if len(line) == 3:
        print(f"{i+1} \t{line[0]} \t{line[1]} \t\t{line[2]}")

    elif len(line) == 2:
        print(f"{i+1} \t{line[0]} \t{line[1]}")

    else:
        print(f"{i+1} \t{line[0]}")

print("\nNAMETAB")
print("Macro \tStart \tEnd")
print("---------------------------")
for entry in nametab:
    print(f"{entry[0]} \t{entry[1]} \t{entry[2]}")
