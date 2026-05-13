priority = {'+':1, '-':1, '*':2, '/':2, '^':3}

exp = input("Enter infix expression : ")
stack = []
postfix = ""
for ch in exp:
    if ch.isalnum():
        postfix += ch
    
    elif ch == '(':
        stack.append('(')

    elif ch == ')':
        while stack and stack[-1] != '(':
            postfix += stack.pop()
        stack.pop()
    
    else:
        while stack and stack[-1] != '(' and priority[ch] <= priority[stack[-1]]:
            postfix += stack.pop()
        stack.append(ch)

while stack:
    postfix += stack.pop()

print(f"Postfix Expression = {postfix}")