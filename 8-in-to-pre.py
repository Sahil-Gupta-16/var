priority = {'+':1, '-':1, '*':2, '/':2, '^':3}

exp = input("Enter infix expression : ")

exp = exp[::-1]
rev_exp = ""
for ch in exp:
    if ch == '(':
        rev_exp += ')'
    elif ch == ')':
        rev_exp += '('
    else:
        rev_exp += ch

stack = []
postfix = ""
for ch in rev_exp:
    if ch.isalnum():
        postfix += ch

    elif ch == '(':
        stack.append(ch)
    
    elif ch == ')':
        while stack and stack[-1] != '(':
            postfix += stack.pop()
        stack.pop()
    
    else:
        while stack and stack[-1] != '(' and priority[ch] < priority[stack[-1]]:
            postfix += stack.pop()
        stack.append(ch)

while stack:
    postfix += stack.pop()

prefix = postfix[::-1]
print(f"Prefix Expression = {prefix}")