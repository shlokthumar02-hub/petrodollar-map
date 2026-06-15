# 🌍 Oil Price vs. Geopolitical Risk Analysis

## 📖 What does this project do?
This Python script creates a chart that compares two important metrics over time:
1.  **WTI Crude Oil Prices** (How much raw oil costs in the USA).
2.  **Geopolitical Risk Index (GPR)** (A measure of war, terrorism, and political instability).

By plotting them together, we can see if high oil prices happen when the world is more unstable.

---

## 🧩 How the Code Works (Step-by-Step)

The script is built inside a function called `load_and_plot_data()`. Here is what happens inside:

### 1. The Setup (Imports)
```python
import os
from dotenv import load_dotenv
from fredapi import Fred
import pandas as pd
import matplotlib.pyplot as plt
```
*   **`os`**: Helps the script talk to your computer (like reading files or variables).
*   **`dotenv`**: Safely loads your secret API key from a hidden file so you don't type it in the code.
*   **`fredapi`**: A tool to talk to the Federal Reserve data bank (FRED) to get oil prices.
*   **`pandas`**: The "super-list" tool. It turns raw data into neat tables (DataFrames) that are easy to calculate.
*   **`matplotlib`**: The drawing tool. It turns numbers into pictures (charts).

### 2. Getting the Secret Key (Security)
```python
load_dotenv() 
api_key = os.environ.get('FRED_API_KEY')
```
*   **`load_dotenv()`**: Looks for a file named `.env` in your folder and reads the key inside it.
*   **`os.environ.get(...)`**: Asks the computer: "Do you have the variable `FRED_API_KEY`?"
*   **Why?** We never write the key directly in the code (like `key="12345"`) because it's unsafe. This keeps your key private.

### 3. Downloading Oil Data (FRED)
```python
fred = Fred(api_key=api_key)
oil_data = fred.get_series('DCOILWTICO')
```
*   The script uses the key to connect to FRED.
*   It asks for the series code **`DCOILWTICO`**. This is the official code for **WTI Crude Oil Prices**.
*   `oil_data` is now a list of dates and prices coming from the internet.

### 4. Cleaning the Oil Data
```python
oil_df = pd.DataFrame(oil_data, columns=['Oil_Price'])
oil_df.index = pd.to_datetime(oil_df.index)
oil_df = oil_df.resample('MS').mean()
```
*   **`DataFrame`**: Converts the raw list into a nice table with a column named `Oil_Price`.
*   **`to_datetime`**: Tells Python, "Hey, the index is a date, not just a number!"
*   **`resample('MS').mean()`**: The data from FRED is daily. This changes it to **Monthly Start (MS)** and averages the prices for each month. This makes the chart smoother and easier to read.

### 5. Loading Local Data (GPR)
```python
gpr_df = pd.read_csv('gpr.csv')
gpr_df['month'] = pd.to_datetime(gpr_df['month'])
gpr_df.set_index('month', inplace=True)
```
*   **`read_csv`**: Opens the `gpr.csv` file sitting on your computer.
*   **`to_datetime`**: Converts the text dates in the CSV into real computer dates.
*   **`set_index`**: Tells Python to use the `month` column as the row labels (the X-axis) instead of just numbers 0, 1, 2...

### 6. Merging the Two Datasets
```python
combined = oil_df.join(gpr_df, how='inner')
```
*   **`join`**: This is like a Venn diagram. It takes the Oil table and the GPR table and glues them together.
*   **`how='inner'`**: This is crucial. It only keeps the **rows where BOTH datasets have data**.
    *   *Example:* If FRED has data for Jan 1990 but your CSV doesn't, that month is removed. This ensures the graph lines up perfectly.

### 7. Drawing the Chart (The Fun Part!)
```python
fig, ax1 = plt.subplots(figsize=(14,6))

# Draw Oil (Blue Line)
ax1.plot(..., color='blue', label='WTI Oil Price')

# Draw Risk (Red Line) - Using a second axis
ax2 = ax1.twinx()
ax2.plot(..., color='red', label='GPR Index')
```
*   **`plt.subplots`**: Opens a blank canvas (width 14, height 6).
*   **`ax1` (Left Axis)**: Draws the **Oil Price** in **Blue**.
    *   *Why blue?* It's a common color for money/price.
*   **`ax1.twinx()`**: Creates a **second Y-axis** on the **RIGHT** side of the chart.
    *   *Why?* Oil prices are like `$80`, but Risk Index is like `150`. If we used one axis, one line would look flat! Two axes let us see both clearly.
*   **`ax2` (Right Axis)**: Draws the **Geopolitical Risk** in **Red**.

### 8. Final Touches
```python
plt.title('WTI Oil Price vs Geopolitical Risk Index (1985-2026)')
plt.show()
```
*   Adds a big title to the top.
*   **`plt.show()`**: This is the magic button. It opens a window and displays the image. Without this, the chart would stay hidden in the computer's memory.

---

## 📋 How to Use This Script

### 1. Prerequisites
You need to have Python installed. You also need these libraries:
```bash
pip install fredapi pandas matplotlib python-dotenv
```

### 2. Setup your Secret Key
Create a file named `.env` in the same folder as `main.py`. Inside it, write:
```
FRED_API_KEY=your_actual_api_key_here
```
*(Replace `your_actual_api_key_here` with the real key you got from FRED).*

### 3. Prepare your Data
Make sure you have a file named `gpr.csv` in the same folder. It must have:
*   A column named `month` (dates).
*   A column with the risk numbers (e.g., `GPR`).

### 4. Run the Script
Open your terminal or command prompt, navigate to the folder, and type:
```bash
python main.py
# Notes
pip install fredapi pandas matplotlibe

