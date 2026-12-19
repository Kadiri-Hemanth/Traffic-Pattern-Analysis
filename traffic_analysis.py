import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

print("Original Dataset Shape:", data.shape)
def clean_data(data):
    data = data.drop_duplicates()
    data["Vehicle_Count"] = pd.to_numeric(
        data["Vehicle_Count"], errors="coerce")
    data = data.dropna(
        subset=["Vehicle_Count", "Vehicle_Type", "Location", "Hour"]
    )
    data = data[data["Vehicle_Count"] >= 0]
    return data
print("Cleaned Dataset Shape:", data.shape)


def statistical_analysis(data):
    total = data["Vehicle_Count"].sum()
    avg = data["Vehicle_Count"].mean()
    med = data["Vehicle_Count"].median()
    maxi = data["Vehicle_Count"].max()
    mini = data["Vehicle_Count"].min()
    std_dev = data["Vehicle_Count"].std()
    var = data["Vehicle_Count"].var()

    statistics = {
        "Total Vehicles": total,
        "Average Vehicles": round(avg, 2),
        "Median Vehicles": med,
        "Maximum Vehicles": maxi,
        "Minimum Vehicles": mini,
        "Standard Deviation": round(std_dev, 2),
        "Variance": round(var, 2)
    }

    return statistics

print("\nSTATISTICAL ANALYSIS")
for name, value in stats.items():
    print(name + ":", value)

def vehicle_analysis(data):
    Vehicle_Analysis=(data.groupby("Vehicle_Type")["Vehicle_Count"].sum().sort_values(ascending=False))
    top_vehicle=Vehicle_Analysis.idxmax()
    return Vehicle_Analysis,top_vehicle

print("\n VEHICLE TYPE ANALYSIS")
print(Vehicle_Analysis)
print("Most Common Vehicle:", top_vehicle)


def location_ana(data):
    Location_Analysis=(data.groupby("Location")["Vehicle_Count"].sum().sort_values(ascending=False))
    busiest_location=Location_Analysis.idxmax()
    return Location_Analysis,busiest_location

print("\n LOCATION ANALYSIS")
print(Location_Analysis)
print("Busiest Location:", busiest_location)


location_vehicle = pd.pivot_table(
    data,
    values="Vehicle_Count",
    index="Location",
    columns="Vehicle_Type",
    aggfunc="sum",
    fill_value=0
)

print("\nLOCATION AND VEHICLE COMPARISON")
print(location_vehicle)

def hourly_ana(data):
    Hourly_Analysis=data.groupby("Hour")["Vehicle_Count"].sum().sort_index()
    peak_hour = Hourly_Analysis.idxmax()
    lowest_hour = Hourly_Analysis.idxmin()
    peak_traffic = Hourly_Analysis.max()
    lowest_traffic = Hourly_Analysis.min()
    return Hourly_Analysis,peak_hour,lowest_hour,peak_traffic,lowest_traffic

print("\nHOURLY TRAFFIC ANALYSIS")
print("Busiest Traffic Hour:", peak_hour)
print("Highest Traffic Count:", peak_traffic)
print("Lowest Traffic Hour:", lowest_hour)
print("Lowest Traffic Count:", lowest_traffic)



def congestion_analysis(Hourly_Analysis):
    hourly_df = Hourly_Analysis.to_frame(
        name="Vehicle_Count")

    hourly_df["Traffic_Rank"] = (
        hourly_df["Vehicle_Count"].rank(pct=True))

    hourly_df["Congestion_Level"] = np.select(
        [
            hourly_df["Traffic_Rank"] <= 0.33,
            hourly_df["Traffic_Rank"] <= 0.66
        ],
        ["Low", "Medium"],
        default="High")

    congestion_counts = (
        hourly_df["Congestion_Level"]
        .value_counts()
        .reindex(["Low", "Medium", "High"], fill_value=0))

    return hourly_df, congestion_counts

print("\nCONGESTION ANALYSIS")
print(hourly_df)
print("\nCongestion Summary:")
print(congestion_counts)


def correlation_analysis(data):
    correlation = data[["Hour", "Vehicle_Count"]].corr()
    return correlation

print("\nCORRELATION ANALYSIS")
print(correlation)


def create_visualizations(Vehicle_Analysis,Location_Analysis,Hourly_Analysis,hourly_df,correlation):
    Vehicle_Analysis.plot(
        kind="bar",
        title="Vehicle Type Analysis"
    )
    plt.ylabel("Vehicle Count")
    plt.tight_layout()
    plt.show()

    Location_Analysis.plot(
        kind="bar",
        title="Location Analysis"
    )
    plt.ylabel("Vehicle Count")
    plt.tight_layout()
    plt.show()

    Hourly_Analysis.plot(
        kind="line",
        marker="o",
        title="Hourly Traffic Analysis"
    )
    plt.xlabel("Hour")
    plt.ylabel("Vehicle Count")
    plt.xticks(Hourly_Analysis.index)
    plt.tight_layout()
    plt.show()

    hourly_df["Congestion_Level"].value_counts().reindex(
        ["Low", "Medium", "High"], fill_value=0
    ).plot(
        kind="bar",
        title="Traffic Congestion Analysis"
    )
    plt.ylabel("Number of Hours")
    plt.tight_layout()
    plt.show()

    plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar()
    plt.xticks(range(len(correlation.columns)), correlation.columns)
    plt.yticks(range(len(correlation.index)), correlation.index)
    plt.title("Traffic Correlation Heatmap")
    plt.tight_layout()
    plt.show()



def export_reports(stats,Vehicle_Analysis,Location_Analysis,Hourly_Analysis,hourly_df,output_folder):

    os.makedirs(output_folder, exist_ok=True)

    pd.DataFrame(
        stats.items(),
        columns=["Metric", "Value"]
    ).to_csv(
        os.path.join(output_folder, "statistics_report.csv"),
        index=False
    )

    Vehicle_Analysis.rename(
        "Vehicle_Count"
    ).to_csv(
        os.path.join(output_folder, "vehicle_report.csv")
    )

    Location_Analysis.rename(
        "Vehicle_Count"
    ).to_csv(
        os.path.join(output_folder, "location_report.csv")
    )

    Hourly_Analysis.rename(
        "Vehicle_Count"
    ).to_csv(
        os.path.join(output_folder, "hourly_report.csv")
    )

    hourly_df.to_csv(
        os.path.join(output_folder, "congestion_report.csv")
    )
    print("\nAll analysis reports exported successfully.")

def main():
    data_path = r"D:/Traffic Pattern Analysis/traffic_analysis.csv"
    data = pd.read_csv(data_path)
    data = clean_data(data)
    stats = statistical_analysis(data)
    Vehicle_Analysis,top_vehicle=vehicle_analysis(data)
    Location_Analysis,busiest_location=location_ana(data)
    Hourly_Analysis,peak_hour,lowest_hour,peak_traffic,lowest_traffic=hourly_ana(data)
    hourly_df, congestion_counts = congestion_analysis(Hourly_Analysis)
    correlation = correlation_analysis(data)
    create_visualizations(Vehicle_Analysis,Location_Analysis,Hourly_Analysis,hourly_df,correlation)
    output_folder = r"D:/Traffic Pattern Analysis/reports"
    export_reports(stats,Vehicle_Analysis,Location_Analysis,Hourly_Analysis,hourly_df,output_folder)

if __name__ == "__main__":
    main()