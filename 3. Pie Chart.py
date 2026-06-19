import matplotlib.pyplot as plt

labels = ['A', 'B', 'C', 'D']
sizes = [30, 25, 20, 25]

plt.figure(figsize=(7,7))

plt.pie(
    sizes,
    labels=labels,
    autopct='%1.1f%%',
    startangle=90,
    shadow=True
)

plt.title('Market Share')
plt.tight_layout()

plt.savefig('pie chart.png', dpi=300)

plt.show()