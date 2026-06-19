import matplotlib.pyplot as plt
import numpy as np

data = np.random.normal(50, 12, 200)

plt.figure(figsize=(7,5))

plt.boxplot(
    data,
    patch_artist=True,
    boxprops=dict(facecolor='lightgreen')
)

plt.title('Box Plot')

plt.tight_layout()

plt.savefig('box plot.png', dpi=300)

plt.show()