import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

data = np.random.randint(1, 100, (5, 5))

plt.figure(figsize=(7,5))

sns.heatmap(
    data,
    annot=True,
    cmap='YlGnBu',
    linewidths=0.5
)

plt.title('Heat Map')

plt.tight_layout()

plt.savefig('heat map.png', dpi=300)

plt.show()