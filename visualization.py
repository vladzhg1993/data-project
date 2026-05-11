import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.scatterplot(data=tips, x="total_bill", y="tip")

plt.title("Total bill and tips")
plt.xlabel("Total bill")
plt.ylabel("Tip")

plt.show()