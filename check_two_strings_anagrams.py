def anagrams(s, t):
    
    if sorted(s) == sorted(t):
        return "This is Anagram"
    return "Not Anagram"
    


if __name__ == "__main__":
    s = input().strip()
    t = input().strip()
    print(anagrams(s, t))