import numpy as np
import random


def make_model_from_points(sim_trial):

    #model parameter#
    dx = 0.1333e-6  # voxel size [m]
    dy = 0.1333e-6
    dz = 0.1333e-6

    x_size = dx * 376  # 50 µm
    y_size = dy * 376
    z_size = dz * 7500  # 1 mm

    Nx = round(x_size/dx, 5)
    Ny = round(y_size/dy, 5)
    Nz = round(z_size/dz, 5)

    n = np.zeros((int(Nx),int(Ny),int(Nz)))

    #CORE PARAMETER#
    ##########################################################################
    r_cell = 0.2    
    ##########################################################################

    randPoints = np.load(f"model_points/random/random_{sim_trial}.npy")

    #drawing cells
    for point in randPoints:
        x, y, z = np.ogrid[:int(Nx), :int(Ny), :int(Nz)]
        mask = ((x - ((Nx/100)*point[0] + Nx/2))**2 +
                (y - ((Ny/100)*point[1] + Ny/2))**2 +
                (z - ((Nz/100)*point[2]))**2 <= (r_cell*1e-6/dx)**2)
        n[mask] = 1


    def set_refractive(v):
        if v == 0:
            return 1.33
        elif v == 1:
            return 1.46

    model = np.vectorize(set_refractive)(n).astype(float)

    return model