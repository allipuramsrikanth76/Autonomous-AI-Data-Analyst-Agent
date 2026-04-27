import matplotlib.pyplot as plt

def create_chart(df):
    plt.figure()
    df.select_dtypes(include='number').sum().plot(kind='bar')
    path = "outputs/chart.png"
    plt.savefig(path)
    return path



