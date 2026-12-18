class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for br in s:
            if br =="{" or br =="(" or br =="[":
                stack.append(br)
            else:
                if len(stack) == 0:
                    return False
                ch = stack.pop()
                if ((ch == "[" and br == "]")or                                                                   (ch == "(" and br == ")") or                                                                      (ch == "{" and br == "}")):
                    continue
                else:
                    return False
        return len(stack) == 0

                
        