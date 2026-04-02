import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {'imie':['Anna', 'Klaudia', 'Marta', 'Karolina', 'Ola'],
    'wiek':[20, 26, 30, 18, 34],
        'waga':[56, 61, 48, 68, 55], 
        'wzrost': [168, 156, 173, 155, 166]
        }
dataFrame = pd.DataFrame(data=data)

print("Moje dane")
print(dataFrame)

wiek_array = np.array(dataFrame['wiek'])
mean_wiek = wiek_array.mean()
print('\n')
print(f' Średni wiek to: {mean_wiek} lat')
print('Obliczam BMI')

dataFrame['BMI'] = dataFrame['waga']/(dataFrame['wzrost']/100)**2

print(dataFrame)


fig, ax = plt.subplots()
ax.bar(dataFrame['imie'], dataFrame['BMI'], color = 'pink')
fig.savefig("bmi_bar_chart.png", dpi=300, bbox_inches="tight")
ax.set_title("BMI per person")
ax.set_xlabel("Name")
ax.set_ylabel("BMI")
plt.show()