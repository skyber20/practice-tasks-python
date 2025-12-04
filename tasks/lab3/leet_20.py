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


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        stack = Stack()

        for i in s:
            if i in ['[', '(', '{']:
                stack.push(i)
            else:
                if stack.peek() == pairs[i]:
                    stack.pop()
                else:
                    return False
        return stack.is_empty()
