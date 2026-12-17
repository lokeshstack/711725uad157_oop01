class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        return sum(1 for _ in self)

    def __contains__(self, value):
        return any(item == value for item in self)

    def __repr__(self):
        if self.head is None:
            return "empty"
        return " -> ".join(str(v) for v in self)


lst = LinkedList()
print(lst)
for v in range(1, 4):
    lst.append(v)
print(lst)
print(len(lst), 2 in lst, 9 in lst)
print(list(v * 10 for v in lst))
