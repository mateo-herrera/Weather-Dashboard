import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def make_plot(hourly_df, start, end, x, y, ax, type):

    df_day = hourly_df[
        (hourly_df["time"] >= start) &
        (hourly_df["time"] < end)
    ].copy()

    df_day["time_label"] = df_day["time"].dt.strftime("%I %p")

    current_ax = ax[x, y]

    if (type == "temperature_2m"):

        sns.lineplot(
            x="time_label",
            y="temperature_2m",
            data=df_day,
            label="Real Temp",
            ax=current_ax
        )
    

        sns.lineplot(
            x="time_label",
            y="apparent_temperature",
            data=df_day,
            label="Feels Like",
            ax=current_ax
        )
        current_ax.set_ylabel("Fahrenheit ", fontsize=30, color="gray", fontweight="bold")
        current_ax.set_title("Temperature", fontsize=40, fontweight="bold", color="Black")
    elif (type == "snowfall"):
        sns.lineplot(
            x="time_label",
            y= "snowfall",
            data=df_day,
            label= "snowfall",
            ax=current_ax
        )
        current_ax.set_ylabel("Inches ", fontsize=30, color="gray", fontweight="bold")
        current_ax.set_title("Snowfall", fontsize=40, fontweight="bold", color="Black")
    elif (type == "precipitation_probability"):
        sns.lineplot(
            x="time_label",
            y= "precipitation_probability",
            data=df_day,
            label= "Precipitation Probability",
            ax=current_ax
        )
        current_ax.set_ylabel("Percent Chance", fontsize=30, color="gray", fontweight="bold")
        current_ax.set_title("Precipitation Prob", fontsize=40, fontweight="bold", color="Black")
    elif (type == "visibility"):
        sns.lineplot(
            x="time_label",
            y= "visibility",
            data=df_day,
            label= "Visibility",
            ax=current_ax
        )
        current_ax.set_ylabel("Miles ", fontsize=30, color="gray", fontweight="bold")
        current_ax.set_title("Visibility", fontsize=40, fontweight="bold", color="Black")

    current_ax.legend(fontsize=20)
    current_ax.tick_params(axis="x", rotation=45)
    current_ax.set_xticks(df_day["time_label"][::4])
    current_ax.tick_params(axis="y")

    for tick in current_ax.get_xticklabels():
        tick.set_fontsize(30)
        tick.set_fontweight('bold')
        tick.set_color("Black")

    for tick in current_ax.get_yticklabels():
        tick.set_fontsize(40)
        tick.set_fontweight('bold')
        tick.set_color("Black")

    current_ax.set_xlabel(None)
    

def hourly_lineplot():

    hourly_df = pd.read_csv("./Data/Hourly_Weather_Data.csv")
    hourly_df["time"] = pd.to_datetime(hourly_df["time"])

    sns.set_style("darkgrid", {
        "grid.color": ".6",
        "grid.linestyle": ":"
    })
    start = hourly_df["time"].iloc[0].normalize()
    end = start + pd.Timedelta(days=1)
    fig, ax = plt.subplots(2, 2, figsize=(25,15))

    #temp
    make_plot(hourly_df, start, end, 0, 0, ax, "temperature_2m")
    make_plot(hourly_df, start, end, 0, 1,ax, "snowfall")
    make_plot(hourly_df, start, end, 1, 0,ax, "precipitation_probability")
    make_plot(hourly_df, start, end, 1, 1,ax, "visibility")



    plt.tight_layout()
    fig.patch.set_alpha(0.0)
    plt.savefig("./Visualizations_plots/hourly_plots.png", dpi=300, bbox_inches="tight")
    plt.close()

def main_hourly_lineplot():
    hourly_lineplot()


if __name__ == "__main__":
    main_hourly_lineplot()