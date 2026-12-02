def are_isomorphic(s, t):
    
        if len(s) == len(t):
            return True
    


if __name__ == "__main__":
    s = input().strip()
    t = input().strip()
    print(are_isomorphic(s, t))