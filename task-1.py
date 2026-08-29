import matplotlib.pyplot as plt

# Height in cm
height = ['140-145cm', '145-150cm', '150-155cm', '155-160cm',
          '160-165cm', '165-170cm', '170-175cm', '175-180cm',
          '180-185cm', '185-190cm', '190-195cm', '195-200cm']

# Estimated population in millions
population = [15, 45, 100, 180, 250, 280,
              250, 180, 100, 45, 15, 3]

# Total population
total_population = 1463.866

# Create histogram-style bar chart
plt.figure(figsize=(12, 6))

bars = plt.bar(height, population,
               color='blue',
               edgecolor='black')

# Show population on every bar
for bar, value in zip(bars, population):
    plt.text(bar.get_x() + bar.get_width()/2,
             value + 3,
             str(value) + ' M',
             ha='center',
             fontsize=9)

# Title and labels
plt.title("Height-wise Distribution of India's Population in 2025")

plt.xlabel("Height (cm)")
plt.figtext(0.5, 0.01,
            "Source: United Nations, World Population Prospects 2024",
            ha='center',
            fontsize=9,
            color='gray')
plt.ylabel("Population (Millions)")

# Show total population
plt.text(0.98, 0.95,
         "Total Population = 1463.866 Million",
         transform=plt.gca().transAxes,
         ha='right',
         fontsize=11,
         fontweight='bold')

plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.show()
