import pandas as pd
import streamlit as st
from streamlit_option_menu import option_menu
import matplotlib.pyplot as plt
import plotly.express as px
from PIL import Image


st.set_page_config(page_title="Dashboard")
st.header('Leap Uptime Dashboard 2024')
st.subheader('Monthly Volume')

if "active_main" not in st.session_state:
    st.session_state.active_main = "Leap Uptime Dashboard"

def on_top_change(key):
    if st.session_state[key]:
        st.session_state.active_main = st.session_state[key]

def on_bottom_change(key):
    if st.session_state[key]:
        st.session_state.active_main = st.session_state[key]

menu_styles = {
    "container": {
        "padding": "0!important",
        "background-color": "#fafafa",
    },
    "icon": {"font-size": "16px"},
    "nav-link": {
        "font-size": "14px",
        "text-align": "left",
        "margin": "4px 0px",
        "border-radius": "8px",
        "--hover-color": "#eee",
    },
    "nav-link-selected": {
        "background-color": "#2b579a",
        "color": "white",
        "font-weight": "500",
    },
}

with st.sidebar:
    # 1. Top Parent Option
    option_menu(
        menu_title=None,
        options=["Leap Uptime Dashboard"],
        icons=["grid"],
        default_index=0
        if st.session_state.active_main == "Leap Uptime Dashboard"
        else None,
        manual_select=0
        if st.session_state.active_main == "Leap Uptime Dashboard"
        else -1,
        on_change=on_top_change,
        key="top_nav",
        styles=menu_styles,
    )

    # 2. Sub-items rendered right below "Leap Uptime Dashboard" when active
    sub_selected = None
    if st.session_state.active_main == "Leap Uptime Dashboard":
        sub_selected = option_menu(
            menu_title=None,
            options=[
                "User Management",
                "Setup Email Box",
                "Connector Configuration",
            ],
            icons=["person-gear", "envelope", "hdd-network"],
            default_index=0,
            key="leap_sub_nav",
            styles={
                "container": {
                    "padding": "0px 0px 0px 18px !important",
                    "background-color": "transparent",
                },
                "icon": {"font-size": "14px"},
                "nav-link": {
                    "font-size": "13px",
                    "text-align": "left",
                    "margin": "2px 0px",
                    "border-radius": "6px",
                    "color": "#555",
                    "--hover-color": "#f0f2f6",
                },
                "nav-link-selected": {
                    "background-color": "#eef4fc",
                    "color": "#2b579a",
                    "font-weight": "500",
                },
            },
        )

    # 3. Remaining Parent Options below the sub-items
    bottom_options = ["L2 Daily Issue Tracker", "Pending JIRA"]
    bottom_idx = (
        bottom_options.index(st.session_state.active_main)
        if st.session_state.active_main in bottom_options
        else -1
    )

    option_menu(
        menu_title=None,
        options=bottom_options,
        icons=["file-earmark-text", "airplane"],
        default_index=bottom_idx if bottom_idx != -1 else None,
        manual_select=bottom_idx,
        on_change=on_bottom_change,
        key="bottom_nav",
        styles=menu_styles,
    )


# Add a simple example
#st.write("Welcome to the LEAP Uptime Dashboard for Year 2024")

# Load DataFrame
excel_file = 'Sample.xlsx'
sheet_name = 'Monthly_Volume'
sheet_name_1 = 'Other_App_Monthly_Volume'

monthly_volume = pd.read_excel(excel_file,
                   sheet_name,
                   usecols = 'A:G',
                   header = 0)

other_app_monthly_volume = pd.read_excel(excel_file,
                                     sheet_name_1,
                                     usecols = 'A:D',
                                     header = 0)

month = monthly_volume['Month_Num'].unique().tolist()

selected_option = st.slider(
                  "Month: ",
                  min_value=min(month),
                  max_value=max(month),
                  value=(min(month),max(month))
)

mask = (monthly_volume['Month_Num'].between(*selected_option))
#number_of_results = monthly_volume[mask].shape[0]
#st.markdown(f'*Available Results: {number_of_results}*')

monthly_volume_grouped = monthly_volume[mask].groupby(by=['Month','Application','Applications Created','RNA Completed','Payment Completed','Doc Uploaded']).count()[['Month_Num']]
monthly_volume_grouped = monthly_volume_grouped.rename(columns = {'Month': 'Applications Created'})
monthly_volume_grouped = monthly_volume_grouped.reset_index()   

other_app_mask = (other_app_monthly_volume['Other_App_Month_Num'].between(*selected_option))

other_app_monthly_volume_grouped = other_app_monthly_volume[other_app_mask].groupby(by=['Other App Month','Other_Application','Leads Count']).count()[['Other_App_Month_Num']]
other_app_monthly_volume_grouped = other_app_monthly_volume_grouped.rename(columns = {'Other App Month': 'Leads Count'})
other_app_monthly_volume_grouped = other_app_monthly_volume_grouped.reset_index()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Applications Created",
    "RNA Completed",
    "Payment Completed",
    "Document Upload",
    "Other Applications"
])

