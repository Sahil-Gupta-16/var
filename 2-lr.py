n = int(input("Enter no. of productions : "))

productions = []
print("Enter productions : ")
for i in range(n):
    prod = input()
    productions.append(prod)

print("After Removing Left Recursion : ")
for production in productions:
    left = production.split("->")[0]
    right = production.split("->")[1]

    rules = right.split("|")

    alpha = []
    beta = []
    for rule in rules:
        if rule.startswith(left):
            alpha.append(rule[1:])
        else:
            beta.append(rule)
    
    if alpha :
        print(f"{left} -> ", end="")
        for i in range(len(beta)):
            print(f"{beta[i]}{left}'", end="")
            if i!=len(beta)-1:
                print("|", end="")
        print()

        print(f"{left}' -> ", end="")
        for i in range(len(alpha)):
            print(f"{alpha[i]}{left}'", end="|")
        print("e")

    else :
        print(f"{production} (No left recursion)")