postfix = input("Enter Postfix Expression : ")

stack = []
temp = 1

print("\nOperator \tArg1 \tArg2 \tResult")
print("---------------------------")

for ch in postfix:
    if ch.isalnum():
        stack.append(ch)
    
    else :
        op2 = stack.pop()
        op1 = stack.pop()
        result = "T" + str(temp)
        temp += 1
        print(f"{ch} \t{op1} \t{op2} \t{result}")
        stack.append(result)
