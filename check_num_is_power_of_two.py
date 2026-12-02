def power_of_two(num):
    
    while num>1:
        if num % 2 == 0:
            num //= 2
        else:
            break
    if num == 1:
        return True
    return False



if __name__ =="__main__":
    num = int(input().strip())
    print(power_of_two(num))