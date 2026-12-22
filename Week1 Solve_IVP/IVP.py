# purpose of this file is to plot concentration profile for an adsorption process using the IVP solver 
#import numpy as np; matplotlib.pyplot as plt; from scipy.integrate import solve_ivp
import numpy as np
import matplotlib.pyplot as plt 
from scipy.integrate import solve_ivp as sivp

#designating the parameters for the adsorption process
k= 0.1 #adsorption rate (1/min)
qsat= 3.33 #equilibrium loading (Wsat) (mg/g)
#-- this is usually derived from the langmuir isotherm q*= qmax *(K*C)/(1+K*C) where qmax is the maximum adsorption capacity, K is the Langmuir constant, and C is the concentration of the adsorbate in solution

#setting up the function 
def adsorption(t,q): 
    qdot=k*(qsat-q) #rate of change of loading with respect to time is correlated to the mass transfer rate and difference between equilibrium rate and current q 
    return qdot

#utilizing solve_ivp to solve the IVP for the adsorption process
sol=sivp(adsorption,[0,60],[0],'RK45',t_eval=np.linspace(0,60,100)) 

plt.plot(sol.t,sol.y[0]) #plotting the loading profile over time
plt.plot(sol.t, qsat*(1-np.exp(-k*sol.t)), '--') #plotting analytical solution for comparison
plt.xlabel('Time (min)')
plt.ylabel('Loading (mg/g)')
plt.title('Adsorption Process')
plt.show()
