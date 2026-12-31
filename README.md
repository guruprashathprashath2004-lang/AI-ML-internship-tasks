# AI-ML-internship-tasks

## Day 1: student Management System
Console-based menu-driven app built with Python.

**Run:** `python day1-student-Management-System/student Management System.py`

**Features:** Add, View, Search, Update, Delete, Grade Report
**Bonus:** ID and marks validation, auto grades, average marks, top performer

## Day 2: Mathematics for Machine Learning
Student exam score analysis using Python and Matplotlib.

**Run:** `python day2-math-for-ml/student_score_analysis.py`
**Requires:** `pip install matplotlib`

**Features:** Mean, median, variance, min/max, pass/fail percentage,
probability analysis, bar/line/histogram/scatter graphs

## Day 3: NumPy Basics
Student dataset management using NumPy arrays.

**Run:** `python Day3-NumPy-Basics/student_dataset.py`
**Requires:** `pip install numpy`

**Features:** 20-student dataset (ID, age, 4 subject marks), shape/ndim/size/dtype,
Python list vs NumPy comparison, subject averages, 3D array for two classrooms

## Day 4: NumPy Indexing & Slicing
Hospital Patient Record Explorer using NumPy indexing, slicing and boolean filtering.

**Run:** `python Day4-NumPy-Indexing-Slicing/patient_explorer.py`
**Requires:** `pip install numpy`

**Features:** First/last patient, BP column, Age and BMI columns, patients 5-15,
high BP patients, senior citizens (Age > 60), bonus: high BP and high sugar

## Day 5: NumPy Operations & Statistics
Sales Analytics Dashboard (console) using NumPy arithmetic and statistics.

**Run:** `python Day5-NumPy-Operations-Statistics/sales_dashboard.py`
**Requires:** `pip install numpy`

**Features:** Total and average revenue, highest and lowest sales, profit percentage,
best and worst selling product, bonus: top 5 products by revenue

## Day 6: NumPy Reshaping, Filtering & Broadcasting
Employee Salary Data Cleaning System using NumPy.

**Run:** `python Day6-NumPy-Reshaping-Filtering-Broadcasting/<your_file>.py`
**Requires:** `pip install numpy`

**Features:** Replace negative salaries, 10% salary increase (broadcasting),
performance > 90 filter, above-average salary filter, reshape, transpose,
bonus: cleaned dataset exported as CSV

## Day 7: Complete NumPy Mini Project
AI Data Preprocessing Pipeline using NumPy (Student Performance dataset, 100 records).

**Run:** `python Day7-NumPy-Mini-Project/<your_file>.py`
**Requires:** `pip install numpy`

**Pipeline:** create dataset, explore, clean invalid values, handle missing data,
filter records, statistics, reshape and broadcasting (normalization),
summary statistics, save processed dataset (CSV and npy)

## Day 8: Understanding Vectors & Embeddings
Text-to-Vector Explorer using manual 2D word vectors (20 words, 5 categories).

**Run:** `python Day8-Vectors-and-Embeddings/<your_file>.py`
**Requires:** `pip install numpy matplotlib`

**Features:** Display words, vectors and dimensions, compare two vectors,
Euclidean distance, closest pair and nearest words, bonus: 2D Matplotlib visualization

## Day 9: Vector Similarity
Document Similarity Analyzer using cosine similarity (10 documents, 5-topic vectors).

**Run:** `python Day9-Vector-Similarity/document_similarity.py`
**Requires:** `pip install numpy`

**Features:** Query vector input, cosine similarity with every document,
ranking, top 3 results, bonus: similarity matrix of all documents

## Day 10: Text Embeddings & Semantic Meaning
Semantic Sentence Matcher using sentence-transformers (all-MiniLM-L6-v2) with 30 sentences.

**Run:** `python Day10-Semantic-Sentence-Matcher/sentence_matcher.py`
**Requires:** `pip install sentence-transformers numpy` (model downloads on first run)

**Features:** Sentence embeddings (384 dimensions), embeddings saved and reused,
query embedding, cosine similarity, ranking, top 5 semantic matches

