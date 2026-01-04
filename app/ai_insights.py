def generate_insights(df):
    insights = []

    avg_txn = df["transaction_count"].mean()
    decline_rate = (df["declined"].sum() / df["transaction_count"].sum()) * 100

    insights.append(f"Average daily transactions: {int(avg_txn)}")
    insights.append(f"Overall decline rate: {decline_rate:.2f}%")

    if decline_rate > 20:
        insights.append("High decline rate detected. Possible authorization issues.")

    return insights
