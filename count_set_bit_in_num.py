def count_set_bit(num):
    count = 0
    while num > 0:
        if num % 2 == 1:
            count += 1
        num //= 2
    return count



if __name__ == "__main__":
    num = int(input().strip())
    print(count_set_bit(num))