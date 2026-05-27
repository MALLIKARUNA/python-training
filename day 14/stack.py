
class stack:
    def __init__(self):
        self.stack = []
    def push(self,item):
        self.stack.append(item)
    def pop(self):
        self.stack.pop()
    def peek(self):
        return self.stack[-1]
    def display(self):
        print(self.stack)
    def is_empty(self):
        return len(self.stack) == 0
    def size(self):
        return len(self.stack)  
d=stack()
d.push(1)
d.push(2)
d.push(3)
d.push(4)
d.display()
d.pop("the poped item is ",self.stack.pop())
d.display()
d.peek()
d.display()
d.is_empty()
d.size()    

