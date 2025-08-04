class aditya:

    def __init__(self,x,y):
        self.x = x
        self.y = y


    def __add__(self,other):
        return (self.x + other.x,self.y + other.y)
    
    def __str__(self):
           return f'The addition of the no are: (self.x ,self.y)'



a1 = aditya(10,20)
a2 = aditya(30,50)
a3 = a1 + a2
print(a3)

