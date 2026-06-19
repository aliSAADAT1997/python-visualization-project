import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

x = np.random.normal(50, 10, 200)
y = x + np.random.normal(0, 5, 200)

df = pd.DataFrame({
    'X': x,
    'Y': y
})

sns.jointplot(
    data=df,
    x='X',
    y='Y',
    kind='scatter',
    color='royalblue',
    height=7
)

plt.savefig('join plot', dpi=300)
plt.show()

