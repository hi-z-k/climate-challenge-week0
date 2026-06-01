import streamlit as st
import utils as ut
st.set_page_config(
    page_title='Climate Trend Dashboard',
    page_icon=':material/bar_chart:',
    layout='wide'
)

st.title('African Climate Trend Analysis')


with st.expander('Basic Information'):
    st.header('About the dataset')
    st.write(ut.ABOUT_DATASET_TEXT)


with st.sidebar:
    st.header('Options')
    selected_country = st.selectbox("Countries: ", ut.countries, index=0)

df = ut.load_data(selected_country)

with st.expander('Data description'):
    selected_attributes = st.multiselect(
        "Select attributes to filter",
        options=ut.numeric_attributes,
        default=ut.numeric_attributes[:3]
    )
    st.dataframe(ut.describe_dataframe(df, selected_attributes), use_container_width=True)

with st.expander('Monthly Mean Temperature Line Plot'):
    with st.container():
        aggregate_data = ut.get_monthly_aggregation(df, 'T2M', ut.aggregation['mean'])
        plt = ut.create_plot_with_slider(aggregate_data, ut.create_lineplot, key='T2M_slider')
        st.pyplot(plt)

with st.expander('Monthly Total Precipitation Bar Plot'):
    with st.container():
        aggregate_data = ut.get_monthly_aggregation(df, 'PRECTOTCORR', ut.aggregation['sum'])
        plt = ut.create_plot_with_slider(aggregate_data, ut.create_barplot, key='PRECTOTCORR_slider')
        st.pyplot(plt)

with st.expander('Correlation Heatmap'):
    with st.container():
        plt = ut.create_correlation_heatmap(df)
        st.pyplot(plt)

with st.expander('T2M vs. RH2M Scatter Plot'):
    with st.container():
        plt = ut.create_scatter_plot(df, 'T2M', 'RH2M', alpha=0.2)
        st.pyplot(plt)

with st.expander('T2M vs. RH2M Bubble Plot'):
    with st.container():
        plt = ut.create_bubble_plot(df, 'T2M', 'RH2M', 'PRECTOTCORR', alpha=0.2)
        st.pyplot(plt)

with st.expander('T2M_RANGE vs. WS2M Scatter Plot'):
    with st.container():
        plt = ut.create_scatter_plot(df, 'T2M_RANGE', 'WS2M', alpha=0.2)
        st.pyplot(plt)

with st.expander('Distribution of Precipitation'):
    with st.container():
        plt = ut.create_distribution_plot(df, 'PRECTOTCORR', log_scale=True)
        st.pyplot(plt)
