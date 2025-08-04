class TwoDVector:

    def __init__(self,i,j):
        self.i =  i
        self.j = j

    def show(self):
        print(f' The 2D Vector is :  {self.i}i+{self.j}j ')
      
class ThreeDVector(TwoDVector):

    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k = k

    def show(self):
        print(f' The 3D Vector is :  {self.i}i+{self.j}j + {self.k}k ')



d2 = TwoDVector(4,5)
d2.show()

d3 = ThreeDVector(5,7,8)
d3.show()