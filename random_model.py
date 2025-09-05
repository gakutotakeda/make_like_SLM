import numpy as np
import random


def make_model(num_sphere):

    #model parameter#
    dx     = 0.0390625e-6              #x-resolution[m]
    dy     = 0.0390625e-6              #y-resolution[m]
    dz     = 0.0390625e-6              #z-resolution[m]

    x_size = 100e-6             #x-size[m]
    y_size = 100e-6            #y-size[m]
    z_size = 100e-6             #z-size[m]

    Nx = round(x_size/dx, 5)
    Ny = round(y_size/dy, 5)
    Nz = round(z_size/dz, 5)

    n = np.zeros((int(Nx),int(Ny),int(Nz)))

    #CORE PARAMETER#
    ##########################################################################
    r_cell = 4
    qty = num_sphere       
    ##########################################################################


    #generating random points for spheres 
    radius = r_cell*2                         #distance between center points of cells
    rangeXu = (-50+r_cell, 50-r_cell)         #random points from range (tissue model x:(-50,50)um so we make room so that point will stay inside tissue model)
    rangeYu = (-50+r_cell, 50-r_cell)
    rangeZu = (0+r_cell, 100-r_cell)


    #prepare margin to prevent duplicate
    deltas = set()
    for xu in range(-radius, radius+1):
        for yu in range(-radius, radius+1):
            for zu in range(-radius, radius+1):
                if xu*xu + yu*yu + zu*zu <= radius*radius:
                    deltas.add((xu,yu,zu))


    randPoints = []
    excluded = set()


    #make cells center
    i = 0
    while i<qty:

        xu = random.randrange(*rangeXu)
        yu = random.randrange(*rangeYu)
        zu = random.randrange(*rangeZu)
        if (xu,yu,zu) in excluded: continue
        randPoints.append((xu,yu,zu))
        excluded.update((xu+dxu, yu+dyu, zu+dzu) for (dxu,dyu,dzu) in deltas)
        i += 1


    #drawing cells
    for point in randPoints:
        x, y, z = np.ogrid[:256,:256,:256]
        mask = ((x - ((256/100)*point[0]+128))**2 + 
                (y - ((256/100)*point[1]+128))**2 + 
                (z - ((256/100)*point[2]))**2 <= (r_cell*1e-6/dx)**2)
        n[mask] = 1


    def set_refractive(v):
        if v == 0:
            return 1.33
        elif v == 1:
            return 1.46 

    model = np.vectorize(set_refractive)(n).astype(float)

    return model, randPoints