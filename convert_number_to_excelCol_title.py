def convert_to_column_title(num):
    result = ""
    while num>0:
        digit = num % 26
        if digit == 0:
            digit = 26
            num -= 1
        letter = chr(digit + 64)
        result = letter + result
        num //= 26
    return result

if __name__ == "__main__":
    num = int(input().strip())
    print(convert_to_column_title(num))