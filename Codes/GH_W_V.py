#Tim August

#Import my module of functions
import Final_Functions

#Import other stuff needed
import xarray as xr
import numpy as np
import pandas as pd
import importlib
importlib.reload(Final_Functions)

#Open the dataset
ds = xr.open_dataset("Your_File_Path")
#print(ds)

#Get time
ds_t = ds.isel(valid_time = 8, pressure_level = 0) #Time for this can be 0-7.  There are 8 times.  0-4 are used here
                                                   #Only one pressure level though -> 500 hpa
print(ds.valid_time)


#Variables
u = ds_t["u"].values
v = ds_t["v"].values
lat = ds_t["latitude"].values
lon = ds_t["longitude"].values


#Functions
z = ds_t["z"].values
z_t = Final_Functions.Geopotential(z)

zeta = Final_Functions.Vorticity(u, v, lat, lon)

#Get the time to show up on the title  
time = pd.to_datetime(ds.valid_time.values[8]) 
time_str = time.strftime("%Y-%m-%d %HZ")

#Plot function here
Final_Functions.plot_stuff(lon, lat, u, v, z_t, zeta, time_str)