with tab1:

    app_his_chart = px.histogram(monthly_volume_grouped,
                             x = 'Month',
                             y = 'Applications Created',
                             color='Application',
                             color_discrete_sequence=['aquamarine','teal'],
                             barmode='group',
                             title='Applications Created'
                             )

    app_his_chart.update_layout(yaxis_title="Applications Created")
    app_his_chart.update_xaxes(categoryorder='array', categoryarray= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])

    st.plotly_chart(app_his_chart)

## RNA Completed Chart
with tab2:
    rna_his_chart = px.histogram(monthly_volume_grouped,
                   x = 'Month',
                   y = 'RNA Completed',
                   color='Application',
                   color_discrete_sequence=['aquamarine','teal'],
                   barmode='group',
                   title = 'RNA Completed')

    rna_his_chart.update_layout(yaxis_title="RNA Completed")
    rna_his_chart.update_xaxes(categoryorder='array', categoryarray= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])

    st.plotly_chart(rna_his_chart)

## Payment Completed Chart
with tab3:
    pay_his_chart = px.histogram(monthly_volume_grouped,
                   x = 'Month',
                   y = 'Payment Completed',
                   color='Application',
                   color_discrete_sequence=['aquamarine','teal'],
                   barmode='group',
                   title = 'Payment Completed')

    pay_his_chart.update_layout(yaxis_title="Payment Completed")
    pay_his_chart.update_xaxes(categoryorder='array', categoryarray= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])

    st.plotly_chart(pay_his_chart)

## Document Upload Chart
with tab4:
    doc_his_chart = px.histogram(monthly_volume_grouped,
                   x = 'Month',
                   y = 'Doc Uploaded',
                   color='Application',
                   color_discrete_sequence=['aquamarine','teal'],
                   barmode='group',
                   title = 'Document Upload')

    doc_his_chart.update_layout(yaxis_title="Document Uploaded")
    doc_his_chart.update_xaxes(categoryorder='array', categoryarray= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])

    st.plotly_chart(doc_his_chart)

with tab5:
    other_his_chart = px.histogram(other_app_monthly_volume_grouped,
                   x = 'Other App Month',
                   y = 'Leads Count',
                   color='Other_Application',
                   color_discrete_sequence=['khaki','gold','deepskyblue'],
                   barmode='group',
                   title = 'Other Applications Lead Count')

    other_his_chart.update_layout(yaxis_title="Leads Count")
    other_his_chart.update_xaxes(categoryorder='array', categoryarray= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])

    st.plotly_chart(other_his_chart)

## Daily Volume and Uptime Trend

st.subheader('Daily Volume and Uptime Trend')

uptime_sheet_name = 'EApp MTD Uptime Trend'

uptime_df = pd.read_excel(excel_file,
                       uptime_sheet_name,
                       usecols = 'A:AD',
                       header = 0)

#st.dataframe(uptime_df)

month_uptime = uptime_df['Month'].unique().tolist()

selected_month = st.selectbox(
                  "Select a Month: ",
                  month_uptime,
                  index=len(month_uptime) - 1
)

filtered_data = uptime_df[uptime_df['Month'] == selected_month]

## EApp/MApp Uptime Chart

#col1, col2 = st.columns(2)

#with col1:
#    eapp_uptime_bar_chart = px.bar(filtered_data, x='Date', y='EApp/MApp Daily Volume', title=f'EApp/MApp Daily Volume for {selected_month}')
#    eapp_uptime_bar_chart.update_xaxes(tickangle=90)

#    st.plotly_chart(eapp_uptime_bar_chart)

#with col2:
#    eapp_uptime_line_chart = px.line(filtered_data, x='Date', y='EApp/MApp Production UpTime', title=f'EApp/MApp Uptime Graph for {selected_month}')
#    st.plotly_chart(eapp_uptime_line_chart)


## EApp D2C Uptime Chart

col3, col4 = st.columns(2)

with col3:
    d2c_uptime_bar_chart = px.bar(filtered_data, x='Date', y='EAppD2C Daily Volume', title=f'EApp D2C Daily Volume for {selected_month}')
    
    d2c_uptime_bar_chart.update_xaxes(tickangle=90)

    st.plotly_chart(d2c_uptime_bar_chart)

with col4:
    d2c_uptime_line_chart = px.line(filtered_data, x='Date', y='EAppD2C Production UpTime', title=f'EApp D2C Uptime Graph for {selected_month}')
    st.plotly_chart(d2c_uptime_line_chart)


## LMS Uptime Chart

col5, col6 = st.columns(2)

with col5:
    lms_uptime_bar_chart = px.bar(filtered_data, x='Date', y='LMS Daily Volume', title=f'Lead Flow Daily Volume for {selected_month}')
    lms_uptime_bar_chart.update_xaxes(tickangle=90)

    st.plotly_chart(lms_uptime_bar_chart)

