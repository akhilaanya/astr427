#Akhila A. Pisupati
#ASTR 427 HW 5
#December 6, 2026

import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve_banded

#Problem 1
del_x = 0.1 
alpha = 1
#del_x is given
#defined in first_der = alpha*second_der (just the diffusion equation itself), in this case first_der just = second_der so alpha has to be = 1
del_t = 0.99 * (del_x ** 2)/(2 * alpha) #in order to ensure del_t is strictly less than the stability criterion, as given

def diffusion(delx, alphas, delt): #Defining the diffusion solution that depends on the increment of x, t and the alpha in the diffusion Diff eq
    #defining range of x and t, ensuring 1 is included as the cutoff of the array
    #Changed the t limit to 0.4 for RAM saving purposes
    x = np.arange(0, 1 + delx, delx)
    t = np.arange(0, 0.4 + delt, delt)

    u = np.zeros((len(t), len(x)))
    #Creating an array of zeros except for the length of x and t

    #setting initial conditions in the form u(x, t) = value, given in problem
    u[0, :] = 0
    u[:, 0] = 100
    u[:, -1] = 0 #x is going from 0 to 1, so taking last element in x's array
    
    for j in range(len(t) -1):
        u[j+1, 1:-1] = u[j, 1:-1] + (alphas * delt)/(delx ** 2) * (u[j, 2:] - 2*u[j, 1:-1] + u[j, :-2])
        #Using the equation from class, loops for every element in the t array, it will add a value to the u array

    return x, t, u #returns your numpy arrays

x, t, u = diffusion(del_x, alpha, del_t) #actually calling the diffusion function for my choice of del_x, alpha, del_t above

#problem 2
del_1 = 0.01
del_2 = 0.002

x1, t1, u1 = diffusion(del_x, alpha, del_1)
x2, t2, u2 = diffusion(del_x, alpha, del_2)

t1 = np.arange(0, 0.4, del_1)
t2 = np.arange(0, 0.4, del_2)

plt.plot(t1, u1[:len(t1), 4], label="del_t = 0.01")
plt.plot(t2, u2[:len(t2), 4], label="del_t = 0.002")

plt.xlabel("t")
plt.ylabel("u(0.4, t)")
plt.legend()
plt.ylim(-20, 100)
plt.grid(True)
plt.show()

index_12 = int(0.12 / del_2)
index_4 = int(0.4/del_2)

plt.plot(x2, u2[index_12, :], label="u(x, 0.12)")
plt.plot(x2, u2[index_4, :], label="u(x, 0.4)")

plt.xlabel("x")
plt.ylim(-20, 100)
plt.ylabel("u(x, t)")
plt.legend()
plt.grid(True)
plt.show()

#Problem 3
del_x2 = 0.001
del_t3 = 0.99 * (del_x2 ** 2)/(2 * alpha)
x3 = np.arange(0, 1 + del_x2, del_x2)
t3 = np.arange(0, 0.4 + del_t3, del_t3)

x3, t3, u3 = diffusion(del_x2, alpha, del_t3)

#Problem 4

