def unique_ele(num):
    for i in range(len(num)):
        unique = True
        for j in range(i+1, len(num)):
            if num[i] == num[j] and i != j:
                unique = False
            
                break
        if unique:
            return num[i]


if __name__ == "__main__":
    num = list(map(int, input().split()))
    print(unique_ele(num))