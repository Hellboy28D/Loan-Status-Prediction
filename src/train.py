from utils import *
from preprocess import *

# Seprate the data and label
X = loan_dataset.drop(columns=['Loan_ID', 'Loan_Status'], axis=1)
Y = loan_dataset['Loan_Status']

# *** Train Teast Split ***
X_train, X_test , Y_train, Y_test = train_test_split(X, Y,test_size = 0.2, stratify = Y, random_state = 2)

# *** Training the model ***

# Support Vector Model

classifier = svm.SVC(kernel ='linear')

# Training the support vector machine model
classifier.fit(X_train, Y_train)


# *** Model Evaluation ***

# Accuracy score on training data
X_train_prediction = classifier.predict(X_train)
training_data_accuracy = accuracy_score(X_train_prediction, Y_train)
print('Accuracy score of the training data: ', training_data_accuracy)

# Accuracy score on testing data
X_test_prediction = classifier.predict(X_test)
testing_data_accuracy = accuracy_score(X_test_prediction, Y_test)
print('Accuracy score of the testing data: ', testing_data_accuracy)