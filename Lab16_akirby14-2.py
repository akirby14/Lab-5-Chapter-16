'''
Name: Map Global Fire Data
Author: Adryiana Kirby
Purpose: Creates an image of global fire data
Date: 12/5/26
'''

import plotly.express as ex
import csv

lons = []
lats = []
brightness = []
dates = []

try:
    with open("world_fires_1_day.csv", newline='') as file:
        reader = csv.DictReader(file)

        for i, row in enumerate(reader):
            if i >= 1000:
                break

            try:
                lons.append(float(row['longitude']))
                lats.append(float(row['latitude']))
                brightness.append(float(row['brightness']))
                dates.append(row['acq_date'])
            except ValueError:
                continue
except FileNotFoundError:
    print("Error: The file 'world_fires_1_day.csv' was not found.")
    exit(1)

fig = ex.scatter_geo(
    lon=lons,
    lat=lats,
    color=brightness,
    size=brightness,
    hover_name=dates,
    title="Global Fire Data"
)

fig.update_layout(
    geo=dict(
        showland=True,
        showcountries=True
    )
)

fig.write_html("global_fire_data.png")

fig.show()