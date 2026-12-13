# 🏏 IPL Data Analysis & Match Predictor (2008-2024)

## 📌 Project Overview
An end-to-end Data Science and Analytics project analyzing 15+ years of Indian Premier League (IPL) data. This project covers Exploratory Data Analysis (EDA), interactive visualizations, a Machine Learning model to predict match winners, and a professional Tableau Dashboard.

## 📸 Project Previews

### 1. Tableau BI Dashboard (Interactive)
![Tableau Dashboard](images/dashboard.png)

### 2. Streamlit Match Predictor App
![Streamlit App](images/streamlit_app.png)

## 💡 Key Insights from the Data

Based on 15+ years of ball-by-ball data, here are the most surprising findings from this analysis:

1. **The "Toss Advantage" is a Myth:** Despite the common cricket narrative, winning the toss only translates to a match win roughly **50% of the time**. However, the data shows a massive tactical shift: teams now choose to *field first* almost 70% of the time in recent seasons, showing a strong preference for chasing.
2. **Death Overs are a Double-Edged Sword:** While the 16th to 20th overs produce the highest run rates (over 10 runs per over), they also account for the highest percentage of wickets. Teams that try to accelerate too early often collapse, proving the importance of a strong middle order.
3. **The "Home Advantage" is Real:** Venues like Wankhede Stadium and M. Chinnaswamy Stadium have the highest average 1st innings scores (often crossing 180+). However, teams winning the toss at these venues almost *always* choose to field, proving that on flat batting tracks, chasing is heavily favored.

## 📊 Interactive Tableau Dashboard
[Click here to view the live IPL Analytics Dashboard on Tableau Public](https://public.tableau.com/app/profile/zishan.ansari5795/viz/IPL_Analytics_Dashboard_2008_2024/IPLAnalyticsDashboard2008-2024?publish=yes)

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

## 📁 Repository Structure
```text
ipl-analysis/
│
├── data/                   # Raw and cleaned CSV datasets
├── notebooks/              # Jupyter Notebook with full EDA and ML training
├── outputs/                # Saved ML models (.pkl) and encoders
├── images/                 # Screenshots for README
├── app.py                  # Streamlit web application code
├── requirements.txt        # Python dependencies
└── README.md

## 🚀 How to Run Locally
1. Clone the repository:
   `git clone https://github.com/Zishan-01/ipl-analysis.git`
2. Install requirements:
   `pip install -r requirements.txt`
3. Run the Streamlit app:
   `streamlit run app.py`