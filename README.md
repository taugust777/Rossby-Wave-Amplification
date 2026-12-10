## Overview

In early January of 2020, a well-documented Rossby wave amplification event occurred across much of the United States and Europe.  These Rossby wave amplification events are known for having a major impact on both the structure and evolution of the midlatitude jet stream.  The alteration of this midlatitude jet stream serves as the impetus for surface-level lows and storm development.  Surface-level lows typically form downstream of Rossby wave troughs.  As air in the upper atmosphere exits a trough, it diverges, which pulls air from the surface upward, lowering the surface pressure.  The large frontal storm system that passed through the southeastern United States on January 3rd and January 4th was a direct result of this Rossby wave amplification event.  This repository contains code as well as an analysis of 500mb geopotential heights, winds, and vorticity, providing details on the key features of this amplification event’s effect on the jet stream and showing how the strong frontal passage developed on January 3rd and January 4th. The code in this repository is organized as follows:
1. The script "GH_W_V.py" contains code that loads the necessary data and plots the geopotential height contours, u and v wind components as arrows, and shaded vorticity values
2. The script "Hovmoller.py" contains code that loads the necessary data and plots the 500 hPa geopotential height with time on the x-axis and date on the y-axis (i.e., a Hovmoller plot)
3. The script "Functions.py" loads the necessary functions needed for running "GH_W_V.py" and "Hovmoller.py"

## Data

All data retrieved for this event were obtained from the “Copernicus Climate Data Store” from the “ERA5 hourly data on pressure levels” product.  The variables obtained include geopotential, zonal winds, meridional winds, and temperature, all for the 500mb pressure level (see "Data" folder for details).  The timeframe chosen was January 2nd, 2020, at 00 UTC to January 5th, 2020, at 18 UTC; However, for this study, the period from January 3rd at 00 UTC to January 4th at 00 UTC is of particular interest.

## Variables

The geopotential ($\Phi$) data obtained from this archive provide a challenge in mapping the structure of the troughs and ridges associated with this event. To get a better and clearer picture of trough and ridge amplification, geopotential heights (Z) can be utilized. This is a simple calculation:

$$
Z = \frac{\Phi}{g}
$$

where g is the acceleration due to gravity.  Utilizing geopotential heights allows for better tracking of trough and ridge amplification.  Higher geopotential heights are representative of ridges, or warm air pushing northward, while lower geopotential heights are representative of troughs or colder air pushing southward.  These contours can become very deep and oriented almost north-south, which signifies Rossby wave amplification.  In addition, wind speeds are important as they help provide both the location and strength of the jet
stream.  The entrance and exit of the “jet streaks,” or maximum wind speeds, play a crucial role in forcing vertical motion, which is what creates the surface lows or highs associated with these jet stream amplifications.  Finally, vorticity allows for diagnosis of spin and vertical motion in the atmosphere.  For synoptic-scale events like this one, the vertical component of the vorticity is the primary focus:

$$
\zeta = \frac{\partial v}{\partial x} - \frac{\partial u}{\partial y}
$$

where u and v are the zonal and meridional components of the wind, respectively.  Positive vorticity is commonly found in troughs, which leads to rising air and thus the formation of clouds and potentially storms, while negative vorticity is found in ridges and signifies sinking motion or clearer weather conditions.

## Results


