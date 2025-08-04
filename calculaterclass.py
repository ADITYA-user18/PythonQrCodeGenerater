class calculater:

    def __init__(self,n):
        self.n =  n
        
    def square(self):
        print(f'The square of a no is:  {self.n * self.n}')

    def cuberoot(self):
        print(f'The cuderoot of a no is:  {self.n * self.n * self.n}')

    def  squareroot(self):
        print(f'The squareroot of a no is:  {self.n  ** (1/2)}')

aditya = calculater(4)

aditya.square()
aditya.cuberoot()
aditya.squareroot()