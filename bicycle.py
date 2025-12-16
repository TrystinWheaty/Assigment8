import numpy as np
from matplotlib import pyplot as pp

#Given
v_0 = 4
m = 70
P = 400
dt = 0.1
t_f = 200
C = 0.9
A = 0.33
p = 1.225 #kg/m^2
n = 2e-5
h = 2*m

#Making Arrays
t = np.arange(0, t_f + dt, dt)
v = np.zeros_like(t)
v[0] = v_0

#Drag Force
def Fdrag(v):
    return -0.5*C*p*A*(v**2)

def FdragV(v):
    return -n*A*(v/h)

#Euler 
for i in range(len(t)-1):
    FP = P / v[i]
    Fnet = FP + Fdrag(v[i]) + FdragV(v[i])
    a = Fnet / m
    v[i+1] = v[i] + a*dt
    
pp.figure()
pp.plot(t,v)
pp.xlabel("Time t (s)")
pp.ylabel("Velocity v (m/s)")
pp.title ("Cycling With Drag")
pp.grid(True)
pp.show()