import matplotlib.pyplot as plt

def generate_dashboard(df):
    plt.plot(df["date"], df["transaction_count"])
    plt.title("Daily Transactions Trend")
    plt.xlabel("Date")
    plt.ylabel("Transactions")
    plt.savefig("dashboard.png")
    plt.close()
