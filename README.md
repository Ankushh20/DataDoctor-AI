# DataDoctor AI 🩺

### Intelligent Dataset Health & Quality Analyzer

DataDoctor AI is a Python-based data quality analysis application
that helps users identify, understand, and evaluate common
problems in datasets.

It analyzes uploaded CSV files and provides an overall dataset
health score, detailed quality metrics, visual insights, and
automated recommendations to improve data quality.

## 🚀 Features

- CSV dataset upload and analysis
- Missing value detection
- Duplicate record detection
- Statistical outlier analysis
- Correlation analysis
- Column-wise data profiling
- Dataset health score
- Individual data quality component scores
- Automated data quality recommendations
- Interactive data visualization
- JSON analysis report download

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- SciPy
- Streamlit
- Plotly
- Pytest

## 📁 Project Structure

DataDoctor-AI/
│
├── app.py
├── requirements.txt
├── pyproject.toml
├── README.md
├── .gitignore
│
├── data/
│   └── sample/
│       └── customer_data.csv
│
├── src/
│   └── datadoctor/
│       ├── analyzers/
│       │   ├── duplicates.py
│       │   ├── missing_values.py
│       │   ├── outliers.py
│       │   ├── correlation.py
│       │   └── recommendations.py
│       │
│       └── core/
│           ├── pipeline.py
│           ├── profiler.py
│           └── quality_score.py
│
└── tests/
    ├── test_missing_values.py
    ├── test_profiler.py
    ├── test_correlation.py
    ├── test_quality_score.py
    ├── test_duplicates.py
    ├── test_outliers.py
    ├── test_pipeline.py
    └── test_recommendations.py

## ⚙️ Installation

### 1. Clone the repository

git clone https://github.com/Ankushh20/DataDoctor-AI.git

### 2. Navigate into the project

cd DataDoctor-AI

### 3. Create a virtual environment

python -m venv .venv

### 4. Activate the environment

Mac/Linux:

source .venv/bin/activate

Windows:

.venv\Scripts\activate

### 5. Install dependencies

pip install -r requirements.txt

## ▶️ Run the Application

streamlit run app.py

The application will open in your browser.

## 🧪 Run Tests

pytest -q

### Test Results

44 tests passed successfully.

The test suite covers:

- Missing value analysis
- Duplicate detection
- Outlier detection
- Correlation analysis
- Dataset profiling
- Quality score calculation
- Analysis pipeline
- Recommendation engine

## 🎯 Project Objective

The goal of DataDoctor AI is to simplify dataset quality
assessment by combining statistical analysis, automated
quality checks, and actionable recommendations in one
interactive application.

## 🔮 Future Improvements

- Support for Excel and additional file formats
- Advanced anomaly detection
- Machine learning-based data quality assessment
- Automated data cleaning suggestions
- Detailed PDF reports
- Cloud deployment

## 👨‍💻 Author

Ankush Kale

GitHub: https://github.com/Ankushh20

---

Built with Python and Streamlit.
