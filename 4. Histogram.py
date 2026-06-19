import matplotlib.pyplot as plt
import numpy as np

data = np.random.normal(70, 10, 300)

plt.figure(figsize=(8,5))

plt.hist(
    data,
    bins=15,
    color='skyblue',
    edgecolor='black'
)

plt.title('Score Distribution')
plt.xlabel('Score')
plt.ylabel('Frequency')

plt.grid(alpha=0.4)

plt.tight_layout()

plt.savefig('histogram.png', dpi=300)
plt.show()