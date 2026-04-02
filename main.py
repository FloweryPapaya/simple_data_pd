import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


#Function to count mean age in population
def countAge(df):
    return df['Age'].mean()

#Function to add BMI column
def addBMI(df):
    df['BMI'] = df['Weight']/(df['Height']/100)**2
    return df

#Function to create BMI bar chart
def createBMIChart(df):
    fig, ax = plt.subplots()
    ax.bar(df['Name'], df['BMI'], color = 'pink')
    ax.set_title("BMI per person")
    ax.set_xlabel("Name")
    ax.set_ylabel("BMI")
    fig.savefig("bmi_bar_chart.png", dpi=300, bbox_inches="tight")
    

#Main function
def main(df):
    print("My data")
    print(df)
    print('\n')
    mean_age = countAge(df)
    print(f' Average age is: {mean_age}')
    print('Counting BMI...')
    df_BMI = addBMI(df)
    print(df_BMI)
    createBMIChart(df_BMI)

if __name__ == "__main__":
    
    data = "data.xlsx"
    try:
        df = pd.read_excel(data)
        required_cols = ['Name', 'Age', 'Weight', 'Height']
        if not all(col in df.columns for col in required_cols):
            raise ValueError("Missing columns in data")
    except FileNotFoundError as e:
        print(f"Data not avaliable. Error {e}")
    else:
        main(df)







