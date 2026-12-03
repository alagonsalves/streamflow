
import numpy as np
import matplotlib.pyplot as plt

# AI assisted with reorganizing the original code into functions
# and combining the five flow columns into one 2D NumPy array.

def load_streamflow(filename):
    """Reads the CSV and returns dates and streamflow values."""

    # Imports the streamflow data
    river_data = np.genfromtxt(
        filename,
        delimiter=',',
        skip_header=1,
        dtype=str
    )

    # Extracts dates and times from the first column
    dates = river_data[:, 0].astype('datetime64[s]')

    # Extracts all five flow columns into a 2D numerical array
    flows = river_data[:, 1:6].astype(float)

    return dates, flows


def plot_streamflow(dates, flows, sites):
    """Creates a graph of streamflow for all five monitoring sites."""

    # Creates the graph
    plt.figure(figsize=(10, 6))

    # Loops through each site and plots its corresponding flow column
    for i in range(len(sites)):
        plt.plot(dates, flows[:, i], label=sites[i])

    # Adds title and axis labels
    plt.title("Provo River Streamflow Data (2021)")
    plt.xlabel("Date")
    plt.ylabel("Flowrate (cfs)")

    # Adds legend and gridlines
    plt.legend(title="Site Numbers", loc='upper right')
    plt.grid(True, alpha=0.5)

    # Rotates date labels and adjusts spacing
    plt.xticks(rotation=45)
    plt.tight_layout()

        # Saves the graph as a PNG image before displaying it
    plt.savefig("provo_streamflow.png", dpi=150, bbox_inches="tight")

    # Displays the graph
    plt.show()


# Main program
sites = ["10163000", "10155200", "10155500",
         "10154200", "10155000"]

# Calls the function to load the CSV data
dates, flows = load_streamflow(
    "June-2021-Provo-River-Streamflow-Rates.csv"
)

# Calls the function to create the graph
plot_streamflow(dates, flows, sites)
