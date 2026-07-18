from models.classifier import predict_category

resume = """
Python
Machine Learning
Deep Learning
TensorFlow
Scikit-learn
Pandas
NumPy
"""

result = predict_category(resume)

print(result)