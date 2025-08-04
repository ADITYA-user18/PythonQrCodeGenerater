class complex:
    def __init__(self,a,b):
        self.a = a
        self.b=b

    def __add__(self,other):
        return complex(self.a+other.a,self.b+other.b)
    def __str__(self):
          return f' {self.a} + {self.b}i'
    
c1 = complex(10,30)
c2 =  complex(40,50)
print(c1 + c2)
           