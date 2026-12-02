def is_happy_number(num):
    while num>0:
        total = 0
        while num>9:
            digit = num % 10
            square = digit * digit
            total += square
            num //= 10
        num = total
        if num == 1:
            return "Number is Happy"
    return "Number is Not Happy"



if __name__ == "__main__":
    num = int(input().strip())
    print(is_happy_number(num))