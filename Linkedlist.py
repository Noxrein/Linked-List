class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

head = None

def insert_node(value):
    global head
    new_node = Node(value)
    new_node.next = head
    head = new_node
    print(f"Insert {value}, Data becomes >> [ ", end="")

def display():
    global head
    if head is None:
        print(">> List is empty !")
        return
    
    temp = head
    while temp is not None:
        print(temp.value, end=" ")
        temp = temp.next
    print("]")

def delete_item():
    global head
    if head is None:
        print(">> List is empty !")
        return
    
    print(f"({head.value}) Removed, Data becomes >> [ ", end="")
    head = head.next

# Main program
display()
insert_node(10); display()
insert_node(20); display()
insert_node(30); display()
insert_node(40); display()
insert_node(50); display()

delete_item(); display()
delete_item(); display()
delete_item(); display()

display()
