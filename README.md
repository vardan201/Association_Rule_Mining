# 🛒 Market Basket Analysis App (Frequently Bought Together)

This project is a **Streamlit web application** that performs **Market Basket Analysis** using the Apriori algorithm.  
It analyzes transaction data and recommends items that are frequently bought together.

---

## 🚀 Features
- Uploads and processes a **Groceries dataset** (`Groceries_dataset.csv`).
- Applies **Apriori algorithm** to find frequent itemsets.
- Generates **association rules** using `mlxtend`.
- Lets users enter an item name and get a list of recommended items that are often bought together.
- Simple and interactive **Streamlit UI**.

---

## 📂 Project Structure
├── app.py # Main Streamlit application
├── Groceries_dataset.csv # Dataset used for transactions
├── requirements.txt # Dependencies
└── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Installation & Setup

1. **Clone the repository** (or download the files):
   ```bash
   git clone https://github.com/your-username/market-basket-analysis.git
   cd market-basket-analysis
Create and activate a virtual environment (optional but recommended):

bash
Copy code
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the app:

bash
Copy code
streamlit run app.py
📝 Usage
Enter the name of an item (e.g., "whole milk") in the input box.

Click "Get Recommendations".

The app will display items that are frequently bought together with the given item.

📊 Example Output
If you enter whole milk, the app may recommend:

yogurt

rolls/buns

soda

root vegetables

🛠️ Requirements
Python 3.9+

Streamlit

Pandas

NumPy

MLxtend

(See requirements.txt for details.)
