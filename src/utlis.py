import pandas as pd
from IPython.display import display, Markdown


def md(string):
    return display(Markdown(string))

def render(df):
    return (df.style
        .format(precision=2)
        .hide(axis="index")
        .set_table_styles([
            {'selector': 'th', 'props': [('background-color', '#34495E'), 
                                         ('color', 'white'), 
                                         ('text-align', 'center')]},
            {'selector': 'td', 'props': [('text-align', 'center'), 
                                         ('padding', '8px'), 
                                         ('color', 'black')]},
            {'selector': 'tr:nth-child(even)', 'props': [('background-color', '#f2f2f2')]},
            {'selector': 'tr:nth-child(odd)', 'props': [('background-color', '#ffffff')]}
        ])
    )