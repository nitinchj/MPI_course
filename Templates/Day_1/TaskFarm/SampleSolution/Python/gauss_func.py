import math

nsize = 14000
stepsize = 0.0002

def gauss():

    integral = 0.0

    for i in range(nsize):
        xpos = float(i) * stepsize
        for j in range (i+1, nsize):
            ypos = float(j) * stepsize
            xvecSquare = xpos * xpos + ypos * ypos
            integral += math.exp(-xvecSquare) * stepsize * stepsize

    integral *= 8.0

    print("Pi^2 = {:.5f} for n: {} and stepsize: {:.6f}".format(integral, 
    nsize, stepsize))        