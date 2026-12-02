def isomorphic(s, t):
    if len(s) != len(t):
        return False

    for i in range(len(s)):
        if s.find(s[i]) != t.find(t[i]):
            return False

    return True


if __name__ == "__main__":
    s = input().strip()
    t = input().strip()

    print(isomorphic(s, t))


