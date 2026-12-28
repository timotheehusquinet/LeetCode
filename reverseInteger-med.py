def reverse(x: int) -> int:

    int_str = str(x)
    is_negative = False

    if x < 0:
        is_negative = True
        int_str = int_str[1:]

    int_str = int_str[::-1]

    if exceeds_limit(int_str, is_negative):
        return 0

    result = int(int_str)

    if x < 0:
        return result * -1

    return result


def exceeds_limit(digits: str, is_negative: bool) -> bool:
    digits = digits.lstrip("0") or "0"
    limit = "2147483648" if is_negative else "2147483647"
    if len(digits) != len(limit):
        return len(digits) > len(limit)
    return digits > limit


print(reverse(123))
print(reverse(5210))
print(reverse(-52))
print(reverse(1534236469))



def better_reverse(self, x: int) -> int:
    sign = -1 if x < 0 else 1
    x = abs(x)
    rev = 0

    limit = 2**31 - 1 if sign == 1 else 2**31

    while x > 0:
        digit = x % 10

        if rev > (limit - digit) // 10:
            return 0

        rev = rev * 10 + digit
        x //= 10

    return rev * sign
