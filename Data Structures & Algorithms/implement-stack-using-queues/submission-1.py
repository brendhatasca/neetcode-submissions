class MyStack:

    def __init__(self):
        self.stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)
        if (len(self.stack)>1):
            for _ in range(len(self.stack)-1):
                self.stack.append(self.stack[0])
                self.stack.remove(self.stack[0])

    def pop(self) -> int:
        el = self.stack[0]
        self.stack.remove(el)
        return el

    def top(self) -> int:
        return self.stack[0]

    def empty(self) -> bool:
        return True if len(self.stack)==0 else False

    def printStack(self):
        print(self.stack)
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()