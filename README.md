# 🛍️ Shopping Trends Analytics Dashboard

An interactive Streamlit dashboard analyzing 3,900 customer shopping transactions with dynamic filters and Plotly visualizations.

## 📊 Features
- KPI metrics: Total customers, Revenue, Avg Purchase, Avg Rating
- Revenue breakdown by Category, Season, Age Group, Gender
- Payment method & Purchase frequency analysis
- Rating distribution
- Top 10 States & Products
- Age vs Purchase scatter plot
- Discount & Promo Code impact
- Raw data explorer with CSV download

## 🚀 Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🌐 Deploy on Streamlit Cloud
1. Push to GitHub
2. Go to share.streamlit.io
3. Connect repo → select `app.py` → Deploy

## 📁 File Structure
```
shopping_dashboard/
├── app.py                  # Main Streamlit app
├── shopping_trends.xlsx    # Dataset
├── requirements.txt        # Dependencies
├── .gitignore
└── README.md
```
