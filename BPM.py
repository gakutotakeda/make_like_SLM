import numpy as np
import math
import pandas as pd
from math import gamma
from math import ceil
from scipy import signal, interpolate
from scipy.special import jv


##deal with tukey error
def tukey_window(M, alpha=0.1):
    """Tukey window implementation."""
    n = np.arange(M)
    width = int(alpha * (M - 1) / 2)
    
    w = np.ones(M)
    if width > 0:
        taper = 0.5 * (1 + np.cos(np.pi * (n[:width] / width - 1)))
        w[:width] = taper
        w[-width:] = taper[::-1]
    
    return w

def execute_BPM(n_model):

    #############################
    beam_type = 'gaussian'    
    #############################

     #model parameter#
    dx     = 0.1333e-6              #x-resolution[m]
    dy     = 0.1333e-6            #y-resolution[m]
    dz     = 0.1333e-6              #z-resolution[m]

    x_size = 50e-6             #x-size[m]
    y_size = 50e-6            #y-size[m]
    z_size = 2000e-6             #z-size[m]

    Nx = round(x_size/dx, 5)
    Ny = round(y_size/dy, 5)
    Nz = round(z_size/dz, 5)

    x_max = x_size/2
    y_max = y_size/2 

    x = np.arange(-x_max, x_max, dx)
    y = np.arange(-y_max, y_max, dy)

    dkx = math.pi/x_max*(Nx-1)/Nx
    dky = math.pi/y_max*(Ny-1)/Ny

    kx  = np.arange(-Nx/2-0.5, Nx/2-0.5)*dkx
    ky  = np.arange(-Ny/2-0.5, Ny/2-0.5)*dky

    xx, yy   = np.meshgrid(x, y)
    rr       = np.sqrt(xx**2 + yy**2)

    kyy, kxx = np.meshgrid(kx, ky)
    krr      = np.sqrt(kxx**2 + kyy**2)

    #model mean refractive index
    n0 = np.sum(n_model)/int(Nx*Ny*Nz)
    delta_n = n_model - n0

    #Tukey window
    w1 = tukey_window(x.shape[0], 0.1)
    f  = interpolate.interp1d(x, w1, kind='linear', bounds_error=False, fill_value='extrapolate')     #補完方法(外挿：処理のとこ不明)
    item = rr.reshape(rr.shape[0]*rr.shape[1], 1)
    W = f(item).reshape(rr.shape[0], rr.shape[1])
    W = np.nan_to_num(W, nan=0)    

    #Guard Band
    guard = np.ones((int(Nx), int(Ny)))
    guard = np.where(krr>=0.999*dkx*Nx/2, 0, 1)

    #Beam propagation
    zi_list = [-100e-6]


    for i in range(0, len(zi_list)):
        zi = zi_list[i]

        #Beam Related
        w0     = 1.2e-6             #beam waist (Gaussian)
        wlen   = 0.623e-6
        k0 = round(2*math.pi/wlen, 5)
        alpha  = 6.0                #bessel angle

        zr = (np.pi*w0**2) / wlen
        qz = zi + 1j*zr

        if beam_type == 'gaussian':
            fz = 1 / np.sqrt(qz) * np.exp(-1j*k0*n0*((np.abs(rr))**2 /(2*qz)))
        elif beam_type == 'bessel':
            fz = 1*jv(0, k0*rr*math.sin(math.radians(alpha))) * np.exp(1j*k0*zi*math.cos(math.radians(alpha)))
        else:
            print('Error : not a valid beam type')


        nz_lst = np.round(z_size/dz+1)
        Output = np.zeros((int(Ny), int(Nx), int(nz_lst)), )
        Output[:, :, 0] = np.abs(fz)**2
        Fz   = np.fft.ifftshift(np.fft.ifft2(np.fft.ifftshift(fz)))
        D    = np.exp(1j*(krr**2) / (2*k0*n0)*dz)
        Fz_D = Fz*D
        fz = np.fft.fftshift(np.fft.fft2(np.fft.fftshift(Fz_D*guard)))     


        for l in range(1, int(Nz)):

            center_ind = (n_model.shape[0]-1)//2
            N    = delta_n[center_ind-(rr.shape[0]-1)//2 : center_ind+(rr.shape[0])//2+1, :, l]
            fz_N = fz * np.exp(-1j*N*k0*dz)
            Fz   = np.fft.ifftshift(np.fft.ifft2(np.fft.ifftshift(fz_N)))
            Fz_D = Fz*D
            fz   = np.fft.fftshift(np.fft.fft2(np.fft.fftshift(Fz_D*guard)))
            Output[:, :, l] = np.abs(fz)**2

        Output_last = Output[:,:,255]

    return Output_last