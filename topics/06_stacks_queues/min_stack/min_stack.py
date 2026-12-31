# A stack of int that also reports its minimum. All operations O(1).
# pop/top/getMin are never called on an empty stack.
class MinStack:
    def __init__(self) -> None:
        self.stack = []
        self.min_list = [] # keeps track of the mins; append to it if we have a new minimum, remove from it when that minimum is popped

    def push(self, val: int) -> None:
        
        if len(self.min_list) == 0:
            self.min_list.append(val)
        elif val <= self.min_list[-1]:
            self.min_list.append(val)
        
        self.stack.append(val)

    def pop(self) -> None:
        
        # remove the top element
        val = self.stack.pop()

        # update self.min_list
        if val == self.min_list[-1]:
            self.min_list.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_list[-1]
