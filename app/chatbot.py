def chat_response(question, df):
    question = question.lower()

    if "decline" in question:
        rate = (df["declined"].sum() / df["transaction_count"].sum()) * 100
        return f"The overall decline rate is {rate:.2f}%."

    if "transaction" in question:
        return f"Average daily transactions are {int(df['transaction_count'].mean())}."

    return "I can answer questions about transactions, approvals, and declines."
