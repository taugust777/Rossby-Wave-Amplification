#Tim August

import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import pandas as pd



def Geopotential(z):

    """This converts the geopotential data to geopotential height by dividing by gravity"""
    
    g = 9.81
    return z / g



def Vorticity(u, v, lat, lon):

    """This is to get the vorticity.  It is shaded on the plots.  First, the data is converted from degrees to radians
        Then we take the gradient and meshgrid it together, and then vorticity can be computed as dv_dx - du_dy"""

    #Earth radius
    r = 6378e3

    #Need radians
    lat_rad = np.deg2rad(lat)
    lon_rad = np.deg2rad(lon)

    #Gradient for change
    dlat = np.gradient(lat_rad)
    dlon = np.gradient(lon_rad)

    #2D grids
    lat2d, lon2d = np.meshgrid(lat_rad, lon_rad, indexing = "ij")

    #Compute it
    dy = dlat[:, None] * r
    dx = dlon[None, :] * r * np.cos(lat2d)

    dv = np.gradient(v, axis = 0)
    du = np.gradient(u, axis = 1)

    return (dv / dy) - (du / dx)



def plot_stuff(lon, lat, u, v, z_t, zeta, time_str):

    """This is the function that plots the output for the first two plots.  It has the vorticity shaded. 
        Geopotential height contours are contoured and labeled.  Wind arrows are also on there as well"""

    #For wind arrow spacing
    space = 10

    fig = plt.figure(figsize = (8, 6))
    ax = plt.axes(projection = ccrs.PlateCarree())

    #Features
    ax.coastlines()
    ax.gridlines(draw_labels = True)

    #Extent of graph/map
    ax.set_extent([-130, -60, 20, 70], crs = ccrs.PlateCarree())

    lon2d, lat2d = np.meshgrid(lon, lat)

    #Geopotential heights
    geo = ax.contour(lon2d, lat2d, z_t, colors = "black", transform = ccrs.PlateCarree())
    ax.clabel(geo, inline = True)

    #Vorticity
    vmax = .0004 
    vmin = -.0004
    
    pcm = ax.pcolormesh(lon2d, lat2d, zeta, cmap = "Spectral_r", vmin = vmin, vmax = vmax, transform = ccrs.PlateCarree())

    #Wind
    ax.quiver(lon2d[::space, ::space], lat2d[::space, ::space], u[::space, ::space], v[::space, ::space], transform = ccrs.PlateCarree())

    #For the colorbar
    cbar = fig.colorbar(pcm, pad = 0.1, fraction = 0.0315)
    cbar.set_label("Vorticity (/s)")

    #Display it
    plt.title(f"500 hPa Geopotential Height & Wind: {time_str}")
    plt.tight_layout()
    plt.show()

