s = "anagram"
t = "nagaram"

if sorted(tuple(s)) == sorted(tuple(t)):
    print(True)
else:
    print(False)

## SUBMIT
class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        
        if sorted(tuple(s)) == sorted(tuple(t)):
            return True
        else:
            return False


## SOLUTION 
class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        flag = True

        if len(s) != len(t):
            flag = False
        else :
            letters = "abcdefghijklmnopqrstuvwxyz"
            for letter in letters:
                if s.count(letter) != t.count(letter):
                    flag = False
                    break
        return flag
                

print(set(s))