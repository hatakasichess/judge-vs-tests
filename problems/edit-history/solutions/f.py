class Editor:
    def __init__(self):
        self.a = []
        self.b = 0
        self.c = 0

    def text(self):
        s = ""
        i = 0
        while i < self.b:
            if self.a[i][0] == 1:
                s = s + self.a[i][1]
            else:
                s = s[0:len(s) - self.a[i][1]]
            i = i + 1
        return s

    def type(self, chars):
        if len(chars) == 0:
            return
        if self.c == 1:
            self.a[self.b - 1] = [1, self.a[self.b - 1][1] + chars]
        else:
            self.a = self.a[0:self.b] + [[1, chars]]
            self.b = self.b + 1
        self.c = 1

    def delete(self, n):
        l = len(self.text())
        if n > l:
            n = l
        if n == 0:
            return
        self.a = self.a[0:self.b] + [[2, n]]
        self.b = self.b + 1
        self.c = 0

    def undo(self):
        if self.b > 0:
            self.b = self.b - 1
            self.c = 0
            return True
        else:
            return False

    def redo(self):
        if self.b < len(self.a):
            self.b = self.b + 1
            self.c = 0
            return True
        else:
            return False
