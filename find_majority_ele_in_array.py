def majority_element(num):
    for i in range(len(num)):
        count = 0
        for j in range(len(num)):
            if num[i] == num[j]:
                count += 1
            if count > len(num) // 2:
                return num[i]



if __name__ == "__main__":
    num = list(map(int, input().split()))
    print(majority_element(num))