class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("boş")
        return self.items.pop(0)

    def __str__(self):
        return f"front→ {self.items} ←back"


class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("boş")
        return self.items.pop()

    def top(self):
        if self.is_empty():
            raise IndexError("boş")
        return self.items[-1]


    def display_top_to_bottom(self):
        print(join(reversed(self.items)))


    def __str__(self):
        return str(list(reversed(self.items)))




q = Queue()
q.enqueue('N')
q.enqueue('A')
q.enqueue('H')
q.enqueue('R')
q.enqueue('İ')
q.enqueue('M')
q.enqueue('E')


st = Stack()
while not q.is_empty():
    st.push(q.dequeue())


while not st.is_empty():
    print(st.pop())



















