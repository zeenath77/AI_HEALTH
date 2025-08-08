# import google.generativeai as genai
# from transformers import pipeline

# # Correct configuration method
# genai.configure(api_key="AIzaSyDDMRY73oXt1sQj1cFMSOknF9_0FbqOpWM")

# model = genai.GenerativeModel("gemini-2.0-flash")
# sen_model = pipeline("sentiment-analysis")

# def generate_health_info(patient_info: dict):
#     prompt = f"""
#     Now you are my health assistant
#     Analyse the following patient info:

#     Name: {patient_info["name"]},
#     Age: {patient_info["Age"]},
#     Weight: {patient_info["weight"]},
#     Medical History: {patient_info["history"]},
#     Symptoms: {patient_info["symptoms"]}

#     Provide:
#     1. A detailed analysis of health pattern
#     2. Potential risks
#     3. Personalized recommendations for preventing these risks
#     4. Best drug to cure this that is risk-free
#     """

#     response = model.generate_content(prompt)
#     return response.text  # `.text` to get the actual output string

# def analyse_sentiment(text):
#     sentiment = sen_model(text)  # Fixed assignment
#     return sentiment



import google.generativeai as genai
from transformers import pipeline

# Configure Gemini API
genai.configure(api_key="AIzaSyDDMRY73oXt1sQj1cFMSOknF9_0FbqOpWM")

model = genai.GenerativeModel("gemini-2.0-flash")
sen_model = pipeline("sentiment-analysis")

def generate_health_info(patient_info: dict):
    prompt = f"""
    Now you are my health assistant
    Analyse the following patient info:

    Name: {patient_info["name"]},
    Age: {patient_info["age"]},
    Weight: {patient_info["weight"]},
    Medical History: {patient_info["history"]},
    Symptoms: {patient_info["symptoms"]}

    Provide:
    1. A detailed analysis of health pattern
    2. Potential risks
    3. Personalized recommendations for preventing these risks
    4. Best drug to cure this that is risk-free
    """
    response = model.generate_content(prompt)
    return response.text

def analyse_sentiment(text):
    sentiment = sen_model(text)
    return sentiment
