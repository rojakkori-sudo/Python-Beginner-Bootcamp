def digital_root_num(num):
    while num>9:
        total = 0
        while num>0:
            digit = num % 10
            total += digit
            num //= 10
        num = total
    return num

if __name__ == "__main__":
    num = int(input().strip())
    print(digital_root_num(num))