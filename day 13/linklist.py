class node:
    def __init__(self,data):
        self.data=data
        self.next=None  
class linkedlist:
    def __init__(self):
        self.head=None  
    # insert at the begining
    def insert_at_begining(self,data):
        new_node=node(data)
        new_node.next=self.head
        self.head=new_node

# insert at end 
    def insert_end(self ,data):
        new_node=node(data)
        if self.head==None:
            self.head=new_node
            return
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=new_node
        new_node.next=None
# insert at specific position
    def insert_at_position(self,data,position):
        new_node=node(data)
        if position==1:
            self.insert_at_begining(data)
            return
        temp=self.head
        for i in range(position-2):
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node 
# delete at begining
    def delete_at_begining(self):
        if self.head==none:
            return
        self.head=self.head.next
# # delete at end
#     def delete_at_end(self):
#         if self.head==none:
#             return
#         temp=self.head
#         while temp.next!=none:
#             temp=temp.next
#         temp.next=None
    def display(self):
        temp=self.head
        while temp!=None:
            print(temp.data,end="->")
            temp=temp.next
        print("None")
# create object
l1=linkedlist()
l1.insert_at_begining(10)
l1.insert_at_begining(20)
l1.insert_at_begining(30)
l1.insert_at_position(40,2)
l1.display()