## Day 11: Vector Search
Mini Semantic Search Engine using sentence-transformers (50 documents, 5 categories).

**Run:** `python Day11-Mini-Semantic-Search-Engine/semantic_search.py`
**Requires:** `pip install sentence-transformers numpy`

**Features:** Query embedding, cosine similarity, ranking, top 5 results,
bonus: category filter, similarity scores, add new documents

## Day 12: Complete AI Embedding Project
AI Knowledge Base Search System with chunking, embeddings, semantic search, threshold and answer generation.

**Run:** `python Day12-AI-Knowledge-Base/knowledge_base.py`
**Requires:** `pip install sentence-transformers numpy`

## Day 13: Pandas Introduction + Series
Student Data Explorer using Pandas Series (names, ages, Python marks, AI marks).

**Run:** `python Day13-Pandas-Series/student_data_explorer.py`
**Requires:** `pip install pandas`

**Features:** Display all students, highest and lowest marks, average marks,
students scoring above 75, number of passing students, bonus: custom index with student IDs

## Day 14: DataFrames + Rows & Columns
Employee Dataset Manager using Pandas DataFrame (10 employees, 7 columns).

**Run:** `python Day14-DataFrames/employee_dataset_manager.py`
**Requires:** `pip install pandas`

**Features:** Display full dataset, selected columns, first 5 and last 5 employees,
add Bonus column, rename Salary to Base_Salary, remove a column,
select an employee using loc and iloc, bonus: Total_Salary column

## Day 15: CSV Handling
Sales CSV Analyzer using Pandas (read_csv and to_csv).

**Run:**
1. `python Day15-CSV-Handling/create_sales_data.py` (creates sales_data.csv with 120 records)
2. `python Day15-CSV-Handling/sales_analyzer.py`

**Requires:** `pip install pandas`

**Features:** Load a CSV, dataset information, first and last records, total revenue,
highest-value order, analyzed CSV with an Order_Level column,
bonus: user enters the CSV filename

## Day 16: Data Inspection + Data Types
Healthcare Dataset Auditor using Pandas.

**Run:**
1. `python Day16-Data-Inspection/create_healthcare_data.py` (creates healthcare_data.csv with intentional data problems)
2. `python Day16-Data-Inspection/healthcare_auditor.py`

**Requires:** `pip install pandas`

**Features:** Dataset shape, data types, missing values, duplicate patients, invalid records
(incorrect ages, text in number columns, invalid dates), audit report file,
bonus: automatic Data Quality Report with a quality score

## Day 17: Missing Values
Patient Data Cleaning System using Pandas (500 patient records).

**Run:**
1. `python Day17-Missing-Values/create_patient_data.py` (creates patient_data.csv with missing values)
2. `python Day17-Missing-Values/patient_cleaner.py`

**Requires:** `pip install pandas`

**Features:** Detect missing values, missing count and percentage per column,
remove rows with too many missing values, fill numeric columns with the median,
fill Gender using mode, compare before and after, bonus: cleaning report

## Day 18: Data Cleaning & Transformation
E-Commerce Data Cleaning Pipeline using Pandas (raw_orders.csv to clean_orders.csv).

**Run:**
1. `python Day18-Data-Cleaning/create_raw_orders.py` (creates raw_orders.csv with 1025 orders and intentional problems)
2. `python Day18-Data-Cleaning/clean_orders.py` (creates clean_orders.csv and cleaning_log.txt)

**Requires:** `pip install pandas`

**Cleaning steps:** fix column names, remove duplicate orders, standardize city names,
remove invalid quantities, fill missing prices (median price of each product),
convert mixed date formats to YYYY-MM-DD, add calculated columns,
bonus: cleaning log of every transformation

## Day 19: Filtering and Conditional Selection
Customer Segmentation System using Pandas (1,000 customer records).

**Run:** `python Day19-Customer-Segmentation/customer_segmentation.py`
**Requires:** `pip install pandas numpy`

**Features:** Filters for age above 40, income above 100,000, spending above 50,000,
Colombo customers, high income and high spending, never purchased,
bonus: Premium / Regular / Low Value categories

## Day 20: Sorting + Grouping
Sales Performance Analyzer using Pandas groupby and sort_values (2000 sales records).

