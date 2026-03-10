from backend import get_data
import plotly.express as px
import streamlit as st

# Add title, text input, slider, selectbox and subheader
st.title("Weather Forecast for the Next Days")

place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of forecasted days")
option = st.selectbox("Select data to view", ("Temperature", "Sky"))


# Get the temperature or sky data from the backend
if place:
    try:
        filtered_data = get_data(place, days)

        st.subheader(f"Temperature for the next {days} days in {place}")

        # Create a plot
        if option == "Temperature":
            temperatures = [dict["main"]["temp"] /
                            10 for dict in filtered_data]
            dates = [dict["dt_txt"] for dict in filtered_data]

            figure = px.line(x=dates, y=temperatures, labels={
                "x": "Date", "y": "Temperature (C)"})
            st.plotly_chart(figure_or_data=figure)

        if option == "Sky":
            sky_conditions = [dict["weather"][0]["main"]
                              for dict in filtered_data]
            images = {"Clear": "images/clear.png",
                      "Clouds": "images/cloud.png",
                      "Rain": "images/rain.png",
                      "Snow": "images/snow.png"}

            image_paths = [(images[condition]) for condition in sky_conditions]
            st.image(image_paths, width=115)

    except KeyError:
        st.subheader("Opps...That place does not exist ❌")
