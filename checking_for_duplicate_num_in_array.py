def contains_duplicate(num):
    for i in range(len(num)):
        for j in range(i+1, len(num)):
            if num[i] == num[j]:
                return True
            
    return False


if __name__ =="__main__":
    num = list(map(int, input().split()))
    print(contains_duplicate(num))