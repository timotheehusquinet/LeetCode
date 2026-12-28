def convert(s: str, numRows: int) -> str:
    if numRows == 1 or numRows >= len(s):
        return s

    converted_str = ""
    cycle = (numRows * 2) - 2
    current_numRows = numRows

    for i in range(numRows):
        current_index = i
        step = cycle - (2 * i)

        while current_index < len(s):
            converted_str += s[current_index]

            if step > 0:
                current_index += step
            else:
                current_index += cycle

            if 0 < i < current_numRows - 1:
                step = cycle - step

    return converted_str


# P   A   Y   P   A   L   I   S   H   I   R   I   N   G
# 0   1   2   3   4   5   6   7   8   9   10  11  12  13

# P   A   H   N
# A P L S I I G
# Y   I   R

# 1->0
# 2->2
# 3->4
# 4->6
# 5->8
# 6->10

print(f"RESULT : PAHNAPLSIIGYIR/// {convert("PAYPALISHIRING",3)}")
print(convert("PAYPALISHIRING", 4))
