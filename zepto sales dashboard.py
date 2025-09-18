import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)

num_records = 100
dates = pd.date_range(start='2023-01-01' , periods=365, freq='D')
products = ['Soft drinks','Instant noodles','Potato chips','Fruits and Vegetables','Dairy products','Packed Staples','Personal care products','Eggs and Breads','Frozen foods','Flowers','Dairy products']
regions = ['Mumbai','Delhi','Surat','Chennai','Himachal pradesh','Haryana']

data = {
    'date': np.random.choice(dates , size=num_records),
    'product': np.random.choice(products , size=num_records),
    'region': np.random.choice(regions , size=num_records),
    'units_sold': np.random.randint(10 , 100 , size=num_records),
    'unit_price': np.random.uniform(100 , 1000 , size=num_records),
}

df = pd.DataFrame(data)
df['Sales']=df['units_sold']*df['unit_price']

total_sales = df['Sales'].sum()
sales_by_region = df.groupby('region')['Sales'].sum()

df['Month'] = df['date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()

top_products = df.groupby('product')['Sales'].sum()

plt.figure(figsize=(15, 10))
plt.suptitle('Zepto Sales Dashboard', fontsize=20)


plt.subplot(2, 2, 1)
plt.axis('off')
plt.text(0.5, 0.5, f'Total Sales:\n${total_sales:,.2f}', fontsize=16,
         ha='center', va='center', bbox=dict(facecolor='lightblue', boxstyle='round'))


plt.subplot(2, 2, 2)
sales_by_region.plot(kind='bar', color='skyblue')
plt.title('Sales by Region')
plt.ylabel('Sales ($)')
plt.xticks(rotation=45)


plt.subplot(2, 2, 3)
monthly_sales.plot(kind='line', marker='o', color='green')
plt.title('Monthly Sales Trend')
plt.ylabel('Sales ($)')
plt.xticks(rotation=45)


plt.subplot(2, 2, 4)
top_products.plot(kind='pie', autopct='%1.1f%%', startangle=140)
plt.title('Top Products by Sales')
plt.ylabel('')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
