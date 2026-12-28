def myAtoi(s: str) -> int:
    s = s.strip()
    sign = -1 if s[0] == "-" else 1
    result_number = 0
    nb_dict = {
        "1": 1,
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "0": 0,
    }

    if sign < 0 or s[0] == "+":
        s = s[1:]

    for i in range(len(s)):
        nb = s[i]
        if nb in nb_dict:
            result_number *= 10
            result_number += nb_dict[nb]
        else:
            break

    result_number = result_number * sign
    
    if result_number > 2**31 - 1:
        result_number = (2**31) - 1
    if result_number < -(2**31):
        result_number = -(2**31)

    return result_number


#return max(-2**31, min(num, 2**31 - 1))     


# print(myAtoi("1234"))
# print(myAtoi("-4321"))
# print(myAtoi("azea"))
print(myAtoi("-91283472332"))
