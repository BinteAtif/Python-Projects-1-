import matplotlib.pyplot as plt

years = [2018, 2019, 2020, 2021, 2022]
sales = [100, 120, 150, 130, 170]

plt.plot(years, sales, marker="o")
plt.title("Sales Over Years")
plt.xlabel("Year")
plt.ylabel("Sales")
plt.show()
