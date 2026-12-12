import streamlit as st
import pandas as pd
import joblib

# 1. Load the model and all encoders
model = joblib.load('outputs/ipl_winner_model.pkl')
le = joblib.load('outputs/team_label_encoder.pkl')
venue_encoder = joblib.load('outputs/venue_encoder.pkl')
toss_encoder = joblib.load('outputs/toss_encoder.pkl')

st.title("🏏 IPL Match Winner Predictor")
st.write("Select the match conditions below to see who the Machine Learning model predicts will win!")

# 2. Create the UI Dropdowns
teams = ["Mumbai Indians", "Chennai Super Kings", "Royal Challengers Bengaluru", 
         "Kolkata Knight Riders", "Delhi Capitals", "Punjab Kings", "Rajasthan Royals", 
         "Sunrisers Hyderabad", "Gujarat Titans", "Lucknow Super Giants"]

# Get venues directly from the encoder so we don't miss any
venues = list(venue_encoder.classes_)

team1 = st.selectbox("Select Team 1", teams)
team2 = st.selectbox("Select Team 2", teams)
toss_winner = st.selectbox("Who won the toss?", [team1, team2])
toss_decision = st.radio("Toss Decision", ["bat", "field"])
venue = st.selectbox("Select Venue", venues)

# 3. The Prediction Logic
if st.button("Predict Winner"):
    if team1 == team2:
        st.error("Team 1 and Team 2 cannot be the same!")
    else:
        # Create a dataframe with the user's inputs
        match_data = pd.DataFrame({
            'team1': [team1], 
            'team2': [team2], 
            'toss_winner': [toss_winner], 
            'toss_decision': [toss_decision], 
            'venue': [venue]
        })
        
        # Encode the text to numbers (using the saved encoders)
        match_data['team1'] = le.transform(match_data['team1'])
        match_data['team2'] = le.transform(match_data['team2'])
        match_data['toss_winner'] = le.transform(match_data['toss_winner'])
        match_data['venue'] = venue_encoder.transform(match_data['venue'])
        match_data['toss_decision'] = toss_encoder.transform(match_data['toss_decision'])
        
        # Make the prediction
        prediction_encoded = model.predict(match_data)
        predicted_winner = le.inverse_transform(prediction_encoded)[0]
        
        # Display the result beautifully
        st.success(f"🏆 The Model Predicts: **{predicted_winner}** will win!")
        st.balloons() # Adds a fun little animation