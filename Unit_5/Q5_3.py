
# Name: Satish Kumar Sah
# Roll Number: RU-25-11300
# Unit: 4 | Question: 5.3

import matplotlib.pyplot as plt
import numpy as np

# 1. Create 12-Month Dataset

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

revenue = [50000, 55000, 52000, 60000, 65000, 70000,
           68000, 75000, 80000, 85000, 90000, 95000]

expenses = [30000, 32000, 31000, 35000, 38000, 40000,
            39000, 42000, 45000, 47000, 50000, 52000]

profit = [r - e for r, e in zip(revenue, expenses)]

ad_spend = [5000, 6000, 5500, 7000, 7500, 8000,
            7800, 8500, 9000, 9500, 10000, 11000]

# Category-wise Sales
categories = ['Electronics', 'Clothing', 'Food',
              'Furniture', 'Sports']

category_sales = [250000, 180000, 120000, 200000, 100000]

# Order Value Distribution
order_values = [500, 800, 1200, 1500, 2000, 2200,
                2500, 2800, 3000, 3200, 3500, 4000,
                4200, 4500, 4800, 5000, 5500, 6000,
                6500, 7000]

# 2. Create 2 x 2 Dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 3. Line Plot: Revenue vs Expenses
axes[0, 0].plot(months, revenue, marker='o',
                label='Revenue', linewidth=2)

axes[0, 0].plot(months, expenses, marker='s',
                label='Expenses', linewidth=2)

axes[0, 0].set_title('Monthly Revenue vs Expenses')
axes[0, 0].set_xlabel('Months')
axes[0, 0].set_ylabel('Amount (Rs.)')
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle='--', alpha=0.5)

# 4. Scatter Plot: Advertising vs Profit
axes[0, 1].scatter(ad_spend, profit,
                   color='green', marker='o',
                   s=80, label='Profit')

axes[0, 1].set_title('Advertising Spend vs Profit')
axes[0, 1].set_xlabel('Advertising Spend (Rs.)')
axes[0, 1].set_ylabel('Profit (Rs.)')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.5)

# 5. Bar Chart: Category-wise Sales
axes[1, 0].bar(categories, category_sales,
               color='orange', label='Sales')

axes[1, 0].set_title('Category-wise Sales')
axes[1, 0].set_xlabel('Product Category')
axes[1, 0].set_ylabel('Sales (Rs.)')
axes[1, 0].legend()
axes[1, 0].tick_params(axis='x', rotation=20)

# 6. Histogram: Order Value Distribution
axes[1, 1].hist(order_values, bins=8,
                color='purple', edgecolor='black',
                alpha=0.7, label='Orders')

axes[1, 1].set_title('Order Value Distribution')
axes[1, 1].set_xlabel('Order Value (Rs.)')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].legend()
axes[1, 1].grid(axis='y', alpha=0.4)

# 7. Main Dashboard Title
fig.suptitle('Executive Business Analytics Dashboard',
             fontsize=18, fontweight='bold')

# 8. Adjust Layout
plt.tight_layout(rect=[0, 0, 1, 0.95])

# 9. Save Dashboard
plt.savefig('dashboard.png', dpi=300,
            bbox_inches='tight')

# 10. Display Dashboard
plt.show()

print("Dashboard created and saved as dashboard.png")
