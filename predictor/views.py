import joblib
import numpy as np
from sklearn.preprocessing import StandardScaler
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import logout as auth_logout


# Load the saved model
model = joblib.load('catboost_model.pkl')
scaler = joblib.load('scaler.pkl')


# Home view
def home(request):
    return render(request, 'home.html')


# Login view
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # If authentication is successful, login the user
            login(request, user)
            return redirect('predict_heart_disease')  # Redirect to the prediction page after successful login
        else:
            # If authentication fails, show an error message
            messages.error(request, 'Invalid username or password')
            return redirect('login')  # Stay on the login page and show error message
    
    return render(request, 'login.html')  # Render the login page if it's a GET request


# Register view
def register(request):
    if request.method == 'POST':
        # Get the data from the form (username, password, etc.)
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        
        # Ensure all fields are provided
        if not all([username, password, email, first_name, last_name]):
            messages.error(request, "Please fill in all fields.")
            return redirect('register')
        
        try:
            # Create a new user using Django's User model
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email,
                first_name=first_name,
                last_name=last_name
            )
            
            # Log the user in after registration
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')  # Redirect to the home page after successful registration

        except Exception as e:
            # Handle errors if any occur (e.g., if username is already taken)
            messages.error(request, f"Error during registration: {str(e)}")
            return redirect('register')
    
    return render(request, 'register.html')


# Predict heart disease view
def predict_heart_disease(request):
    if not request.user.is_authenticated:
        return redirect('login')

    error_message = None

    if request.method == 'POST':
        try:
            # Get inputs
            age = int(request.POST.get('age'))
            
            sex_input = request.POST.get('sex', '').lower()
            if sex_input == 'male':
                sex = 1
            elif sex_input == 'female':
                sex = 0
            else:
                raise ValueError("Invalid gender")

            chest_pain_type = int(request.POST.get('chest_pain_type'))
            resting_bp_s = int(request.POST.get('resting_bp_s'))
            cholesterol = int(request.POST.get('cholesterol'))
            fasting_blood_sugar = int(request.POST.get('fasting_blood_sugar'))
            resting_ecg = int(request.POST.get('resting_ecg'))
            max_heart_rate = int(request.POST.get('max_heart_rate'))
            exercise_angina = int(request.POST.get('exercise_angina'))
            oldpeak = float(request.POST.get('oldpeak'))
            st_slope = int(request.POST.get('st_slope'))

            # Prepare input
            input_data = np.array([[age, sex, chest_pain_type, resting_bp_s,
                                    cholesterol, fasting_blood_sugar,
                                    resting_ecg, max_heart_rate,
                                    exercise_angina, oldpeak, st_slope]])

            # Scale once ✅
            input_data = scaler.transform(input_data)

            # Prediction
            prediction = model.predict(input_data)
            probability = model.predict_proba(input_data)

            risk_percent = round(probability[0][1] * 100, 2)

            if prediction[0] == 1:
                prediction_text = "High Risk"
                message = "Consult a doctor for further evaluation."
            else:
                prediction_text = "Low Risk"
                message = "Your heart condition appears normal."

            return render(request, 'prediction_result.html', {
                'prediction': prediction_text,
                'risk_percent': risk_percent,
                'message': message,

                # user details
                'age': age,
                'sex': sex_input,
                'bp': resting_bp_s,
                'cholesterol': cholesterol,
                'sugar': fasting_blood_sugar,
                'heart_rate': max_heart_rate,
                'oldpeak': oldpeak
            })

        except Exception as e:
            error_message = f"Error: {str(e)}"

    # 👉 IMPORTANT: return FORM page (not result)
    return render(request, 'prediction_form.html', {
        'error': error_message
    })
def logout_view(request):
    auth_logout(request)  # Call the built-in logout
    return redirect('login')  
