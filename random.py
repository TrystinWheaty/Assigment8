import numpy as np
from matplotlib import pyplot as pp

pos_i = 0
n = int(input("Number of Steps:"))
walks = 500

AllPositions = []
x_n = []
x2_n =[]

#Running the program for each walk
for i in range(walks):
    StepDirection = np.random.choice([-1,1], n)
    Position = [pos_i]

    for i in range(n):
        Position.append(Position[-1] + StepDirection[i])
    
    AllPositions.append(Position)
    
AllPositions = np.array(AllPositions)

for i in range(n-1):
    x_n.append(np.mean(AllPositions[:,i]))
    x2_n.append((np.mean(AllPositions[:,i]))**2)

pp.plot(x2_n)
pp.xlabel('Step Number')
pp.ylabel('Mean Displacment Squared')
pp.title('Mean Displacement Squared for 500 Walkers')
pp.show()