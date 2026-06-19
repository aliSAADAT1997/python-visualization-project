import matplotlib.pyplot as plt

# داده‌ها
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul']
sales = [20, 35, 30, 45, 40, 55, 60]

# اندازه نمودار
plt.figure(figsize=(8,5))

# رسم ناحیه
plt.fill_between(
    months,
    sales,
    color='skyblue',
    alpha=0.6
)

# رسم خط روی ناحیه
plt.plot(
    months,
    sales,
    color='royalblue',
    linewidth=2.5,
    marker='o',
    markersize=6
)

# عنوان و برچسب‌ها
plt.title('Monthly Sales Trend', fontsize=14)
plt.xlabel('Months')
plt.ylabel('Sales')

# شبکه
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()

plt.savefig('area chart', dpi=300)
plt.show()