with col6:
    lms_uptime_line_chart = px.line(filtered_data, x='Date', y='LMS Production UpTime', title=f'Lead Flow Uptime Graph for {selected_month}')
    st.plotly_chart(lms_uptime_line_chart)


## Insta Verify Uptime Chart

col7, col8 = st.columns(2)

with col7:
    insta_uptime_bar_chart = px.bar(filtered_data, x='Date', y='Insta Verify Daily Volume', title=f'InstaVerify Daily Volume for {selected_month}')
    insta_uptime_bar_chart.update_xaxes(tickangle=90)

    st.plotly_chart(insta_uptime_bar_chart)

with col8:
    insta_uptime_line_chart = px.line(filtered_data, x='Date', y='Insta Verify Production UpTime', title=f'InstaVerify Uptime Graph for {selected_month}')
    st.plotly_chart(insta_uptime_line_chart)

## Sales Buddy Uptime Chart

col9, col10 = st.columns(2)

with col9:
    sales_buddy_uptime_bar_chart = px.bar(filtered_data, x='Date', y='Sales Buddy Daily Volume', title=f'Sales Buddy Daily Volume for {selected_month}')
    sales_buddy_uptime_bar_chart.update_xaxes(tickangle=90)

    st.plotly_chart(sales_buddy_uptime_bar_chart)

with col10:
    sales_uptime_line_chart = px.line(filtered_data, x='Date', y='Sales Buddy Production UpTime', title=f'Sales Buddy Uptime Graph for {selected_month}')
    st.plotly_chart(sales_uptime_line_chart)


## Service Buddy Uptime Chart

col11, col12 = st.columns(2)

with col11:
    service_buddy_uptime_bar_chart = px.bar(filtered_data, x='Date', y='Service Buddy Daily Volume', title=f'Service Buddy Daily Volume for {selected_month}')
    service_buddy_uptime_bar_chart.update_xaxes(tickangle=90)

    st.plotly_chart(service_buddy_uptime_bar_chart)

with col12:
    service_buddy_uptime_line_chart = px.line(filtered_data, x='Date', y='Service Buddy Production UpTime', title=f'Service Buddy Uptime Graph for {selected_month}')
    st.plotly_chart(service_buddy_uptime_line_chart)

## LEAP Uptime Chart

col13, col14 = st.columns(2)

with col13:
    leap_uptime_bar_chart = px.bar(filtered_data, x='Date', y='Leap Daily Volume', title=f'LEAP Daily Volume for {selected_month}')
    leap_uptime_bar_chart.update_xaxes(tickangle=90)

    st.plotly_chart(leap_uptime_bar_chart)

with col14:
    leap_uptime_line_chart = px.line(filtered_data, x='Date', y='Leap Production UpTime', title=f'LEAP Uptime Graph for {selected_month}')
    st.plotly_chart(leap_uptime_line_chart)

## MTD Application Uptime Trend

st.subheader('MTD Application Uptime Trend')

#st.dataframe(mtd_uptime_df)

# MTD Application Uptime Chart

mtd_uptime_his_chart = px.histogram(filtered_data,
                       x = 'Application',
                       y = 'Values',
                       color='Production UpTime/ Production DownTime',
                       facet_col='Month',
                       color_discrete_sequence=['green','red'],
                       barmode='group',
                       title = f'MTD Application Uptime for {selected_month}')

mtd_uptime_his_chart.update_layout(yaxis_title="Production Uptime and Downtime")

st.plotly_chart(mtd_uptime_his_chart)

## Daily Channel Wise UpTime

st.subheader('Channel Wise Uptime Trend')

channel_sheet_name = 'Channel'

channel_uptime_df = pd.read_excel(excel_file,
                       channel_sheet_name,
                       usecols = 'A:D',
                       header = 0)

channel_month_uptime = channel_uptime_df['Month'].unique().tolist()

channel_selected_month = st.selectbox(
                  "Select a Month: ",
                  channel_month_uptime,
                  index=len(channel_month_uptime) - 1,
                  key= 'unique_key_1'
)

channel_filtered_data = channel_uptime_df[channel_uptime_df['Month'] == channel_selected_month]


channel_uptime_his_chart = px.histogram(
                           channel_filtered_data,
                           x="Channel Name",                                  
                           y="Values",                                     
                           color="Production UpTime/ Production DownTime",  
                           facet_col="Month", 
                           color_discrete_sequence=['green','red'],                              
                           barmode="group",                                 
                           title=f"Channel Wise UpTime for {channel_selected_month}",
                           labels={"Values": "Values", "Channel Name": "Channel"}
)

#st.dataframe(channel_uptime_df)

channel_uptime_his_chart.update_layout(yaxis_title="Production Uptime and Downtime")

st.plotly_chart(channel_uptime_his_chart)