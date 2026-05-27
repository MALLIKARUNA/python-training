class node:
    def  __init__(self,data):
        self.data=data
        self.next=None
        self.prv=None
class linkedlist:
   def add_beg(self,data):
    new_node=node(data)
    new_node.next=self.head
    self.head.prv=new_node  
    self.head=new_node
   def add_end(self,data):
    new_node=node(data)
    if self.head==none:
        self.head=new.node
    return
    temp=self.head
    while temp.next!=none:
        temp=temp.next
        temp.next=new.node
        new.node.prv=temp
   def del_beg(self):
    self.head=self.head.next
    self.head.prv=None
    return self.head
   def del_end(self):
    if self.head==none:
        return
    temp=self.head
    while temp.next!=none:
        temp=temp.next
        temp.prv.next=None
        return temp
   def display(self):
        temp=self.head
        while temp!=None:
            print(temp.data,end="<->")
            temp=temp.next
        print("None")
lw=linkedlist()
lw.add_beg(10)
lw.add_end(20)
# lw=add_beg(30)
# lw=add_end(40)
lw=display()    
