import matplotlib.pyplot as plt
import numpy as np

x = np.random.randint(10, 100, 40)
y = x + np.random.randint(-20, 20, 40)

plt.figure(figsize=(8,5))

plt.scatter(
    x,
    y,
    color='crimson',
    s=80,
    alpha=0.7
)

plt.title('Scatter Plot')
plt.xlabel('X Values')
plt.ylabel('Y Values')

plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()

plt.savefig('scatter plot.png', dpi=300)
            
plt.show()
