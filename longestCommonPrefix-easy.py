def longestCommonPrefix(strs: list[str]) -> str:

    longest_prefix = strs[0]
    found = False

    while len(longest_prefix) > 0 and not found:
        for n in range(1, len(strs)):
            if not strs[n].startswith(longest_prefix):
                break
            if n == len(strs) - 1:
                found = True
        if not found:
            longest_prefix = longest_prefix[:-1]

    return longest_prefix


testCases = ["flower", "flow", "flight"]

print(longestCommonPrefix(testCases))



