Loan Status Prediction using Machine Learning

Overview

Loan Status Prediction is a Machine Learning project developed to predict whether a loan application will be approved or rejected based on applicant details and financial information. This project follows an end-to-end machine learning workflow including data preprocessing, visualization, feature engineering, model training, evaluation, and prediction.

The model uses a Support Vector Machine (SVM) classifier to learn patterns from historical loan data and generate predictions for new applicants.

⸻

Features

✔ Data cleaning and preprocessing
✔ Handling missing values
✔ Label encoding of categorical features
✔ Data visualization using Seaborn
✔ Training and testing dataset split
✔ Support Vector Machine (SVM) implementation
✔ Model accuracy evaluation
✔ Predictive system for real-time loan status prediction

⸻

Technologies Used

* Python
* NumPy
* Pandas
* Seaborn
* Matplotlib
* Scikit-learn

⸻

Dataset Features

The model uses the following applicant details:

* Gender
* Married Status
* Dependents
* Education
* Self Employed
* Applicant Income
* Coapplicant Income
* Loan Amount
* Loan Amount Term
* Credit History
* Property Area

Target Variable:

Loan_Status

* Y → Approved
* N → Rejected

⸻

Project Structure

Loan-Status-Prediction/

├── dataset.csv
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── utils.py
├── README.md
└── .gitignore

⸻

Project Workflow

1. Data Preprocessing

* Load dataset using Pandas
* Handle missing values using dropna()
* Convert categorical values into numerical values
* Perform label encoding

2. Data Visualization

Visual analysis using Seaborn:

* Education vs Loan Status
* Married vs Loan Status

3. Model Training

* Split dataset into training and testing sets
* Train Support Vector Machine using linear kernel

4. Model Evaluation

Performance evaluated using:

* Training Accuracy
* Testing Accuracy

5. Prediction System

A prediction system accepts new applicant data and predicts whether the loan is likely to be approved.

⸻

Installation

Clone the repository:

git clone https://github.com/Hellboy28D/Loan-Status-Prediction.git

Move to the project directory:

cd Loan-Status-Prediction

Install dependencies:

pip install numpy pandas seaborn matplotlib scikit-learn

Run preprocessing:

python src/preprocess.py

Train the model:

python src/train.py

Run prediction:

python src/predict.py

⸻

Future Improvements

* Hyperparameter tuning
* Compare multiple ML algorithms
* Improve prediction accuracy
* Deploy using Flask or Streamlit
* Build a user-friendly web application

⸻

Author

Divakr Dayas

Feel free to contribute, fork the project, or share feedback.
