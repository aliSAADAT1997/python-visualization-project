import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# تولید داده تصادفی
np.random.seed(42)
data = np.concatenate([
    np.random.normal(70, 10, 500),
    np.random.normal(90, 5, 300)
])

# رسم هیستوگرام و KDE
plt.figure(figsize=(10, 6))

sns.histplot(
    data,
    bins=30,
    kde=True,
    stat="density",
    alpha=0.5,
    label="Histogram"
)

plt.title("Kernel Density Estimation (KDE)")
plt.xlabel("Value")
plt.ylabel("Density")
plt.legend()

plt.savefig('KDE chart.png', dpi=300)
plt.show()