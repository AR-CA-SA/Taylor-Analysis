import matplotlib.pyplot as plt
import numpy as np
import math as mt

def sin_taylor_series(x, n_terms:int):
    y_taylor =0
    for i in range(n_terms):
        y_taylor += 3*((-1)**(i) * (x)**(2*i+1)/mt.factorial(2*i+1))
    return y_taylor
        

def exp_taylor(x, n_terms:int):
    y_taylor =0
    for i in range(n_terms):
        y_taylor += ((x)**(i)/mt.factorial(i))
    return y_taylor
        

fig, (ax,ax2) = plt.subplots(1,2,figsize = (10,10))


x = np.linspace(-2*np.pi , 2*np.pi,200)
x_exp = np.linspace(0,10)

y = 3*np.sin(x)
y_exp = np.exp(x_exp)


ax.plot(x,y, label = "sin(x)", color ='red')
ax.plot(x,sin_taylor_series(x, n_terms = 10), label = "sin(x) using taylor series" ,color = 'blue')
ax.grid(True)
ax.legend()
ax2.plot(x_exp,y_exp,label = "exp(x)" , color = "red")
ax2.plot(x_exp, exp_taylor(x_exp,n_terms = 10) , label = "exp(x) using taylor series" , color = "blue")
ax2.grid(True)
ax2.legend()
plt.show()


