#Tim August
#Import packages needed

import xarray as xr
import matplotlib.pyplot as plt
import numpy as np

#Open dataset
ds = xr.open_dataset("Your_File_Path")
#print(ds)
#print(ds.valid_time)

lon = ds["longitude"].values
#print(lon)
#lon_rad = np.deg2rad(lon)

time = ds["valid_time"].values
#print(time)


z_h = ds["z"].isel(pressure_level = 0) / 9.81
#print(z)

#Average over latitude here
#Picking between 30 and 60 cause thats the most prominent part on the plots
z_vals = z_h.sel(latitude = slice(60, 30))

z_plot = z_vals.mean(dim = "latitude")

#Plot for it
plt.contourf(lon, time, z_plot, cmap = "RdBu_r")

plt.xlabel("Longitude")
plt.ylabel("Time")
plt.title("500 hPa Geopotential Height: Hovmoller Plot")

cbar = plt.colorbar(label = "Geopotential Height (m)")
#cbar.ax.invert_yaxis()

plt.show()
