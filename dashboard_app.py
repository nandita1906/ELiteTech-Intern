# Task 2: Dash Dashboard for GDP and Life Expectancy
# Author: Nandita Roy

import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# Sample Data
data = {
    'Country': ['USA', 'USA', 'USA', 'India', 'India', 'India', 'China', 'China', 'China'],
    'Year': [2000, 2010, 2020]*3,
    'GDP per Capita': [36630, 48454, 63851, 400, 1400, 2100, 800, 4000, 10600],
    'Life Expectancy': [77, 78, 79, 63, 66, 69, 72, 75, 78]
}
df = pd.DataFrame(data)

# Initialize Dash app
app = dash.Dash(__name__)

# Figures
fig_gdp = px.line(df, x='Year', y='GDP per Capita', color='Country', markers=True,
                  title="GDP per Capita Over Time", line_shape='spline', template='plotly_dark')
fig_life = px.line(df, x='Year', y='Life Expectancy', color='Country', markers=True,
                   title="Life Expectancy Over Time", line_shape='spline', template='plotly_dark')

# Layout
app.layout = html.Div(style={'backgroundColor':'#1E1E1E','fontFamily':'Segoe UI'}, children=[
    html.H1("Global Metrics Dashboard", style={'textAlign':'center','color':'white','padding':'20px'}),
    
    html.Div([
        dcc.Graph(id='gdp-graph', figure=fig_gdp, style={'borderRadius':'10px','backgroundColor':'#2A3F5F'}),
        dcc.Graph(id='life-graph', figure=fig_life, style={'borderRadius':'10px','backgroundColor':'#2A3F5F'})
    ], style={'display':'flex','flexWrap':'wrap','gap':'20px','justifyContent':'space-around'}),
    
    html.Footer("Developed with ❤️ by Nandita Roy (EliteTech Intern)", 
                style={'textAlign':'center','color':'white','padding':'15px','fontStyle':'italic'})
])

if __name__ == '__main__':
    app.run_server(debug=True)
