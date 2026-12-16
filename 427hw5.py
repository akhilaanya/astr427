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

x1, t1, u1 = diffusion(del_x, alpha, del_1) #Calling diffusion function solver with forward differencing for my two given choices of delta t
x2, t2, u2 = diffusion(del_x, alpha, del_2)

t1 = np.arange(0, 0.4, del_1) #defining arrays based on the choice of delta t above
t2 = np.arange(0, 0.4, del_2)

plt.plot(t1, u1[:len(t1), 4], label="del_t = 0.01") #plotting   
plt.plot(t2, u2[:len(t2), 4], label="del_t = 0.002")

plt.xlabel("t")
plt.ylabel("u(0.4, t)")
plt.legend()
plt.ylim(-20, 100)
plt.show()

index_12 = int(0.12 / del_2)
index_4 = int(0.4/del_2)

plt.plot(x2, u2[index_12, :], label="u(x, 0.12)")
plt.plot(x2, u2[index_4, :], label="u(x, 0.4)")

plt.xlabel("x")
plt.ylim(-20, 100)
plt.ylabel("u(x, t)")
plt.legend()
plt.show()

'''
The stability criteria from the FD method is much less than the del_t1 (del_t = (0.99* (0.1)^2 / 2) = ~0.005 in this homework)
wo in order to be a stable solution, del_t has to be less than 0.005.
This applies to del_t2 but not del_t1 which is del_t1 = 0.01 > 0.005 > 0.002 = del_t2

'''

#Problem 3
del_x2 = 0.001
del_t3 = 0.99 * (del_x2 ** 2)/(2 * alpha) #here is my appropriate t that meets the stability criterion (below the actual limit)
x3 = np.arange(0, 1 + del_x2, del_x2)
t3 = np.arange(0, 0.4 + del_t3, del_t3)

x3, t3, u3 = diffusion(del_x2, alpha, del_t3)

#Problem 4
del_x2 = 0.001

def crank_nicholson(delx, alphas, delt): # defining Crank-Nicholson function using scipy's solve_banded
    x = np.arange(0, 1 + delx, delx)
    t = np.arange(0, 0.4 + delt, delt)

    u = np.zeros((len(t), len(x))) # creating array of zeros for time and position
    u[0, :] = 0 #previous initial conditions
    u[:, 0] = 100
    u[:, -1] = 0

    r = (alphas * delt) / (2 * delx**2) #given in CN equation
    m = len(x) - 2 #number of interior x points in the CN matrix

    ab = np.zeros((3, m)) #tridiagonal so 3 rows
    ab[0, 1:] = -r #defining each diagonal from the CN equation's left side
    ab[1, :] = 1 + 2 * r 
    ab[2, :-1] = -r 

    for j in range(len(t) - 1):
        #right side of the CN equation using current time j
        b = (r * u[j, :-2]) + ((1 - 2 * r) * u[j, 1:-1]) + (r *u[j, 2:])
        
        #adding the fixed boundary values at the ends
        b[0] += r * 100
        b[-1] += r * 0

        #solving for the next time step j+1 with (solve_banded)
        u[j + 1, 1:-1] = solve_banded((1, 1), ab, b)

    return x, t, u # eturns your numpy arrays

#exploring different del_t
delt_cn1 = 0.01
delt_cn2 = 0.002
delt_cn3 = 0.0005

x_cn1, t_cn1, u_cn1 = crank_nicholson(del_x2, alpha, delt_cn1)
x_cn2, t_cn2, u_cn2 = crank_nicholson(del_x2, alpha, delt_cn2)
x_cn3, t_cn3, u_cn3 = crank_nicholson(del_x2, alpha, delt_cn3)

#x = 0.4 is at index 400 bc del_x2 = 0.001
index_x = int(0.4 / del_x2)

#comparing u(0.4,t) w/ explicit forward differencing from Problem 3 (t3, u3)
plt.plot(t3, u3[:, index_x], linewidth=2, label="Explicit forward differencing")
plt.plot(t_cn1, u_cn1[:, index_x], label="CN for delt = 0.01")
plt.plot(t_cn2, u_cn2[:, index_x], label="CN for delt = 0.002")
plt.plot(t_cn3, u_cn3[:, index_x], label="CN for delt = 0.0005")

plt.xlabel("t")
plt.ylabel("u(0.4, t)")
plt.ylim(-20, 100)
plt.legend()
plt.grid(True)
plt.show()

'''
CN seems to be always pretty stable, for any del_t such as 0.01 which didn't work above in problem 2 with the explicit FD method. 
'''




