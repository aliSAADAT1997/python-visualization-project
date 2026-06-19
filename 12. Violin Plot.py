import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# تولید داده نمونه
group_a = np.random.normal(60, 10, 200)
group_b = np.random.normal(75, 12, 200)
group_c = np.random.normal(50, 8, 200)

data = [group_a, group_b, group_c]

# اندازه نمودار
plt.figure(figsize=(8,5))

# رسم ویولن پلات
sns.violinplot(
    data=data,
    palette='pastel',
    linewidth=1.5
)

# عنوان و برچسب‌ها
plt.title('Violin Plot Example', fontsize=14)
plt.xlabel('Groups')
plt.ylabel('Values')

# نام گروه‌ها
plt.xticks([0, 1, 2], ['Group A', 'Group B', 'Group C'])

plt.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()

plt.savefig('violin plot', dpi=300)

plt.show()