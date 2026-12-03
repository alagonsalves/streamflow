
import matplotlib.pyplot as plt
import numpy as np

# Part 3 - Provo River Streamflow Data
# AI assisted with importing the CSV, slicing the NumPy
# arrays, and extracting Part 3 from the original homework.

# Imports the streamflow data
river_data = np.genfromtxt(
    'June-2021-Provo-River-Streamflow-Rates.csv',
    delimiter=',',
    skip_header=1,
    dtype=str
)

# Creates x-axis using dates and times
x = river_data[:, 0].astype('datetime64[s]')

# Creates y-axis values for the five monitoring sites
y_1 = river_data[:, 1].astype(float)
y_2 = river_data[:, 2].astype(float)
y_3 = river_data[:, 3].astype(float)
y_4 = river_data[:, 4].astype(float)
y_5 = river_data[:, 5].astype(float)

# Checks that the data loaded correctly
print("Dates:", x[:5])
print("Site 10163000:", y_1[:5])
print("Site 10155200:", y_2[:5])
print("Site 10155500:", y_3[:5])
print("Site 10154200:", y_4[:5])
print("Site 10155000:", y_5[:5])

# Creates the graph
plt.figure(figsize=(10, 6))

# Plots streamflow data for all five monitoring sites
plt.plot(x, y_1, label='10163000')
plt.plot(x, y_2, label='10155200')
plt.plot(x, y_3, label='10155500')
plt.plot(x, y_4, label='10154200')
plt.plot(x, y_5, label='10155000')

# Adds title and axis labels
plt.title("Provo River Streamflow Data (2021)")
plt.xlabel("Date")
plt.ylabel("Flowrate (cfs)")

# Adds legend with site numbers
plt.legend(title="Site Numbers", loc='upper right')

# Adds gridlines
plt.grid(True, alpha=0.5)

# Rotates date labels
plt.xticks(rotation=45)

# Adjusts spacing
plt.tight_layout()

# Displays the graph
plt.show()
