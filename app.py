from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

# Initialize Flask application
app = Flask(__name__)

# Load the trained model and column transformer
def predict_salary(input_data):
    """
    Predict employee base salary using trained XGBoost model
    
    Args:
        input_data (DataFrame): Employee information
    
    Returns:
        str: Formatted salary prediction
    """
    try:
        model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
        transformer_path = os.path.join(os.path.dirname(__file__), "columntransformer.pkl")
        
        xgb_model = pickle.load(open(model_path, "rb"))
        col_transformer = pickle.load(open(transformer_path, "rb"))
        
        transformed_input = col_transformer.fit_transform(input_data)
        predicted_salary = round(xgb_model.predict(transformed_input)[0])
        
        # Format salary with proper currency symbol
        salary_str = f"${predicted_salary:,}"
        return salary_str
    except Exception as e:
        return f"Error: {str(e)}"

@app.route("/")
def home():
    """Render the home page"""
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def calculate_salary():
    """Process employee data and return salary prediction"""
    try:
        # Extract form data with validation
        job_title = request.form["JobTitle"]
        age = int(request.form["Age"])
        gender = request.form["Gender"]
        performance_eval = int(request.form["PerfEval"])
        education_level = request.form["Education"]
        department = request.form["Dept"]
        seniority_level = int(request.form["Seniority"])

        # Create DataFrame with employee information
        employee_data = pd.DataFrame(
            data=[[job_title, age, gender, performance_eval, education_level, department, seniority_level]], 
            columns=['JobTitle', 'Age', 'Gender', 'PerfEval', 'Education', 'Dept', 'Seniority']
        )

        # Get salary prediction
        predicted_salary = predict_salary(employee_data)
        return render_template("display.html", data=predicted_salary)
    
    except Exception as e:
        error_msg = f"An error occurred: {str(e)}"
        return render_template("display.html", data=error_msg)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5001)
