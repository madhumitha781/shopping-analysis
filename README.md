Market Basket Analysis with Apriori


This is a Flask-based web application that performs market basket analysis on a CSV file using the Apriori algorithm. It allows users to upload a transaction dataset and define the minimum support and confidence thresholds to discover frequent itemsets and association rules.

Features

File Upload: Users can upload a CSV file containing transaction data.

Apriori Algorithm: Implements the Apriori algorithm from the mlxtend library to find frequent itemsets.

Association Rules: Generates association rules based on the frequent itemsets and a user-defined confidence threshold.

Configurable Thresholds: The user can specify the min_support and min_confidence values.

JSON Output: The results (frequent itemsets and association rules) are returned in a JSON format.

Project Structure
app.py: The main Flask application. It defines the routes for the home page and the Apriori analysis, handles file uploads, processes the data, and returns the results.

test_apriori.py: A separate script that demonstrates how the Apriori algorithm and association rules can be used with a simple hardcoded dataset.

requirements.txt: Lists all the necessary Python packages, including Flask, pandas, and mlxtend.

templates/: (Implied) This directory should contain your HTML files:

index.html: The main page with the file upload form and input fields for support and confidence.

<img width="699" height="435" alt="Screenshot (80)" src="https://github.com/user-attachments/assets/a3159f90-c286-4e4e-b22b-ee500c6ceb6e" />
