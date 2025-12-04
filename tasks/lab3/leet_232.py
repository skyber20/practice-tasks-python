class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class Stack:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, data) -> None:
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

    def pop(self):
        if self.size:
            value = self.head.data
            self.head = self.head.next

            if self.head is not None:
                self.head.prev = None

            self.size -= 1

            return value

    def peek(self):
        if self.size:
            return self.head.data

    def is_empty(self) -> bool:
        return not self.size

    def __len__(self):
        return self.size


class MyQueue:
    def __init__(self):
        self.stack_push = Stack()
        self.stack_pop = Stack()

    def push(self, x: int) -> None:
        self.stack_push.push(x)

    def pop(self) -> int:
        if self.stack_pop.is_empty():
            while not self.stack_push.is_empty():
                self.stack_pop.push(self.stack_push.pop())

        return self.stack_pop.pop()

    def peek(self) -> int:
        if self.stack_pop.is_empty():
            while not self.stack_push.is_empty():
                self.stack_pop.push(self.stack_push.pop())

        return self.stack_pop.peek()

    def empty(self):
        return self.stack_pop.is_empty() and self.stack_push.is_empty()
