class Solution(object):
    def isPalindrome(self, s):
        lst = []
        for i in s:
            if i == " ":
                continue
            elif 65 <= ord(i) <= 90:
                i = chr(ord(i)+32)
                lst.append(i)

            elif 97 <= ord(i) <= 122:
                lst.append(i)
            elif i.isdigit():
                lst.append(i)

        return lst == lst[::-1]

            