#Akhila Anya Pisupati
#ASTR 427 HW 4
#November 29, 2026

#Importing modules
import numpy as np
from scipy.optimize import minimize

#Problem 1
def density(height, h_thin, h_thick, p_thin, p_thick):
    #Created a density function based on height as given with the four free parameters, h_thin/thick and p_thin/thick 
    value = p_thin * ((1/np.cosh(height/h_thin)) ** 2) + p_thick * ((1/np.cosh(height/h_thick)) ** 2) #Given from the assignment
    return value  
    #There is no hyperbolic secant function in numpy, so I utilized the sech(x) = 1/cosh(x) identity 
    
file = input("please enter the directory of where your data file is located: ") #Custom file input so it is not hardcoded
data = np.loadtxt(file, delimiter = ',')
heights = data[:,0] #first column of the given file
densities = data[:,1] #second column of the given file
#Loading the file and separating each column into an array for easy calling in the function


def least_squares(guesses, heights, densities): #Defining a least squares error (as given) based on the data 
    h_thin, h_thick, p_thin, p_thick = guesses #Set of initial guesses for each free parameter
    function = density(heights, h_thin, h_thick, p_thin, p_thick) #Calling the density function above to pass into the least-squares (as the predicted values from the model)
    error = np.sum((densities - function) ** 2) #Given this from the assignment
    return error

init_guess = [100, 500, 0.004, 0.003] #Set of initial guesses for each free parameter (looked at bounds of data)

h_thin_bounds = (1e-5, None) 
h_thick_bounds = (1e-5, None)
#not zero to avoid a divide by zero error but sufficiently small
p_thin_bounds = (0, None)
p_thick_bounds = (0, None)

fit = minimize(least_squares, init_guess, args = (heights, densities), method = 'Powell', bounds = (h_thin_bounds, h_thick_bounds, p_thin_bounds, p_thick_bounds), tol = 1e-10)
#Actually fitting the data using scipy.optimize.minimize/the Powell method (as given) and the necessary arguments from the documentation
#I had to mess with the tolerance a bit so that cosh(x) did not overflow
print("-------------------")
print("Problem 1")
print("-------------------")
print(f"The h_thin is: {fit.x[0]:.4f} pc")
print(f"The h_thick is: {fit.x[1]:.4f} pc")
print(f"The p_thin is: {fit.x[2]:.4f} pc^-3")
print(f"The p_thick is: {fit.x[3]:.4f} pc^-3")

#Problem 2
#Given free parameters
p_thick = 0.003
h_thick = 800

h_thick_bounds2 = (h_thick, h_thick) #Fixed
p_thick_bounds2 = (p_thick, p_thick) #Fixed

init_guess2 = [100, h_thick, 0.005, p_thick] #Initial guess using the given free parameters
fit2 = minimize(least_squares, init_guess2, args = (heights, densities), method = 'Powell', bounds = (h_thin_bounds, h_thick_bounds2, p_thin_bounds, p_thick_bounds2), tol = 1e-6)
print("-------------------")
print("Problem 2")
print("-------------------")
print(f"The h_thin is: {fit2.x[0]:.5f} pc")
print(f"You already know the h_thick, it's fixed at {fit2.x[1]:.5f} pc")
print(f"The p_thin is: {fit2.x[2]:.5f} pc^-3")
print(f"You already know the p_thick, it's fixed at {fit2.x[3]:.5f} pc")
#Pretty much the same as problem 1 but fixing p_thick and h_thick so they are not calculated in the fit, in the initial guess and the bounds too are fixed
#Tolerance is fairly big so that cosh(x) does not get too big and overflow
