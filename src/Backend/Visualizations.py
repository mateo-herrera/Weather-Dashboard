import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def make_plot(hourly_df, start, end, x, y, ax):

    df_day = hourly_df[
        (hourly_df["time"] >= start) &
        (hourly_df["time"] < end)
    ].copy()

    df_day["time_label"] = df_day["time"].dt.strftime("%I %p")

    day_name = start.day_name()

    current_ax = ax[x, y]

    sns.lineplot(
        x="time_label",
        y="temperature_2m",
        data=df_day,
        label="Real Temp",
        ax=current_ax,
        lw=2.5
    )

    sns.lineplot(
        x="time_label",
        y="apparent_temperature",
        data=df_day,
        label="Feels Like",
        ax=current_ax,
        lw=5
    )

    current_ax.legend(fontsize=40)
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
    current_ax.set_ylabel(None)
    current_ax.set_title(day_name, fontsize=50, fontweight="bold", color="Black")



def week_hourly_lineplot():

    hourly_df = pd.read_csv("./Data/Hourly_Weather_Data.csv")
    hourly_df["time"] = pd.to_datetime(hourly_df["time"])

    sns.set_style("darkgrid", {
        "grid.color": ".6",
        "grid.linestyle": ":"
    })

    fig, ax = plt.subplots(2, 4, figsize=(35, 25))

    start = hourly_df["time"].iloc[0].normalize()

    for i in range(7):
        day_start = start + pd.Timedelta(days=i)
        day_end = day_start + pd.Timedelta(days=1)

        row = i // 4
        col = i % 4

        make_plot(hourly_df, day_start, day_end, row, col, ax)

    fig.delaxes(ax[1,3])
   
    plt.tight_layout()
    fig.patch.set_alpha(0.0)
    plt.savefig("./Visualizations_plots/Week_plots.png", dpi=300, bbox_inches="tight")
    plt.close()

def main_weekly_plot():
    week_hourly_lineplot()
