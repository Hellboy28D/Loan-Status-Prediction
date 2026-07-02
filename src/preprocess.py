from multiprocessing import Value
from utils import *

loan_dataset = pd.read_csv('dataset.csv')

type(loan_dataset)

print(loan_dataset.head())
print(loan_dataset.shape)
print(loan_dataset.describe())
print(loan_dataset.isnull().sum())

loan_dataset = loan_dataset.dropna()
print(loan_dataset)
print(loan_dataset.isnull().sum())

# Label Encoding
loan_dataset.replace({"Loan_Status": {'N':0, 'Y':1}}, inplace = True)
print(loan_dataset.head())

loan_dataset['Dependents'] = loan_dataset['Dependents'].replace('3+', 4)
print(loan_dataset.head())

print(loan_dataset['Dependents'].value_counts())

# *** Data Visualization ***

# education and loan status
sns.countplot(x='Education', hue='Loan_Status', data=loan_dataset)
sns.countplot(x='Married', hue='Loan_Status', data=loan_dataset)

# Convert the categorical columns to numericals values

loan_dataset['Married'] = loan_dataset['Married'].replace({'No':0, 'Yes':1})
loan_dataset['Gender'] = loan_dataset['Gender'].replace({'Male':1, 'Female':0})
loan_dataset['Self_Employed'] = loan_dataset['Self_Employed'].replace({'No':0, 'Yes':1})
loan_dataset['Property_Area'] = loan_dataset['Property_Area'].replace({
    'Rural':0,
    'Semiurban':1,
    'Urban':2
})
loan_dataset['Education'] = loan_dataset['Education'].replace({'Graduate':1,'Not Graduate':0})

print(loan_dataset.head())
