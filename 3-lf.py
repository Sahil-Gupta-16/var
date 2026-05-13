n = int(input("Enter no. of productions : "))

productions = []
print("Enter Productions : ")
for i in range(n):
    prod = input()
    productions.append(prod)

print("After left factoring : ")
for production in productions:
    left = production.split("->")[0]
    right = production.split("->")[1]

    rules = right.split("|")

    prefix = rules[0]
    for rule in rules[1:]:
        temp = ""
        for i in range(min(len(prefix), len(rule))):
            if prefix[i] == rule[i]:
                temp += prefix[i]
            else: break
        prefix = temp
    
    alpha = []
    beta = []
    for rule in rules:
        if rule.startswith(prefix):
            alpha.append(rule[len(prefix):])
        else:
            beta.append(rule)

    if prefix != "" and len(rules)>1:
        print(f"{left} -> {prefix}{left}'", end="")
        if beta:
            print("|", end="")
            for i in range(len(beta)):
                print({beta}, end="")
                if i != len(beta)-1:
                    print("|", end="")
        print()

        print(f"{left}' -> ", end="")
        for i in range(len(alpha)):
            if alpha=="":
                print("e", end="")
            else:
                print(f"{alpha[i]}", end="")
            if i!=len(alpha)-1:
                print("|", end="")
        print()

    else:
        print(f"{production} (No left factoring)")
