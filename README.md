# 🔍 Data Detective Competition

## Intelligent Data Cleaning and Business Analytics Dashboard

Data Detective is a Python-based data analytics application that transforms raw e-commerce data into meaningful business insights through data cleaning, interactive visualizations, and a rule-based question-answering assistant.

## 📌 Problem Statement

Raw datasets often contain missing values, duplicate records, inconsistent formats, and incorrect data types. These issues make data analysis difficult and can affect the reliability of business decisions.

Data Detective simplifies this process by cleaning structured data and presenting analytical results through an easy-to-understand web dashboard.

## 🎯 Objectives

- Clean and process raw e-commerce data.
- Identify common data-quality issues.
- Generate meaningful business insights.
- Visualize analytical results.
- Allow users to explore cleaned transaction records.
- Answer supported business questions through a rule-based assistant.

## ✨ Key Features

### Data Cleaning
- Processing raw CSV datasets using Pandas.
- Handling common data-quality issues.
- Saving cleaned data separately from raw data.

### Business Analytics
- Revenue and sales performance analysis.
- Category-based comparisons.
- Order and quantity analysis.
- Business performance metrics.

### Interactive Dashboard
- Dynamic KPI cards.
- Data visualizations.
- Searchable transaction records.
- Independently scrollable dataset table.
- Cleaned CSV download.
- Data quality report.

### Data Detective Agent
- Chat-style question-answering interface.
- Rule-based question identification.
- Responses based on calculated dataset insights.
- Support for predefined analytical questions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Pandas | Data cleaning and analysis |
| Flask | Web application framework |
| HTML5 | Dashboard structure |
| CSS3 | Dashboard styling |
| JavaScript | Dashboard interactions and assistant logic |
| Jinja2 | Dynamic data rendering |
| CSV | Dataset storage |
| Git and GitHub | Version control |

## 📸 Dashboard Screenshots

### Main Dashboard

![Main Dashboard](screenshots/dashboard.png)

### Business Analytics

![Business Analytics](screenshots/analytics.png)

### Data Quality Report

![Data Quality Report](screenshots/data-quality.png)

### Data Detective Agent

![Data Detective Agent](screenshots/data-detective-agent.png)

### Cleaned Dataset

![Cleaned Dataset](screenshots/cleaned-dataset.png)

## 🏗️ Project Architecture

```text
Raw E-commerce CSV
         |
         v
Data Cleaning (Python + Pandas)
         |
         v
Cleaned CSV Dataset
         |
         v
Flask Backend
         |
         v
HTML / CSS / JavaScript Dashboard
         |
         +-- Business Analytics
         +-- Data Quality Report
         +-- Transaction Records
         +-- Rule-based Assistant
```

## 📂 Project Structure

```text
Data-Detective-Competition/
├── app.py
├── clean_data.py
├── Ecommerce_raw.csv
├── cleaned_ecommerce.csv
├── templates/
│   └── dashboard.html
├── screenshots/
│   ├── dashboard.png
│   ├── analytics.png
│   ├── data-quality.png
│   ├── data-detective-agent.png
│   └── cleaned-dataset.png
├── requirements.txt
├── .gitignore
└── README.md
```

> Dataset files are excluded from the public repository. Authorized users must provide the required CSV files locally.

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/sabiasiddiqua8-png/Data-Detective-Competition.git
```

### 2. Navigate to the project directory

```bash
cd Data-Detective-Competition
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Alternatively:

```bash
python -m pip install flask pandas
```

### 4. Add the required dataset

Place the authorized CSV dataset files inside the project directory.

### 5. Run the application

```bash
python app.py
```

Open the local address displayed in the terminal, typically:

```text
http://127.0.0.1:5000
```

## 🔍 How the Application Works

1. The application reads the raw dataset using Pandas.
2. Data-cleaning operations process the dataset.
3. The cleaned dataset is saved as a separate CSV file.
4. Python calculates analytical metrics.
5. Flask passes the results to the dashboard.
6. Users explore the data through visualizations and transaction records.
7. The rule-based assistant displays answers to supported questions.

## 💬 Example Questions

- Which category generated the highest revenue?
- Which category has the most orders?
- Which category has the highest quantity sold?
- What is the total revenue?
- What is the average order value?

Supported questions depend on the implemented assistant rules.

## 📊 Data Quality

The application examines common data-quality problems, such as missing values and duplicate records, and presents the available results in the dashboard.

The purpose is to help users understand the condition of the data before relying on analytical results.

## 🚀 Future Enhancements

- Natural language processing for flexible questions.
- LLM-powered data analysis.
- Automated causal analysis of sales trends.
- Support for multiple dataset formats.
- Advanced anomaly detection.
- Additional predictive analytics.
- Deployment to a cloud platform.

## ⚠️ Limitations

- The current assistant uses predefined rules rather than a trained generative AI model.
- Supported analysis depends on the dataset structure and implemented logic.
- Identifying the exact cause of sales changes requires additional supporting data.

## 📜 License

No open-source license has been added yet. All rights are reserved by the project owner unless otherwise specified.
