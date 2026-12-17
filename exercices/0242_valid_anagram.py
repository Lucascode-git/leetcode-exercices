s = "anagram"
t = "nagaram"

if sorted(tuple(s)) == sorted(tuple(t)):
    print(True)
else:
    print(False)