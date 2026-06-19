import matplotlib.pyplot as plt

# داده‌ها
x = [1, 2, 3, 4, 5, 6, 7]
y = [10, 15, 13, 20, 18, 25, 30]

# تنظیم اندازه شکل
plt.figure(figsize=(8, 5))

# رسم نمودار خطی
plt.plot(
    x,
    y,
    color='royalblue',
    linewidth=2.5,
    linestyle='-',
    marker='o',
    markersize=7,
    markerfacecolor='white',
    markeredgewidth=2
)

# عنوان و برچسب‌ها
plt.title('Sample Line Chart', fontsize=14, fontweight='bold')
plt.xlabel('X Axis', fontsize=12)
plt.ylabel('Y Axis', fontsize=12)

# شبکه
plt.grid(True, linestyle='--', alpha=0.6)

# بهبود ظاهر
plt.tight_layout()

# ذخیره نمودار
plt.savefig('line chart.png', dpi=300)

# نمایش
plt.show()