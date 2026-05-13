postfix = input("Enter Postfix Expression : ")

stack = []
i = 0

print("\nIndex \tOperator \tArg1 \tArg2")
print("---------------------------")

for ch in postfix:
    if ch.isalnum():
        stack.append(ch)
    
    else :
        op2 = stack.pop()
        op1 = stack.pop()
        print(f"{i} \t{ch} \t{op1} \t{op2}")
        stack.append(f"({i})")
        i += 1