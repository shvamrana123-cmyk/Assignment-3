# ASSIGNMENT 3 - All Questions (Short & Clean Code)
# Save as assignment3.py for GitHub
# Run each section one by one or comment/uncomment as needed
# For Q6, Q9, Q10: Download/create the required CSV files first

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==================== QUESTION 1 ====================
data = {
    'Date': ['10-03-16', '10-04-16', '10-05-16', '10-06-16', '10-07-16'],
    'Open': [774.25, 776.030029, 779.309998, 779, 779.659973],
    'High': [776.065002, 778.710022, 782.070007, 780.47998, 779.659973],
    'Low': [769.5, 772.890015, 775.650024, 775.539978, 770.75],
    'Close': [772.559998, 776.429993, 776.469971, 776.859985, 775.080017]
}
df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
plt.plot(df['Date'], df['Open'], label='Open')
plt.plot(df['Date'], df['High'], label='High')
plt.plot(df['Date'], df['Low'], label='Low')
plt.plot(df['Date'], df['Close'], label='Close')
plt.title('Alphabet Inc. Financial Data (Oct 3-7, 2016)')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()
plt.grid(True)
plt.show()

# ==================== QUESTION 2 ====================
nos = [2, 9, 20, 25, 30, 39]
marks = [12, 24, 25, 27, 29, 30]

plt.barh(marks, nos, color='skyblue')
plt.xlabel('Number of Students')
plt.ylabel('Marks Obtained')
plt.title('Number of Students vs Marks Obtained (Horizontal Bar)')
plt.show()

# ==================== QUESTION 3 ====================
months = [1, 2, 3, 4, 5, 6]
sales_2018 = [2500, 2200, 3000, 2800, 2750, 3500]
sales_2019 = [2600, 1800, 2500, 3000, 3200, 2000]
sales_2020 = [2450, 2000, 3000, 3100, 1950, 3550]
sales_2021 = [3250, 3200, 3800, 2800, 2900, 2300]

plt.plot(months, sales_2018, label='2018')
plt.plot(months, sales_2019, label='2019')
plt.plot(months, sales_2020, label='2020')
plt.plot(months, sales_2021, label='2021')
plt.title('Year-Wise Sales')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.legend()
plt.show()

# ==================== QUESTION 4 ====================
month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

plt.plot(month_names, sales_2018, marker='*', markersize=10, linestyle='--', linewidth=3, label='2018')
plt.plot(month_names, sales_2019, marker='*', markersize=10, linestyle='--', linewidth=3, label='2019')
plt.plot(month_names, sales_2020, marker='*', markersize=10, linestyle='--', linewidth=3, label='2020')
plt.plot(month_names, sales_2021, marker='*', markersize=10, linestyle='--', linewidth=3, label='2021')
plt.title('Year-Wise Sales')
plt.xlabel('Months')
plt.ylabel('Sales')
plt.legend()
plt.show()

# ==================== QUESTION 5 ====================
dept = ['HR', 'Sales', 'Finance', 'Marketing', 'IT']
emp = [40, 30, 35, 32, 45]

plt.bar(dept, emp, color='red')
plt.title('Compu-Tech Employee Data')
plt.xlabel('Departments')
plt.ylabel('Number of Employees')
plt.show()

# ==================== QUESTION 6 ====================
# Create population_literacy.csv first from data.gov.in (columns: State, Population, Literacy_rate, Region)
df6 = pd.read_csv('population_literacy.csv')

# Scatter plots for each region
regions = df6['Region'].unique()
fig, axs = plt.subplots(2, 2, figsize=(12, 10))
axs = axs.ravel()
for i, reg in enumerate(regions):
    sub = df6[df6['Region'] == reg]
    axs[i].scatter(sub['Population'], sub['Literacy_rate'], marker='D',
                   s=np.sqrt(sub['Literacy_rate']), color='blue')
    axs[i].set_title(f'{reg} Region')
    axs[i].set_xlabel('Population')
    axs[i].set_ylabel('Literacy Rate')
plt.tight_layout()
plt.show()

# Bar chart - average literacy rate
df6.groupby('Region')['Literacy_rate'].mean().plot(kind='bar', color='green')
plt.title('Average Literacy Rate by Region')
plt.xlabel('Region')
plt.ylabel('Average Literacy Rate')
plt.show()

# ==================== QUESTION 7 ====================
marks_data = {
    'English': [95, 95, 78, 88],
    'Maths': [95, 76, 81, 63],
    'Hindi': [90, 79, 75, 67],
    'Science': [94, 77, 76, 77],
    'Social Studies': [95, 89, 88, 80]
}
df7 = pd.DataFrame(marks_data)

plt.boxplot(df7.values, labels=df7.columns, patch_artist=True)
plt.title('Comparative Performance - Boxplot')
plt.ylabel('Marks')
plt.xticks(rotation=45)
plt.show()

# ==================== QUESTION 8 ====================
men = [22, 30, 35, 35, 26]
women = [25, 32, 30, 35, 29]
groups = ['G1', 'G2', 'G3', 'G4', 'G5']
x = np.arange(len(groups))
w = 0.35

plt.bar(x - w/2, men, w, label='Men', color='green')
plt.bar(x + w/2, women, w, label='Women', color='red')
plt.xlabel('Person')
plt.ylabel('Scores')
plt.title('Scores by Group and Gender')
plt.xticks(x, groups)
plt.legend()
plt.show()

# ==================== QUESTION 9a ====================
# Download from https://drive.google.com/file/d/1FTV7KLn_PzOjVHrT9-5hMaPKDfmr13X/view?usp=sharing
# Save as company_sales_data.csv in same folder
df9 = pd.read_csv('company_sales_data.csv')

products = ['facecream', 'facewash', 'toothpaste', 'bathingsoap', 'shampoo', 'moisturizer']
total_units = df9[products].sum()

plt.pie(total_units, labels=products, autopct='%1.1f%%', startangle=140)
plt.title('Total Units Sold per Product (Last Year) - Percentage')
plt.show()

# ==================== QUESTION 9b ====================
df9 = pd.read_csv('company_sales_data.csv')   # same file as above

plt.subplot(2, 1, 1)
plt.plot(df9['month_number'], df9['bathingsoap'], marker='o', color='black')
plt.title('Sales data of a Bathingsoap')
plt.xlabel('Month Number')
plt.ylabel('Sales units in number')

plt.subplot(2, 1, 2)
plt.plot(df9['month_number'], df9['facewash'], marker='o', color='red')
plt.title('Sales data of a facewash')
plt.xlabel('Month Number')
plt.ylabel('Sales units in number')

plt.tight_layout()
plt.show()

# ==================== QUESTION 10 ====================
df10 = pd.read_csv('company_sales_data.csv')   # same file

plt.hist(df10['total_profit'], bins=5, color='blue', edgecolor='black')
plt.title('Profit data')
plt.xlabel('profit range in dollar')
plt.ylabel('Actual Profit in dollar')
plt.legend(['Profit data'])
plt.show()