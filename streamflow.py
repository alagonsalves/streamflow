
import numpy as np
import matplotlib.pyplot as plt
import csv

# AI assisted with organizing the code into functions,
# combining flow columns, calculating summary statistics,
# formatting the summary table, and exporting a CSV file.

def load_streamflow(filename):
    """Reads the CSV and returns dates and streamflow values."""

    river_data = np.genfromtxt(
        filename,
        delimiter=',',
        skip_header=1,
        dtype=str
    )

    # Extracts dates and times
    dates = river_data[:, 0].astype('datetime64[s]')

    # Extracts all five flow columns
    flows = river_data[:, 1:6].astype(float)

    return dates, flows


def plot_streamflow(dates, flows, sites):
    """Creates a graph of streamflow for all five sites."""

    plt.figure(figsize=(10, 6))

    # Plots each monitoring site
    for i in range(len(sites)):
        plt.plot(dates, flows[:, i], label=sites[i])

    plt.title("Provo River Streamflow Data (2021)")
    plt.xlabel("Date")
    plt.ylabel("Flowrate (cfs)")

    plt.legend(title="Site Numbers", loc='upper right')
    plt.grid(True, alpha=0.5)

    plt.xticks(rotation=45)
    plt.tight_layout()

    # Saves the graph as a PNG
    plt.savefig("provo_streamflow.png", dpi=150,
                bbox_inches="tight")

    plt.show()


def summarize(dates, flows, sites):
    """Calculates and saves summary statistics for each site."""

    # AI assisted with using NumPy to calculate statistics
    # and writing the results to a CSV file.

    # Excel verification for gauge 10163000:
    # MAX = 131.0 cfs
    # AVERAGE = 56.95236111 cfs
    # Rounded average = 57.0 cfs
    # Both values match the Python summary report.

    # Prints the summary table headings
    print("\nStreamflow Summary Report")
    print(f"{'Gauge':<12}{'Max (cfs)':>12}  "
          f"{'Date of max':<22}{'Min (cfs)':>12}"
          f"{'Avg (cfs)':>12}")

    # Creates the summary CSV file
    with open("streamflow_summary.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Writes the column headings
        writer.writerow([
            "Gauge", "Max (cfs)", "Date of max",
            "Min (cfs)", "Avg (cfs)"
        ])

        # Calculates statistics for each monitoring site
        for i in range(len(sites)):
            site_flows = flows[:, i]

            max_flow = np.max(site_flows)
            min_flow = np.min(site_flows)
            avg_flow = np.mean(site_flows)

            # Finds the date and time of the maximum flow
            max_index = np.argmax(site_flows)
            max_date = str(dates[max_index]).replace("T", " ")

            # Prints one row of the summary table
            print(f"{sites[i]:<12}{max_flow:>12.1f}  "
                  f"{max_date:<22}{min_flow:>12.1f}"
                  f"{avg_flow:>12.1f}")

            # Saves the same results to the CSV
            writer.writerow([
                sites[i],
                round(float(max_flow), 1),
                max_date,
                round(float(min_flow), 1),
                round(float(avg_flow), 1)
            ])


# Main program
sites = ["10163000", "10155200", "10155500",
         "10154200", "10155000"]

dates, flows = load_streamflow(
    "June-2021-Provo-River-Streamflow-Rates.csv"
)

plot_streamflow(dates, flows, sites)

summarize(dates, flows, sites)

# AI assisted with creating the threshold report using
# user input, NumPy comparisons, and converting readings to hours.

# Asks the user for a flow threshold
threshold = float(input("\nEnter a flow threshold (cfs): "))

# Prints the threshold report heading
print(f"\nHours above {threshold:.1f} cfs")
print(f"{'Gauge':<12}{'Hours':>10}")

# Calculates hours above the threshold for each gauge
for i in range(len(sites)):

    # Counts readings that exceed the threshold
    count = np.sum(flows[:, i] > threshold)

    # Each reading represents 15 minutes, or 0.25 hours
    hours = count * 0.25

    # Displays the results for each gauge
    print(f"{sites[i]:<12}{hours:>10.2f}")
