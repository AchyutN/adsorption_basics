#import numpy, scipy, matplotlib 
import numpy as np 
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt 

#define constants 
k=0.1 #adsorption rate constant (1/min)
epsilon=0.3 #void fraction of the bed 
Uo= 5 #superficial velocity (m/min)
Wmax= 10 #maximum loading (mg/g)
K= 1.5 #langmuir constant (m^3/mg)
rho= 200 #density of bed (g/m^3)
Co= 100 #initial concentration (mg/m^3)
l= 20 #length of the bed (m)
#defining a function that defines dw/dt dC/dt and dc/dx 
def model(t,y):
    C, W = y #unpacking the C and W values from the input array
    Wsat= Wmax *K*C/(1+K*C) #saturation loading 
    dW_dt=k*(Wsat-W) #rate of change of loading 
    dC_dx= (C-Co)/l #rate of change of concentration along the bed
    dC_dt= -Uo*dC_dx/epsilon-dW_dt*rho/epsilon #rate of change of concentration in time
    return [dC_dt,dW_dt]

#implement solve_ivp to solve the system of equations
sol= solve_ivp(model,[0,300],[0,0], t_eval=np.linspace(0,300,100), method='BDF') #solving the system of equations using BDF method

plt.subplots(1,1,figsize=(10,6))
plt.plot(sol.t,sol.y[0],label='Concentration (mg/m^3)') #plotting concentration profile over time
plt.plot(sol.t,sol.y[1],label='Loading (mg/g)') #plotting loading profile over time
plt.xlabel('Time (min)')

plt.legend()
plt.show()