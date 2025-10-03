from django.shortcuts import render

# Create your views here.
# predictor/views.py

from django.shortcuts import render
import joblib
import pandas as pd
import os

# # Load the model outside of the view function so it's only loaded once
# # when the application starts, not on every request.
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# MODEL_PATH = os.path.join(BASE_DIR, 'alzheimers_detection_model.joblib')
# model = joblib.load(MODEL_PATH)

# # Define the mapping from numerical prediction to class name
# group_mapping = {
#     0: 'Converted',
#     1: 'Demented',
#     2: 'Nondemented'
# }

# def predict_view(request):
#     prediction_text = ""
#     if request.method == 'POST':
#         # Get data from the POST request
#         data = request.POST.dict()

#         # --- Preprocessing the new data (THIS IS CRITICAL!) ---
#         # Convert form data to a DataFrame, matching the training data's columns and order.
#         # This is just a conceptual example. You will need to handle all your model's features.
#         preprocessed_data = pd.DataFrame({
#             'Visit': [int(data['Visit'])],
#             'MR Delay': [int(data['MR_Delay'])],
#             # ... and so on for all features
#         })

#         # Make the prediction
#         prediction = model.predict(preprocessed_data)
#         predicted_group = group_mapping.get(prediction[0])
#         prediction_text = f"The patient is likely to be: {predicted_group}"
    
#     return render(request, 'predictor/index.html', {'prediction_text': prediction_text})

# predictor/views.py

# predictor/views.py

from django.shortcuts import render
import joblib
import pandas as pd
import os

# Load the trained model only once.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'alzheimers_detection_model.joblib')
model = joblib.load(MODEL_PATH)

# Define the median values for each feature from the training data.
median_values = {
    'Visit': 2.0,
    'MR Delay': 552.0,
    'M/F': 0.0,
    'Age': 73.0,
    'EDUC': 12.0,
    'SES': 2.0,
    'MMSE': 29.0,
    'CDR': 0.0,
    'eTIV': 1698.0,
    'nWBV': 0.732,
    'ASF': 1.104
}

def predict_view(request):
    # Handle the GET request for the initial page load.
    if request.method == 'GET':
        return render(request, 'predictor/index.html', {'prediction_text': None})

    # Handle the POST request for form submission.
    if request.method == 'POST':
        data = request.POST.dict()

        input_data_dict = {
            'Visit': median_values['Visit'],
            'MR Delay': median_values['MR Delay'],
            'M/F': median_values['M/F'],
            'Age': median_values['Age'],
            'EDUC': median_values['EDUC'],
            'SES': median_values['SES'],
            'MMSE': median_values['MMSE'],
            'CDR': median_values['CDR'],
            'eTIV': median_values['eTIV'],
            'nWBV': median_values['nWBV'],
            'ASF': median_values['ASF']
        }

        form_to_model_map = {
            'Visit': 'Visit',
            'MR_Delay': 'MR Delay',
            'M_F': 'M/F',
            'Age': 'Age',
            'EDUC': 'EDUC',
            'SES': 'SES',
            'MMSE': 'MMSE',
            'CDR': 'CDR',
            'eTIV': 'eTIV',
            'nWBV': 'nWBV',
            'ASF': 'ASF',
        }
        
        for key, value in data.items():
            if key == 'csrfmiddlewaretoken':
                continue

            model_key = form_to_model_map.get(key)
            
            if model_key and value:
                try:
                    float_value = float(value)
                    if float_value.is_integer():
                        input_data_dict[model_key] = int(float_value)
                    else:
                        input_data_dict[model_key] = float_value
                except ValueError:
                    pass

        input_data = pd.DataFrame([input_data_dict])
        
        prediction = model.predict(input_data)
        predicted_group = prediction[0]

        prediction_text = f"The patient is likely to be: {predicted_group}"
    
    return render(request, 'predictor/index.html', {'prediction_text': prediction_text})