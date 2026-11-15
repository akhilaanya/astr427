#HW 3: Root Finding
#Akhila Anya Pisupati
#November 10, 2026

#Importing modules
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as integ
import time

#Problem 1a

#Bisection method
def f(x, a):
    return x**2 - a
    #Defines the test case x**2 = a as f(x) = x**2 - a to easily find the root when f(x) = 0 (when x**2 = a)

def bisection(function, a, d, e):
    #Function that does the bisection method on a given function with a starting value (a = 2.0 here) and the interval (d,e) it is on
    iterations = []
    #Creating a set of iterations to see how many attempts it takes to find the root

    if function(d, a) == 0:
        return d, np.array(iterations)
    if function(e, a) == 0:
        return e, np.array(iterations)
    #checks if the root is at the endpoints (otherwise code will break when M = 0 in problem 2)
    
    while (e - d) / 2.0 > 1e-15:
        #Keep guessing until the guess is within 1e-15 (machine error tolerance) of the actual answer, and so is basically going until you find the answer
        c = 0.5*(d+e)
        #c in the bisection method is in the direct middle of the interval
        iterations.append(c)
        #Add the latest guess to the set of guesses

        if function(c, a) == 0: #if x**2 = a, return the c that makes that possible (and the set of guesses until that c is reached)
            return c, np.array(iterations)
        elif function(c, a) > 0: #if x**2 > a, set the upper limit of the interval to the previous guess and try again
            e = c
        elif function(c, a) < 0: #if x**2 < a, set the lower limit of the interval to the previous guess and try again 
            d = c

    return c, np.array(iterations) #return the root found and the array of guesses until that root was found

a = 2.0 #Given
lower = 0 #Lower limit: x cannot be less than 0 because quadratic 
upper = max(1.0, a) #square of a decimal is smaller (e.g. 0.5^2 = 0.25); this ensures upper bound is larger than sqrt(a) if a is a decimal
roots, bisection_iterations = bisection(f, a, lower, upper) #calls bisection method on the root for the given a across this interval
print(f"Here is the positive root! x = {roots:.4f}")

#Newton-Raphson method
def deriv_f(x, a):
    return 2*x #Just the derivative of x**2 - a w.r.t. x

def newton_raphson(function, deriv, x, a, d, e):
    counts = [] #Sets up an array to measure the number of iterations until the root is found (useful for plotting)

    if function(d, a) == 0: #Same logic as above, checking if root is at endpoints
        return d, np.array(counts)
    if function(e, a) == 0:
        return e, np.array(counts)
    
    if function(d, a) * function(e, a) >= 0: #Bracketing, confirming a root actually exists in (d,e) 
        return None, np.array(counts) #If the sign is the same, do not do the test
    
    while True:
        ratio = function(x, a) / deriv(x, a) #Newton-Raphson step size

        if function(x, a) == 0:
            return x, np.array(counts) #Here is just finding the root 
        if function(d, a) * function(x, a) < 0: #Opposite signs of d and x 
            e = x #Set the guess x to the upper limit
        else: #Same signs of d and x
            d = x #Set the guess x to the lower limit 
            
        x_new = x - ratio #Define a new x to do the Newton-Raphson method on

        if d < x_new < e: #If this new x is in the interval, set the guess x to that new x 
            x = x_new
        else:
            x = 0.5 * (d + e) #Set an arbitrary definition as being the middle of the interval (d,e)

        counts.append(x) #Add this iteration to the counts list

        if (e - d) / 2.0 < 1e-15 or abs(ratio) < 1e-15:
            #if the interval or bracket is now very small, smaller than the machine error tolerance, you have found your root 
            return x, np.array(counts)

starting = 1.0
a = 2.0
lower = 0
upper = max(1.0, a)
#This part is all the same from the bisection method
roots2, nr_counts = newton_raphson(f, deriv_f, starting, a, lower, upper)
print(f"Here are the roots! x = {roots2:.4f}")
    

#Problem 1b, M = 1.5 and e = 0.5
def kepler(E, a):
    eccentricity, M = a #Wrapping two parameters into the "a" I use in the bisection and NR methods
    return E - eccentricity*np.sin(E) - M #Rewriting Kepler function to find the root easily 

def kepler_derivE(E, a):
    eccentricity, M = a
    return 1 - eccentricity*np.cos(E) #Derivative of Kepler function w.r.t. E

M = 1.5
eccentricity = 0.5
a = (eccentricity, M)
lower = 0
upper = 2*np.pi
starting = 1.0 #Some random guess starting value 
 
#Bisection method
kepler_roots, kepler_iterations = bisection(kepler, a, lower, upper)
print(f"Here is the Kepler root for the bisection method: E = {kepler_roots:.4f}")

#Newton_Raphson method
kepler_nr, nr_iterations = newton_raphson(kepler, kepler_derivE, starting, a, lower, upper)
print(f"Here is the Kepler root for the Newton-Raphson method: E = {kepler_nr:.4f}")

#Problem 1b, M = 1.5 and e = 0.9
eccentricity2 = 0.9
a = (eccentricity2, M)

#Bisection
kepler_roots2, counts_bi = bisection(kepler, a, lower, upper)
print(f"Here is the Kepler root for the bisection method with the updated e = 0.9: E = {kepler_roots2:.4f}")

#Newton-Raphson method
kepler_nr2, counts_nr = newton_raphson(kepler, kepler_derivE, starting, a, lower, upper)
print(f"Here is the Kepler root for the Newton-Raphson method with the updated e = 0.9: E = {kepler_nr2:.4f}")

