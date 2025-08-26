import threading
import logger
import plotter

if __name__ == "__main__":
    print("Starting Live Wi-Fi Signal Drop Analyzer...")

    # Start logger in a separate thread
    t1 = threading.Thread(target=logger.log_signal, args=(5,), daemon=True)
    t1.start()

    # Start live plot (main thread)
    plotter.live_plot(interval=2000)
