import pandas as pd

def load_report(file):
    df = pd.read_csv(file)
    return df
