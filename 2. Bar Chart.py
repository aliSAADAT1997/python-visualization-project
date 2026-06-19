import matplotlib.pyplot as plt

products = ['A', 'B', 'C', 'D', 'E']
sales = [25, 40, 30, 55, 45]

plt.figure(figsize=(8,5))

plt.bar(
    products,
    sales,
    color='steelblue',
    edgecolor='black',
    linewidth=1.2
)

plt.title('Product Sales', fontsize=14)
plt.xlabel('Products')
plt.ylabel('Sales')

plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()

plt.savefig('bar chart.png', dpi=300)

plt.show()