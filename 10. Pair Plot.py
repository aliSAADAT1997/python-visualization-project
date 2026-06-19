import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Math': np.random.randint(40, 100, 100),
    'Physics': np.random.randint(35, 100, 100),
    'Chemistry': np.random.randint(45, 100, 100),
    'Biology': np.random.randint(50, 100, 100)
})

sns.pairplot(
    df,
    diag_kind='hist',
    corner=True
)

plt.savefig('pair plot', dpi=300)
plt.show()