import streamlit as st
import numpy as np
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

# --------------------- Your Model Code ---------------------
data = pd.read_csv("Groceries_dataset.csv")


data['Date'] = pd.to_datetime(data['Date'], format='%d-%m-%Y')
data = data.sort_values(by=['Date'])

trans_df = pd.crosstab(data['Member_number'], data['itemDescription']).reset_index()
final = trans_df.set_index('Member_number')


def encode_units(x):
    if x >= 1:
        return 1
    else:
        return 0

# NOTE: Ensure 'chal' is the correct variable.
# If your working code uses 'final', then change 'chal' to 'final'.
basket_trans = final.applymap(encode_units)


# Creating a new function in which we pass an item name and it returns the items which are
# likely to be bought by a user because he bought the item.
def frequently_bought_together(item):
    # df of item passed
    item_df = basket_trans.loc[basket_trans[item] == 1]

    # Applying apriori algorithm on item df
    frequent_itemsets = apriori(item_df, min_support=0.15, use_colnames=True)

    # Storing association rules
    rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)

    # Sorting on lift and support
    rules.sort_values(['lift', 'support'], ascending=False).reset_index(drop=True)

    print('Items frequently bought together with {0}'.format(item))

    # Returning top 6 items with highest lift and support
    return rules['consequents'].unique()[:6]

# ------------------- End of Model Code --------------------

# ------------------- Streamlit UI Code -------------------
st.title("Market Basket Analysis: Frequently Bought Together")
st.write("Enter an item name to get recommendations.")

# Text input for the item name
item_input = st.text_input("Item name:")

if st.button("Get Recommendations"):
    recommendations = frequently_bought_together(item_input)
    
    # Convert each frozenset to a comma-separated string of items
    readable_recommendations = [", ".join(list(froz)) for froz in recommendations]
    
    st.write("Recommendations:")
    for rec in readable_recommendations:
        st.write("- " + rec)
