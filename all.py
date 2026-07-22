def longest_valid_parentheses(s: str) -> int:
    max_len = 0
    # base index for length calculation
    stack = [-1]
    for i, char in enumerate(s):
        if char == '(':
            stack.append(i)
        else:  #char == ')'
            stack.pop()
            if not stack:
                stack.append(i)  #new base
            else:
                max_len = max(max_len, i - stack[-1])
    return max_len
#Examples
print(longest_valid_parentheses("(()"))    
print(longest_valid_parentheses(")()())")) 
print(longest_valid_parentheses(""))