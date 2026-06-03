import utils as ut

def get_sections(df):
    return [
        {
            'title': 'Monthly Mean Temperature Line Plot',
            'plotter': lambda: ut.create_plot_with_slider(
                ut.get_monthly_aggregation(df, 'T2M', ut.aggregation['mean']),
                ut.create_lineplot,
                key='T2M_slider'
            )
        },
        {
            'title': 'Monthly Total Precipitation Bar Plot',
            'plotter': lambda: ut.create_plot_with_slider(
                ut.get_monthly_aggregation(df, 'PRECTOTCORR', ut.aggregation['sum']),
                ut.create_barplot,
                key='PRECTOTCORR_slider'
            )
        },
        {
            'title': 'Correlation Heatmap',
            'plotter': lambda: ut.create_correlation_heatmap(df)
        },
        {
            'title': 'T2M vs. RH2M Scatter Plot',
            'plotter': lambda: ut.create_scatter_plot(df, 'T2M', 'RH2M', alpha=0.2)
        },
        {
            'title': 'T2M vs. RH2M Bubble Plot',
            'plotter': lambda: ut.create_bubble_plot(df, 'T2M', 'RH2M', 'PRECTOTCORR', alpha=0.2)
        },
        {
            'title': 'T2M_RANGE vs. WS2M Scatter Plot',
            'plotter': lambda: ut.create_scatter_plot(df, 'T2M_RANGE', 'WS2M', alpha=0.2)
        },
        {
            'title': 'Distribution of Precipitation',
            'plotter': lambda: ut.create_distribution_plot(df, 'PRECTOTCORR', log_scale=True)
        }
    ]