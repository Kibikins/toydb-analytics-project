from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd
import numpy as np
import dash_bootstrap_components as dbc

# 1. Load sample data
df = pd.read_csv('/Users/nakiasmith/Documents/toydb-analytics-project/toydb-analytics-project/toystoredata.csv')

# 1a. Add calculated columns for charts
df['gross_margin_percent'] = np.trunc((df['total_sales'] - df['total_cogs']) / df['total_sales'] * 100)
df['average_order_value'] = np.trunc(df['total_sales'])/ df['total_orders']
df['units_per_order'] = df['total_items_purchased'] / df['total_orders']
df['conversion_rate'] = df['total_orders'] / df['total_users'] * 100
df['year'] = df['created_month'].str[:4]

# 2. Initialize the Dash app
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# 3. Create charts
fig = px.line(
    df,
    x="created_month",
    y="gross_margin_percent",
    markers=True,
    title="Gross Margin vs. Month"
)
fig1 = px.bar(
    df,
    x="created_month",
    y="average_order_value",
    title="Average Order Value vs. Month"
)
fig2 = px.line(
    df,
    x="created_month",
    y="units_per_order",
    markers=True,
    title="Units per Order vs. Month"
)
fig3 = px.bar(
    df,
    x="created_month",
    y="conversion_rate",
    title="Conversion Rate vs. Month"
)

# 4. Define the dashboard layout
app.layout = dbc.Container([
    html.H2("Toy Store KPI Dashboard", className="my-4 text-center"),
    
    # Row 1: Two side-by-side charts (6 out of 12 grid columns each)
    dbc.Row([
        dbc.Col(dcc.Graph(figure=fig), md=6),
        dbc.Col(dcc.Graph(figure=fig1), md=6),
    ], className="mb-4"),
    
    # Row 2: One full-width chart (12 out of 12 grid columns)
    dbc.Row([
        dbc.Col(dcc.Graph(figure=fig2), md=6),
        dbc.Col(dcc.Graph(figure=fig3), md=6),
    ])
], fluid=True)

   

# 5. Run the local server
if __name__ == '__main__':
    app.run(debug=True)
