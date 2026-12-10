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

Surface analysis for January 3rd, 2020, at 00 UTC shows a strong frontal passage moving through the southeastern part of the United States (figure below).  This frontal system is associated with a low-pressure system bringing heavy rainfall.

![Surface analysis/radar composite map for 00 UTC January 3rd, 2020.  A strong low-pressure system is centered of the southeastern United States, associated with heavy rainfall](/Figures/Surface1_03.png)

An overlay of 500mb geopotential heights, winds, and vorticity is shown in the figure below.  Several key features are noticeable in this setup.  First, the strong trough centered over Texas is indicative of colder air pushing southward, which is verified by the surface map above, where a cold front is seen moving over Texas associated with the system.  The strongest wind vectors in the figure below are seen coming off the trough over the main area of the storm.  These “jet streaks” indicate the strong vertical motion for this storm system.  Smaller pockets of positive vorticity are evident; however, along the ridge, negative values are prevalent, which indicates this storm is beginning to weaken.

![500mb Geopotential height values (in m), 500mb wind vectors (arrows; m/s), and 500 mb vorticity values (shaded; /s) for 00 UTC on January 3rd, 2020.  These features show a clearly defined trough over Texas pushing east.](/Figures/GH_W_V_1_03.png)

Surface analysis for January 4th, 2020, at 00 UTC supports the notion of a weakening system, as seen in the previous figure with the negative vorticity values.  The system has propagated further east and is noticeably more disorganized and beginning to weaken.  A strong low pressure is still present along with the cold front as well as seen in the previous analysis.

![Surface analysis/radar composite map for 00 UTC January 4th, 2020.  A low-pressure system is still evident, although now slightly more disorganized](/Figures/Surface1_04.png)

The figure below shows the overlay of 500mb geopotential heights, winds, and vorticity for January 4th, 2020, at 00 UTC.  Upon analysis, a clear trough is still present and has shifted further to the east; however, it is now associated with strong negative vorticity values.  This further demonstrates the weakening of this system.  Wind values are also not as strong as they were previously, indicating weaker vertical motion, which is also a contributing factor to the weakening of this system.

![500mb Geopotential height values (in m), 500mb wind vectors (arrows; m/s), and 500 mb vorticity values (shaded; /s) for 00 UTC on January 4th, 2020](/Figures/GH_W_V_1_04.png)

Using upper-level data allows us to better track the Rossby wave amplification of the jet stream as was present in this event.  The strong trough in eastern Texas brought colder air towards the south, which was accompanied by strong upper-level winds leading to vertical motion.  This then led to the formation of a strong low-pressure system for the line of storms seen on January 3rd and January 4th. To better understand the full impacts of this amplification event and how it led to the formation of a strong storm system, a Hovmoller plot is utilized and shown below.  Hovmöller plots track the jet stream amplification by mapping time vs. longitude to help visualize the Rossby wave movement and intensification.  Looking at the plot for January 3rd, 2020, it is seen that out west high geopotential values are present, which signifies a ridge.  Also, lower values of geopotential are seen from the 110 to 90-degree longitude, which indicate a trough.  Shifting focus now to January 4th, 2020, at 00 UTC, again it is clear that there are higher geopotential height values present out towards the west.  These values, however, extend further to the east, which represents the eastward propagation of Rossby waves.  Lower values of geopotential height are indicated from the 100 to 80-degree longitude, which is associated with the trough.  This is also shifted further east along with the storm motion, again capturing the eastward propagation of Rossby waves. 

![Hovmöller plot with longitude on the x-axis and time on the y-axis.  The shading represents geopotential height in meters.  The diagonal structure shows the downstream propagation of the Rossby waves.  Typically, meridional velocity is also included; however, for the analysis in this study, geopotential heights are adequate](/Figures/Hovmoller.png)

The beginning days of January in 2020 brought about a Rossby wave amplification event, which played a role in both the structure and evolution of the midlatitude jet stream.  The alteration of this jet stream set up a storm event along the southeastern portion of the United States.  This frontal passage could be adequately tracked with the use of 500mb geopotential heights, winds, and vorticity.  This overlay provides details on the key features of this amplification event’s effect on the jet stream and shows how the strong frontal passage developed on January 3rd and January 4th.

## Other Ideas
1. Analysis is not just limited to this event.  This code can be adapted for other dates and events
2. Other variables can also easily be incorporated into the coding workflow

## References for Use
1. Alex DeCaria. (2021). ESCI 342 lesson 12: Vorticity. Millersville University Vorticity Notes

2. European Centre for Medium-Range Weather Forecasts. (2026). Copernicus Climate Data Store (CDS). Copernicus Climate Data Store

3. Geoffrey K. Vallis. (2017). Atmospheric and oceanic fluid dynamics: Fundamentals and largescale circulation (2nd ed.). Cambridge University Press.

4. WPC (2020). Surface analysis archive for January 4, 2020. WPC Surface Analysis Archive 


