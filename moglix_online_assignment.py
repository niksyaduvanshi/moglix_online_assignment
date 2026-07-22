
def longestValidParentheses(s):
    left = right = max_len = 0
    for char in s:
        if char == '(':
            left += 1
        else:
            right += 1
        
        if right == left:
            max_len = max(max_len,left + right)
        elif right > left:
            right = left = 0

    left = right = 0

    for char in reversed(s):
        if char == '(': left += 1
        else: right += 1
        
        if left == right:
            max_len = max(max_len, left + right)
        elif left > right:
            left = right = 0

        
            
    return max_len


#Example1
x = longestValidParentheses("(()")
y = longestValidParentheses(")()())")
z = longestValidParentheses("")

print(x,y,z)