**Run:**
1. `python Day20-Sorting-Grouping/create_sales_records.py` (creates sales_records.csv)
2. `python Day20-Sorting-Grouping/sales_analyzer.py`

**Requires:** `pip install pandas`

**Features:** Revenue by region, revenue by category, profit by salesperson,
top salesperson, best-performing region, best-selling category,
bonus: regions ranked by total profit

## Day 21: GroupBy and Aggregation
Business Intelligence Report Generator using Pandas groupby and agg on sales_data.csv (100 orders).

**Run:** `python Day21-Business-Intelligence-Report/bi_report.py`
**Requires:** `pip install pandas`

**Features:** Regional (city), product and category reports with multiple aggregations,
final summary, bonus: every report exported as CSV
**Note:** Dataset has no Salesperson or Profit columns, so those reports are not included.

## Day 22: Complete Pandas AI/ML Project
Customer Churn Dataset Preparation System using Pandas (5,000+ customers).

**Run:** `python create_raw_data.py` then `python churn_pipeline.py` (inside Day22-Customer-Churn-Preparation)
**Requires:** `pip install pandas numpy`

**Pipeline:** raw_customer_data.csv -> load, inspect, clean (duplicates, missing values,
invalid ages and charges, inconsistent text) -> filter -> group -> X and y ->
clean_customer_data.csv -> ml_ready_customer_data.csv -> final report

## Day 23: Matplotlib Fundamentals
Student Performance Visualizer using Matplotlib and Pandas (20 students).

**Run:** `python Day23-Student-Performance-Visualizer/student_visualizer.py`
**Requires:** `pip install matplotlib pandas numpy`

**Charts:** Line (student vs total), bar (student vs average), pie (grade distribution),
bonus: top 5 students. Each chart has title, labels and legend. 

## Day 24: Line, Bar and Pie Charts
Sales Performance Analyzer with Matplotlib and Pandas (12 months, 4 categories).

**Run:** `python Day24-Sales-Performance-Analyzer-Charts/sales_charts.py`
**Requires:** `pip install matplotlib pandas numpy`

**Charts:** Monthly revenue line chart, revenue by category bar chart, orders by category pie chart,
bonus: revenue vs profit comparison. Analysis: highest/lowest month, most profitable category,
highest order category.

# Day 25: Customer Behavior Analyzer

Scatter plots, histograms and distribution analysis of 1,000 customer records using Matplotlib and Pandas.

## Dataset
1,000 customers: Age, Income, Purchase_Amount, Website_Visits, Time_Spent, Customer_Rating.
Purchase amount is designed to depend on income and website visits, and 8 outliers are added on purpose.

## Run
pip install matplotlib pandas numpy
python customer_behavior.py

## Charts
- Scatter: Income vs Purchase Amount
- Histogram: Customer Age
- Histogram: Purchase Amount
- Scatter: Website Visits vs Purchase Amount
- Bonus: Correlation heatmap

## Analysis
- Possible relationships: correlation between feature pairs, with strength and direction
- Highest-spending group: average purchase by age group and income group
- Outliers: IQR method on Purchase_Amount
- Data distribution: mean vs median to find skew

## Findings
(Un real output paathu numbers maathu)
- Income and purchase amount show a strong positive relationship (correlation __).
- Website visits and time spent are strongly related (__).
- Age and customer rating show no clear relationship with purchase amount.
- Highest-spending age group: __, income group: __.
- Outliers found in Purchase_Amount: __.
- Purchase_Amount is right skewed (mean > median).

## Screenshots
![Income vs Purchase](Day25-Customer-Behavior-Analyzer/income_vs_purchase.png)
![Age Histogram](Day25-Customer-Behavior-Analyzer/age_histogram.png)
![Purchase Histogram](Day25-Customer-Behavior-Analyzer/purchase_histogram.png)
![Visits vs Purchase](Day25-Customer-Behavior-Analyzer/visits_vs_purchase.png)
![Correlation Heatmap](Day29-Churn-EDA-Dashboard/correlation_heatmap.png)

