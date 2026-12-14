class MinStack:

    def __init__(self):
        self.stack = []
        self.mstack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.mstack:
            currentMin = self.mstack[-1]
        else:
            currentMin = val

        val = min(val, currentMin)
        self.mstack.append(val) # add new min

        
        

    def pop(self) -> None:
        self.stack.pop()
        self.mstack.pop()

        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.mstack[-1]
        