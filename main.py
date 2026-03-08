import streamlit as st
import plotly.express as px

st.title("Weather Forecast for the Next Days")

place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select data to view", ("Temperature", "Sky"))

if place and days:
    st.subheader(f"Temperature for the next {days} days in {place}")


def get_data(days):
    dates = ["2022-07-10", "2022-07-11",
             "2022-07-12", "2022-07-13", "2022-07-14"]
    temperatures = [27, 34, 32, 30, 29]
    temperatures = [days * i for i in temperatures]

    return dates, temperatures


d, t = get_data(days)

figure = px.line(x=d, y=t, labels={"x": "Date", "y": "Temperature (C"})
st.plotly_chart(figure_or_data=figure)