## Day 26: Subplots, Labels, Legends and Styling
Business KPI Dashboard with Matplotlib subplots (12 months of company data).

**Run:** `python Day26-Business-KPI-Dashboard/kpi_dashboard.py`
**Requires:** `pip install matplotlib pandas numpy`

**Dashboard:** Revenue trend, profit trend, monthly orders, customer growth in a 2x2 figure
with titles, labels and legends. Bonus: best-performing month highlighted.

## Day 27: Seaborn Fundamentals
Healthcare Data Explorer with Seaborn, Matplotlib and Pandas (1,000 patient records).

**Run:** `python Day27-Healthcare-Data-Explorer/healthcare_explorer.py`
**Requires:** `pip install seaborn matplotlib pandas numpy`

**Charts:** Age histogram, disease count plot, BMI box plot by disease status,
age vs glucose scatter plot, gender vs disease count plot. Bonus: correlation heatmap.
**Analysis:** age group with most patients, BMI comparison, outliers (IQR), variables related to disease.

## Day 28: Statistical Visualization and Heatmaps
E-Commerce EDA System with Seaborn, Matplotlib and Pandas (5,000 transactions).

**Run:** `python Day28-ECommerce-EDA-System/ecommerce_eda.py`
**Requires:** `pip install seaborn matplotlib pandas numpy`

**Charts:** Revenue distribution, category comparison, price vs rating scatter, revenue box plot,
customer age distribution, category count plot, correlation heatmap, pair plot.
**Insights:** revenue skew, top category, outliers (IQR), strongest correlation.

## Day 29: Complete Visualization and EDA Project
Customer Churn EDA Dashboard with Pandas, Matplotlib and Seaborn (5,000+ customers, 12 columns).

**Run:** `python Day29-Churn-EDA-Dashboard/eda_dashboard.py`
**Requires:** `pip install seaborn matplotlib pandas numpy`

**Parts:** dataset understanding, univariate, bivariate, multivariate (heatmap, pair plot),
outlier analysis with decisions, 16 insights, ML preparation (X and y).

## Day 30: Linear Regression Concept and Intuition
House Price Relationship Analyzer with Pandas and Matplotlib (100 houses).

**Run:** `python Day30-House-Price-Analyzer/house_analyzer.py`
**Requires:** `pip install pandas numpy matplotlib`

**Report:** feature (Area), target (Price), relationship, possible outliers,
is linear regression suitable and why. Bonus: manual regression line vs best-fit line.

## Day 31: Features, Target and Train/Test Split
House Price Dataset Preparation Pipeline using Pandas and scikit-learn.

**Run:** `python Day31-House-Data-Preparation/house_preparation.py`
**Requires:** `pip install pandas scikit-learn`

**Features:** Inspect the house dataset, separate the four input features (X) from
the price target (y), split into 80/20 training and testing sets,
bonus: compare record counts using a 70/30 split.

## Day 32: Training a Linear Regression Model
House Price Prediction Model using scikit-learn and the prepared house dataset.

**Run:** `python Day32-House-Price-Prediction/house_price_prediction.py`
**Requires:** `pip install pandas scikit-learn`

**Features:** Train a Linear Regression model, compare actual and predicted test prices,
display coefficients and intercept, and predict prices for five new houses.

## Day 33: Regression Line and Prediction Analysis
Student Score Predictor using synthetic student study-behavior data (500 records).

**Run:** `python Day33-Student-Score-Predictor/student_score_predictor.py`
**Requires:** `pip install pandas numpy scikit-learn matplotlib`

**Features:** Actual vs predicted graph, regression visualization, residual/error analysis,
top 10 largest prediction errors, bonus: predict scores for five new students.
The script creates `student_scores.csv` in the Day33 project folder on first run.

## Day 34: MSE, MAE, RMSE and Error Analysis
Prediction Error Analyzer using the Student Score Predictor dataset.

**Run:** `python Day34-Prediction-Error-Analyzer/prediction_error_analyzer.py`
**Requires:** `pip install pandas numpy scikit-learn`

**Features:** MAE, MSE and RMSE calculation, prediction error table,
largest/smallest/average error analysis, and comparison of two Linear Regression models.