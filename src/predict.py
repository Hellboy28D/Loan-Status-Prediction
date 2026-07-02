from train import classifier
from utils import *
from preprocess import *
from predict import *


# *** Making A Predictive System ***

input_data = (1,1,1,1,0,12841,10968,349,360,1,1)
input_data_as_numpy_array = np.asarray(input_data)

# Reshape the np array as we are predicting for one instance
input_data_reshaped = input_data_as_numpy_array.reshape(1,-1)
prediction = classifier.predict(input_data_reshaped)
print(prediction)

if(prediction[0] == 0):
    print('Loan Status Apporved')
else:
    print('Loan Staus Rejected')