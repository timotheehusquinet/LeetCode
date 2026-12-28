def romanToInt( s: str) -> int:
        sum = 0

        values = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        i = 0

        max_index = len(s)-1
        skip = False
        
        while i < len(s):
            if skip:
                skip = False
                i+=1
                continue

            current_letter= s[i]
            current_val = values.get(current_letter)

            if not current_val:
                raise

            if i+1 <= max_index:
                next_letter = s[i+1]
                
                match current_letter:
                    case "I":
                        if next_letter == "V":
                            skip = True
                            current_val = 4
                        if next_letter == "X":
                            skip = True
                            current_val = 9
                    case "X":
                        if next_letter == "L":
                            skip = True
                            current_val = 40
                        if next_letter == "C":
                            skip = True
                            current_val = 90
                    case "C":
                        if next_letter == "D":
                            skip = True
                            current_val = 400
                        if next_letter == "M":
                            skip = True
                            current_val = 900
                
            sum+=current_val
            i+=1
        
        return sum


testCases = ["III","LVIII","MCMXCIV"]
expected = [3,58,1994]

for i, case in enumerate(testCases):
    print(f"Value for case {testCases[i]}: {romanToInt(case)}\nExpected: {expected[i]}")