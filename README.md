# 🏏 IPL Data Analysis & Match Predictor (2008-2024)

## 📌 Project Overview
An end-to-end Data Science and Analytics project analyzing 15+ years of Indian Premier League (IPL) data. This project covers Exploratory Data Analysis (EDA), interactive visualizations, a Machine Learning model to predict match winners, and a professional Tableau Dashboard.

## 📊 Interactive Tableau Dashboard
[Click here to view the live IPL Analytics Dashboard on Tableau Public](https://public.tableau.com/app/profile/zishan.ansari5795/viz/IPL_Analytics_Dashboard_2008_2024/IPLAnalyticsDashboard2008-2024?publish=yes)
![Dashboard](images/dashboard.png)

## 🛠️ Tech Stack
*   **Data Manipulation:** Pandas, NumPy
*   **Visualization:** Matplotlib, Seaborn, Plotly
*   **Machine Learning:** Scikit-Learn (Random Forest Classifier)
*   **Business Intelligence:** Tableau Public
*   **Web App:** Streamlit

## 💡 Key Insights from the Data
1. **Team Dominance:** Mumbai Indians and Chennai Super Kings are the most successful franchises historically.
2. **Toss Impact:** Winning the toss does not guarantee a win (approx. 50/50). However, teams heavily prefer to field first in recent years.
3. **Phase Dynamics:** Death overs (16-20) produce the highest run rates but also yield the most wickets.
4. **Predictive Modeling:** A Random Forest Classifier was trained on historical toss, venue, and team data to predict match winners with ~55% accuracy (T20 cricket is inherently unpredictable!).

## 🚀 How to Run Locally
1. Clone the repository:
   `git clone https://github.com/Zishan-01/ipl-analysis.git`
2. Install requirements:
   `pip install -r requirements.txt`
3. Run the Streamlit app:
   `streamlit run app.py`