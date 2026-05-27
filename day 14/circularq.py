class cir:
    def __init__(self,size):
        self.size=size
        self.q=[None]*size
        self.front=self.rear=-1
    def is_empty(self):
        return self.front==-1
    def is_full(self):
        return (self.rear+1)%self.size==self.front
    def enqueue(self,item):
        if self.is_full():
            print("queue is full")
        else:
            self.rear=(self.rear+1)%self.size
            self.q[self.rear]=item
            if self.front==-1:
                self.front=0
    def dequeue(self):
        if self.is_empty():
            print("queue is empty")
        else:
            item=self.q[self.front]
            self.q[self.front]=None
            self.front=(self.front+1)%self.size
            if self.front==self.rear+1:
                self.front=self.rear=-1
            return item
    def display(self):
        if self.is_empty():
            print("queue is empty")
        else:
            i=self.front
            while i!=self.rear:
                print(self.q[i],end=" ")
                i=(i+1)%self.size
            print(self.q[self.rear])   
a=cir(5)
a.enqueue(1)
a.enqueue(2)
a.enqueue(3)
a.enqueue(4)
a.enqueue(5)
a.display()
a.dequeue()
a.display()
a.enqueue(6)
a.display()