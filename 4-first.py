n = int(input("Enter no of productions : "))

grammar = {}
print("Enter Grammar : ")
for i in range(n):
    prod = input()
    left = prod.split("->")[0]
    right = prod.split("->")[1]

    grammar[left] = right.split("|")

def find_first(symbol):
    first = []

    # terminal
    if symbol.islower():
        first.append(symbol)
        return first
    
    for rule in grammar[symbol]:
        i = 0
        while i < len(rule):
            curr = rule[i]
            # terminal
            if not curr.isupper():
                if curr not in first:
                    first.append(curr)
                break

            # non terminal
            result = find_first(curr)
            for r in result:
                if r!='e' and r not in first:
                    first.append(r)
            
            if "e" in result:
                i += 1
                if i==len(rule):
                    if "e" not in first:
                        first.append('e')
            else:
                break
    return first

for nt in grammar:
    first = find_first(nt)
    print(f"FIRST({nt}) = {{ ", end="")
    for i in range(len(first)):
        print(first[i], end="")
        if i != len(first)-1:
            print(",", end="")
    print(" }")