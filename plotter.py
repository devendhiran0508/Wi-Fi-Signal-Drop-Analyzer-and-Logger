import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation

LOG_FILE = "wifi_log.csv"

def live_plot(interval=2000):
    plt.style.use("seaborn-v0_8-darkgrid")

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.canvas.manager.set_window_title("Live Wi-Fi Signal Monitor")

    def animate(i):
        try:
            df = pd.read_csv(LOG_FILE)
            ax.clear()
            ax.plot(df["Timestamp"], df["SignalStrength"], marker="o", color="b", linewidth=2)
            ax.set_xlabel("Time")
            ax.set_ylabel("Signal Strength (%)")
            ax.set_title("Live Wi-Fi Signal Strength")
            ax.set_ylim(0, 100)
            plt.xticks(rotation=45)
        except FileNotFoundError:
            pass

    ani = animation.FuncAnimation(fig, animate, interval=interval)
    plt.tight_layout()
    plt.show()
