# INSERT
class MyList:
    def __init__(self):
        self.data = []

    def insert(self, index, value):
        if index < 0:
            index = 0
        if index > len(self.data):
            index = len(self.data)

        self.data = self.data[:index] + [value] + self.data[index:]

    def show(self):
        print(self.data)


lst = MyList()

lst.insert(0, 10) 
lst.insert(1, 30)  
lst.insert(1, 20)  
lst.insert(10, 40)  

lst.show()
