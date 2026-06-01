import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


countries = ['Ethiopia', 'Kenya', 'Sudan', 'Tanzania', 'Nigeria']
aggregation = {
    'sum': lambda x: x.sum(),
    'mean': lambda x: x.mean()
}

ABOUT_DATASET_TEXT = '''
The dataset employed in this analysis comprises historical climate observations
sourced from the NASA Prediction of Worldwide Energy Resources (NASA POWER) database.

Spanning January 2015 to March 2026,
the data captures daily meteorological measurements
for five African nations:
Ethiopia, Kenya, Sudan, Tanzania, and Nigeria.

Each daily record includes twelve variables:
- Year and day-of-year
- Temperature metrics (mean, max, min, range)
- Bias-corrected precipitation
- Relative and specific humidity
- Mean and maximum wind speed
- Surface pressure

The dataset uses -999 to flag missing measurements,
requiring systematic cleaning before analysis.

When properly processed,
this timeseries enables seasonal pattern detection,
extreme event frequency analysis,
climate anomaly calculations,
and cross-country vulnerability rankings.

These insights support Ethiopia's data-driven position
as it prepares to host COP32 in Addis Ababa.
'''



@st.cache_data
def load_data(country):
    return pd.read_csv(f"../data/{country}_clean.csv")

numeric_attributes = sorted(load_data('Ethiopia').columns.difference(['YEAR', 'DOY', 'MONTH','COUNTRY','DATE']))

def describe_dataframe(df, attributes=None):
    if attributes or len(attributes):
        return df[attributes].describe()
    return df[numeric_attributes].describe()

def get_monthly_aggregation(df, variable, agg_method):
    monthly_agg = df.groupby(["YEAR", "MONTH"])[variable].agg(agg_method)
    
    monthly_agg = monthly_agg.reset_index()
    monthly_agg["MONTH_NUM"] = range(1, len(monthly_agg) + 1)
    monthly_agg = monthly_agg.set_index("MONTH_NUM")
    monthly_agg = monthly_agg.drop(["YEAR", "MONTH"], axis=1)
    
    max_val = monthly_agg[variable].max()
    max_idx = monthly_agg[variable].idxmax()
    min_val = monthly_agg[variable].min()
    min_idx = monthly_agg[variable].idxmin()
    
    return {
        'frame': monthly_agg,
        'values': {
            'max_value': max_val,
            'max_index': max_idx,
            'min_value': min_val,
            'min_index': min_idx
        }
    }

def create_lineplot(df, figsize=(12, 4)):
    variable = df.columns[0]
    
    plt.figure(figsize=figsize)
    plt.xticks(rotation=45)
    
    df[variable].plot(kind="line")
    
    plt.title(f'Monthly {variable}')
    plt.xlabel('Month Number')
    plt.ylabel(variable)
    plt.grid(True, alpha=0.3)
    
    return plt


def create_barplot(df, figsize=(12, 4)):
    variable = df.columns[0]
    
    plt.figure(figsize=figsize)
    plt.xticks(rotation=45)
    
    bar = sns.barplot(
        data=df,
        x="MONTH_NUM",
        y=variable,
        hue=variable,
        legend=False
    )
    
    bar.xaxis.set_major_locator(ticker.MultipleLocator(12))

    
    plt.title(f'Monthly {variable}')
    plt.xlabel('Month Number')
    plt.ylabel(variable)
    
    return plt



def _filter_by_years(aggregate_data, start_year, end_year):
    df = aggregate_data['frame'].copy()
    
    df['YEAR'] = ((df.index - 1) / 12 + 2015).astype(int)
    df['MONTH'] = (df.index - 1) % 12 + 1
    
    filtered_df = df[(df['YEAR'] >= start_year) & (df['YEAR'] <= end_year)]
    filtered_df = filtered_df.drop(['YEAR', 'MONTH'], axis=1)
    
    return filtered_df


def create_plot_with_slider(aggregate_data, plot_function, key):
    min_year = 2015
    max_year = 2026
    
    selected_years = st.slider(
        "Select Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        step=1,
        key=key
    )
    
    filtered_df = _filter_by_years(aggregate_data, selected_years[0], selected_years[1])
    
    return plot_function(filtered_df)