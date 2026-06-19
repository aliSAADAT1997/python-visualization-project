import matplotlib.pyplot as plt

cities = ['Baku', 'Tehran', 'Ankara', 'Moscow']

lon = [49.8671, 51.3890, 32.8597, 37.6173]
lat = [40.4093, 35.6892, 39.9334, 55.7558]

sales = [120, 300, 180, 250]

plt.figure(figsize=(8,6))

plt.scatter(
    lon,
    lat,
    s=[v*3 for v in sales],
    c=sales,
    cmap='viridis',
    alpha=0.7
)

for i, city in enumerate(cities):
    plt.text(lon[i]+0.5, lat[i]+0.5, city)

plt.colorbar(label='Sales')

plt.title('Geographical Scatter Plot')
plt.xlabel('Longitude')
plt.ylabel('Latitude')

plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()

plt.savefig('geografical plot', dpi=300)
plt.show()
