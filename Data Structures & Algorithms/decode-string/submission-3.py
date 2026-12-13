class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for char in s:
            if char == ']':
                string = ""
                number = ""

                while stack[-1] != '[':
                    string = stack.pop() + string

                stack.pop()

                while stack and stack[-1].isdigit():
                    number=stack.pop()+number

                stack.append(int(number) * string)
            else:
                stack.append(char)
        return "".join(stack)
        




        


