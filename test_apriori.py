import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

transactions = [
    ["milk", "bread"],
    ["bread", "butter"],
    ["milk", "bread", "butter"],
    ["cheese"],
    ["milk", "cheese"]
]

# Encode transactions
te = TransactionEncoder()
te_ary = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_ary, columns=te.columns_)

# Apriori and rules
frequent_itemsets = apriori(df, min_support=0.2, use_colnames=True)
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.6)

# Show results
print("FREQUENT ITEMSETS:")
print(frequent_itemsets)

print("\nASSOCIATION RULES:")
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])
