class Stack:
    def __init__(self):
        self.l=[]
    def push(self, i):
        self.l.append(i)
    def pop(self):
        el=self.l[-1]
        if not self.l:
            raise IndexError("Пустой список")
        self.l.pop(-1)
        return el
    def peek(self):
        if not self.l:
            raise IndexError("Пустой список")
        print(self.l[-1])
        return self.l[-1]
    def __len__(self):
        print(len(self.l))
        return len(self.l)
    def __bool__(self):
        print(True if self.l else False)
        return True if self.l else False

