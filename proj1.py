#  stone 1 , paper 2  scissor 3

import random
c_c  = random.choice([1,2,3])
y_s = input('Enter Your Choice  :')
y_d = { 'stone':1,'paper':2,'scissor':3}
y_c = y_d[y_s]
r_d = { 1:'Stone',2:'Paper',3:'Scissor'}

print(f' You Choose {r_d[y_c]}\n Computer Choose {r_d[c_c]}')

if( y_c == c_c):
    print('draw')
else:
    if(y_c == 1 and c_c == 2):
        print('computer win')
    elif(y_c==1 and c_c==3):
        print('You Win')
    elif(y_c==2 and c_c==1):
        print('You Win')
    elif(y_c==2 and c_c==3):
        print('Computer Win')
    elif(y_c==3 and c_c==1):
        print('Computer Win')
    elif(y_c==3 and c_c==2):
        print('You Win')
    else:
        print(' Something went wrong')