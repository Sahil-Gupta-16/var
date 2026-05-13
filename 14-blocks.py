n = int(input("Enter no. of lines : "))
program = []
print("Enter .ASM Program : ")
for i in range(n):
    line = input()
    program.append(line)

blocks = {
    "CODE" : {"start":0, "length":0},
    "DATA" : {"start":0, "length":0},
    "EXTRA" : {"start":0, "length":0}
}

block_contents = {
    "CODE": [],
    "DATA": [],
    "EXTRA": []
}

curr_block = "CODE"
start_addr = 0x1000

for line in program:
    words = line.split()
    if words[0] == "USE":
        curr_block = words[1]
    else:
        block_contents[curr_block].append(line)
        blocks[curr_block]["length"] += 3

addr = start_addr
for b in blocks:
    blocks[b]["start"] = addr
    addr += blocks[b]["length"]

print("\nBLOCK TABLE")
print("Block No\tBlock Name\tStarting Address\tLength")
print("----------------------------------------------------")
block_no = 0
for b in blocks:
    print(f"{block_no}\t\t{b}\t\t{blocks[b]['start']:04X}\t\t\t{blocks[b]['length']:X}")
    block_no += 1

print("\nBLOCK CONTENTS")

for b in block_contents:
    print(f"\n{b} BLOCK :")
    print("------------------------------------")
    for line in block_contents[b]:
        print(line)