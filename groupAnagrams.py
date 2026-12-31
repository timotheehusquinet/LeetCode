# def groupAnagrams(strs: list[str]) -> list[list[str]]:
#     grouped_anagrams = []
#     seen = set()

#     while strs:
#         comparing = strs.pop()
#         if comparing in seen:
#             continue
#         group = [comparing]

#         for i in range(len(strs)):
#             word = strs[i]

#             not_anagram = False
#             if len(word) != len(comparing):
#                 continue
#             for letter in word:
#                 if letter not in comparing:
#                     not_anagram = True
#                     break

#             if not_anagram:
#                 continue

#             group.append(word)
#             seen.add(word)

#         grouped_anagrams.append(group)

#     return grouped_anagrams

## not good
from collections import defaultdict


def groupAnagrams(strs: list[str]) -> list[list[str]]:
    grouped = defaultdict(list)

    for word in strs:
        count = [0] * 26

        for letter in word:
            count[ord(letter) - ord("a")] += 1
        grouped[tuple(count)].append(word)

    return [grouped[key] for key in grouped]


# def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
#     groups = defaultdict(list)
#     for word in strs:
#         key = "".join(sorted(word))
#         groups[key].append(word)
#     return list(groups.values())


print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))

