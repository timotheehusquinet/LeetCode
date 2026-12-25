def isValid(s: str) -> bool:
    """
    An input string is valid if:

    Open brackets must be closed by the same type of brackets.
    Open brackets must be closed in the correct order.
    Every close bracket has a corresponding open bracket of the same type.
    Input: s = "()[]{}"
    Output: true
    """

    closure_types = {"(": ")", "[": "]", "{": "}"}
    opened_parens = []

    for char in s:
        closure_char = closure_types.get(char)

        if closure_char:
            opened_parens.append(char)
            continue

        if not opened_parens:
            return False

        if closure_types[opened_parens[-1]] == char :
            opened_parens.pop()
            continue
        else: 
            return False
    
    if opened_parens:
        return False

    return True


testCases = ["(])"]

print([isValid(testCase) for testCase in testCases])
