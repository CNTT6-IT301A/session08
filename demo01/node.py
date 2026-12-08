class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList(object):
    def __init__(self):
        self.head = None
        self.tail = None

    def add_node(self, data: Node):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def find_value(self, taget_value):
        curr = self.head
        while curr is not None:
            if curr.data == taget_value:
                return curr.data
            curr = curr.next
        return False

    def print_list(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next

    def remove_node(self, target_value):
        while self.head.data is not None:
            if self.head.data == target_value:
                self.head = self.head.next
            elif self.tail.data == target_value:
                

class ListNodeManager:
    def __init__(self):
        self.linked_list = LinkedList()

    def add_node(self, data):
        self.linked_list.add_node(data)

    def print_list(self):
        self.linked_list.print_list()

    def find_value(self, target_value):
        return self.linked_list.find_value(target_value)

a = ListNodeManager()

a.linked_list.add_node(1)
a.linked_list.add_node(2) 
a.linked_list.add_node(3)

a.linked_list.print_list()
print(a.linked_list.find_value(2))