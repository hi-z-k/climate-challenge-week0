import streamlit as st
import utils as ut
import analysis as eda
import sections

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

for section in sections.get_sections(df):
    ut.create_eda_section(
        title=section['title'],
        plotter=section['plotter'],
        country=selected_country
    )