# CareerLens – AI-Based Career Path Insight & Recommendation System 🎯

CareerLens is a Streamlit-based machine learning mini project that analyzes a user's skill ratings and recommends suitable career paths.

## Features
- 🎯 AI-based career recommendation
- 🏆 Top 3 career matches
- 📊 Interactive skill profile chart
- 💡 Strength and improvement insights
- 🤖 Random Forest classifier
- 🎨 Modern Streamlit interface
- 📱 Responsive Streamlit layout

## Machine Learning
**Algorithm:** Random Forest Classifier

**Input Skills:** Python, SQL, Excel, Statistics, Communication, Problem Solving, Data Visualization, Machine Learning, Web Development, Database.

**Output:** Recommended career path.

## Project Structure

```text
CareerLens/
├── README.md
├── career_lens_dataset.csv
├── train.py
├── model.pkl
├── app.py
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
```

## Train the Model

```bash
python train.py
```

## Run Streamlit

```bash
streamlit run app.py
```

## Model Testing Accuracy

The included model was trained and evaluated using an 80/20 stratified train-test split.
The generated dataset is synthetic and intended for educational use.

## Project Type
BCA / Data Science Mini Project