#Plotting errors

#1a Bisection
bi1a = np.arange(1, len(bisection_iterations) + 1) #Array of total number of steps taken to plot on x-axis
error_bisect1a = np.abs(bisection_iterations - roots) #Error is difference in guess from actual value 
plt.plot(bi1a, np.log(error_bisect1a + 1e-16))
plt.xlabel("Iteration")
plt.ylabel("log of error")
plt.title("Errors for Bisection Method for x^2 = a")
plt.show()

#1a N-R -- everything else below follows from the 1a bisection part
nr1a = np.arange(1, len(nr_counts) + 1)
error_nr1a = np.abs(nr_counts - roots2)
plt.plot(nr1a, np.log(error_nr1a + 1e-16))
plt.xlabel("Iteration")
plt.ylabel("log of error")
plt.title("Errors for Newton-Raphson Method for x^2 = a")
plt.show()

#1b Bisection
bi1b = np.arange(1, len(kepler_iterations) + 1)
error_bisect1b = np.abs(kepler_iterations - kepler_roots)
plt.plot(bi1b, np.log(error_bisect1b + 1e-16))
plt.xlabel("Iteration")
plt.ylabel("log of error")
plt.title("Errors for Bisection Method for Kepler")
plt.show()

#1b N-R
nr1b = np.arange(1, len(nr_iterations) + 1)
error_nr1b = np.abs(nr_iterations - kepler_nr)
plt.plot(nr1b, np.log(error_nr1b + 1e-16))
plt.xlabel("Iteration")
plt.ylabel("log of error")
plt.title("Errors for Newton-Raphson Method for Kepler")
plt.show()

#1b Bisection e = 0.9
bi1b_2 = np.arange(1, len(counts_bi) + 1)
error_bisect = np.abs(counts_bi - kepler_roots2)
plt.plot(bi1b_2, np.log(error_bisect + 1e-16))
plt.xlabel("Iteration")
plt.ylabel("log of error")
plt.title("Errors for Bisection Method for Kepler, e = 0.9")
plt.show()

#1b N-R e = 0.9
nr1b_2 = np.arange(1, len(counts_nr) + 1)
error_nr = np.abs(counts_nr - kepler_nr2)
plt.plot(nr1b_2, np.log(error_nr + 1e-16))
plt.xlabel("Iteration")
plt.ylabel("log of error")
plt.title("Errors for Newton-Raphson Method for Kepler, e = 0.9")
plt.show()
    
#Problem 2
eccentric = 0.9
M_values = np.linspace(0, 2*np.pi, 10000) #Defines set of M, 10000 values from 0 to 2 pi 
a = (eccentric, M_values)
lower = 0
upper = 2*np.pi

#Bisection method
bisection_start = time.time() #Starts the clock
roots = []

for M in M_values: #For each M value in this interval
    a = (eccentric, M)
    bisection_root = bisection(kepler, a, lower, upper) #Finds the root for each M value 
    roots.append(bisection_root) #Adds each root to the set of roots for each M value
    
bisection_end = time.time()
bisection_time = bisection_end - bisection_start #Ends the clock and finds the time
print(f"Here is the time for the bisection method: {bisection_time:.4f} s")

#NR method
nr_start = time.time()
starting = 1.0
roots_nr = []

for M in M_values:
    a = (eccentric, M)
    starting = M
    nr_root, counting = newton_raphson(kepler, kepler_derivE, starting, a, lower, upper) 
    roots_nr.append(nr_root)
    
nr_end = time.time()
nr_time = nr_end - nr_start
print(f"Here is the time for the Newton-Raphson method: {nr_time:.4f} s")
#This NR method works the exact same way as the bisection method immediately above, just doing the nr function instead of bisection function


#Problem 3
omega_M = 0.321
omega_R = 5.5e-5
omega_lambda = 0.679
omega_K = -0.058

def H(b):
    return np.sqrt((8/3 * np.pi) * (omega_M/(b**3) + omega_R/(b**4) + omega_lambda + omega_K/(b**2)))
    #Just rewriting H**2(a) 

def integrand(b):
    return 1/(b*H(b)) #The thing being integrated

def func(a, t):
    solution, error = integ.quad(integrand, 0, a) #integrating the integrand
    return t - solution #Finding the function, since t = integral and t - integral = 0, in the same logic as previous

def deriv_t(a, t):
    return -1/(a*H(a)) #By the FTC, taking the derivative of the integral is just getting the integrand again (negative because of derivative rules)

lower = 1e-15 #Some random really low lower limit
upper = 2.0 #A high upper limit
starting = 0.5
t = np.linspace(0, .33, 100) #Defining t, 100 values from 0 to 0.33 
a_values = []

for t_value in t:
    if t_value == 0:
        a_values.append(0)
    else:
        omega_solver, steps = newton_raphson(func, deriv_t, starting, t_value, lower, upper)
        a_values.append(omega_solver)
#Goes through each time value, and wherever t is not 0 (where a = 0) to avoid divide by zero errors, calculates NR method roots
#Then for each root it adds to the set of roots that match up with each value in the time array

print(f"Here is the root at t = 0.33: {a_values[-1]:.4f}") #finds the latest root at the end of the time interval at t = 0.33 

#Plotting
plt.plot(t, a_values)
plt.xlabel("Time")
plt.ylabel("a")
plt.show()

        
