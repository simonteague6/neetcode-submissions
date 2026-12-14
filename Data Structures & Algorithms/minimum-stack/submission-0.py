class MinStack:

    def __init__(self):
        self.stack = []
        self.mstack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        try:
            currentMin = self.mstack[-1]
        except IndexError:
            currentMin = val
        if val < currentMin:
            self.mstack.append(val) # add new min
        else:
            self.mstack.append(currentMin)

        
        

    def pop(self) -> None:
        self.stack.pop()
        self.mstack.pop()

        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.mstack[-1]
        