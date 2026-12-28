# def lengthOfLongestSubstring(s: str) -> int:
#     substring = ""
#     substrings = {}

#     if not s:
#         return 0

#     for i, c in enumerate(s):
#         substring = c
#         for other_c in s[i+1:]:
#             if other_c not in substring:
#                 substring += other_c
#             else:
#                 break
#         substrings[len(substring)] = substring
#         substring = ""

#     keys = list(substrings.keys())
#     keys.sort()
#     return keys[-1]


def lengthOfLongestSubstring(s: str) -> int:

    if not s:
        return 0

    substring = ""
    max_length = 0

    for c in s:

        while c in substring:
            substring = substring[1:]

        substring += c
        
        if len(substring) > max_length:
            max_length = len(substring)

    return max_length


print(lengthOfLongestSubstring("pwwkew"))
print(lengthOfLongestSubstring("s"))
