from flask import Flask, render_template, request, jsonify
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run_apriori', methods=['POST'])
def run_apriori():
    file = request.files['file']
    support = float(request.form['support'])
    confidence = float(request.form['confidence'])

    data = pd.read_csv(file, header=None)
    transactions = data.values.tolist()

    te = TransactionEncoder()
    te_ary = te.fit(transactions).transform(transactions)
    df = pd.DataFrame(te_ary, columns=te.columns_)

    freq_items = apriori(df, min_support=support, use_colnames=True)
    rules = association_rules(freq_items, metric="confidence", min_threshold=confidence)

    itemsets = freq_items.to_dict(orient='records')
    rules_data = rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].copy()

    rules_data['antecedents'] = rules_data['antecedents'].apply(lambda x: list(x))
    rules_data['consequents'] = rules_data['consequents'].apply(lambda x: list(x))

    return jsonify({
        'itemsets': itemsets,
        'rules': rules_data.to_dict(orient='records')
    })

if __name__ == '__main__':
    app.run(debug=True)
