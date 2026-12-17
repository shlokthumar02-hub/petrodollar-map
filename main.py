import os
from fredapi import Fred
import pandas as pd
import numpy as np
from dash import Dash, dcc, html
import plotly.graph_objects as go

# Load data
API_KEY = os.environ.get('FRED_API_KEY')
fred = Fred(api_key=API_KEY)
oil_data = fred.get_series('DCOILWTICO')
oil_df = pd.DataFrame(oil_data, columns=['Oil_Price'])
oil_df.index = pd.to_datetime(oil_df.index)
oil_df = oil_df.resample('MS').mean()

gpr_df = pd.read_csv('gpr.csv')
gpr_df['month'] = pd.to_datetime(gpr_df['month'])
gpr_df.set_index('month', inplace=True)

combined = oil_df.join(gpr_df, how='inner')

# Build chart
fig = go.Figure()
fig.add_trace(go.Scatter(x=combined.index, y=combined['Oil_Price'], name='WTI Oil Price', yaxis='y1'))
fig.add_trace(go.Scatter(x=combined.index, y=combined['GPR'], name='GPR Index', yaxis='y2'))
fig.update_layout(
    title='Petrodollar Tracker: Oil Price vs Geopolitical Risk',
    yaxis=dict(title='Oil Price (USD)'),
    yaxis2=dict(title='Geopolitical Risk', overlaying='y', side='right')
)

# Launch web app
app = Dash(__name__)
app.layout = html.Div([
    html.H1('Petrodollar Tracker'),
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    app.run(debug=True)
