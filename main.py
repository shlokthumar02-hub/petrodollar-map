import os
from dotenv import load_dotenv
from fredapi import Fred
import pandas as pd
import matplotlib.pyplot as plt

def load_and_plot_data():
    # 1. Get API Key from environment variable
    load_dotenv() 
    api_key = os.environ.get('FRED_API_KEY')
    
    if not api_key:
        raise EnvironmentError("Environment variable 'FRED_API_KEY' is not set.")

    # 2. Fetch and process Oil Data
    try:
        fred = Fred(api_key=api_key)
        oil_data = fred.get_series('DCOILWTICO')
        
        if oil_data is None or len(oil_data) == 0:  # ✅ Correct way to check
            raise ValueError("No data returned from FRED.")
            
        oil_df = pd.DataFrame(oil_data, columns=['Oil_Price'])
        oil_df.index = pd.to_datetime(oil_df.index)
        oil_df = oil_df.resample('MS').mean()

    except Exception as e:
        print(f"Error processing Oil Data: {e}")
        raise

    # 3. Load and process GPR Data
    try:
        gpr_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gpr.csv')
        gpr_df = pd.read_csv(gpr_path)
        
        if 'month' not in gpr_df.columns:
            raise ValueError("CSV file must have a 'month' column.")

        gpr_df['month'] = pd.to_datetime(gpr_df['month'])
        gpr_df.set_index('month', inplace=True)

    except FileNotFoundError:
        print("Error: 'gpr.csv' not found in the project directory.")
        raise
    except Exception as e:
        print(f"Error processing GPR Data: {e}")
        raise

    # 4. Combine data
    combined = oil_df.join(gpr_df, how='inner')

    if combined.empty:
        raise ValueError("No overlapping dates between Oil Price and GPR data.")

    print("Last 10 records of combined data:")
    print(combined.tail(10))

    # 5. Plotting
    fig, ax1 = plt.subplots(figsize=(14,6))

    # Left Y-axis (Oil Price)
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Oil Price (USD)', color='blue')
    ax1.plot(combined.index, combined['Oil_Price'], color='blue', label='WTI Oil Price')
    ax1.tick_params(axis='y', labelcolor='blue')

    # Right Y-axis (GPR Index)
    ax2 = ax1.twinx()
    ax2.set_ylabel('Geopolitical Risk', color='red')
    
    if 'GPR' in combined.columns:
        gpr_col = 'GPR'
    else:
        # Fallback if column name is slightly different (e.g., 'gpr_index')
        gpr_col = [col for col in combined.columns if 'gpr' in col.lower()][0]
        
    ax2.plot(combined.index, combined[gpr_col], color='red', alpha=0.7, label='GPR Index')
    ax2.tick_params(axis='y', labelcolor='red')

    plt.title('WTI Oil Price vs Geopolitical Risk Index (1985-2026)')
    fig.tight_layout()
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oil_vs_gpr.png')
    fig.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Chart saved to: {output_path}")
    plt.show()

if __name__ == "__main__":
    load_and_plot_data()
