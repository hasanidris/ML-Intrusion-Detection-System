import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import time

# 1. Loading the Dataset and Defining Column Names
# Standard 41 features of the NSL-KDD dataset and the target class
col_names = ["duration","protocol_type","service","flag","src_bytes","dst_bytes","land",
             "wrong_fragment","urgent","hot","num_failed_logins","logged_in",
             "num_compromised","root_shell","su_attempted","num_root","num_file_creations",
             "num_shells","num_access_files","num_outbound_cmds","is_host_login",
             "is_guest_login","count","srv_count","serror_rate","srv_serror_rate",
             "rerror_rate","srv_rerror_rate","same_srv_rate","diff_srv_rate",
             "srv_diff_host_rate","dst_host_count","dst_host_srv_count",
             "dst_host_same_srv_rate","dst_host_diff_srv_rate","dst_host_same_src_port_rate",
             "dst_host_srv_diff_host_rate","dst_host_serror_rate","dst_host_srv_serror_rate",
             "dst_host_rerror_rate","dst_host_srv_rerror_rate","class", "difficulty"]

print("Loading data...")
# Load the dataset (Ensure file names match the ones in your directory)
train_data = pd.read_csv("KDDTrain+.txt", header=None, names=col_names)
test_data = pd.read_csv("KDDTest+.txt", header=None, names=col_names)

# Dropping the 'difficulty' column as it is not needed for this project
train_data.drop('difficulty', axis=1, inplace=True)
test_data.drop('difficulty', axis=1, inplace=True)

# Combine datasets for consistent preprocessing, then we will split them again
combined_data = pd.concat([train_data, test_data])

# 2. Data Preprocessing
print("Processing data (Converting categorical variables)...")
# Binary Classification: 'normal' becomes 0, all other attacks become 1
combined_data['class'] = combined_data['class'].apply(lambda x: 0 if x == 'normal' else 1)

# Label Encoding for categorical string variables
categorical_columns = ['protocol_type', 'service', 'flag']
le = LabelEncoder()
for col in categorical_columns:
    combined_data[col] = le.fit_transform(combined_data[col])

# Split the data back into Train and Test sets
train_df = combined_data.iloc[:len(train_data)]
test_df = combined_data.iloc[len(train_data):]

X_train = train_df.drop('class', axis=1)
y_train = train_df['class']
X_test = test_df.drop('class', axis=1)
y_test = test_df['class']

# Standardize the features (Normalization)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 3. Model Training
print("Training models. Please wait...")

# Model 1: Decision Tree
dt_classifier = DecisionTreeClassifier(random_state=42)
start_time_dt = time.time()
dt_classifier.fit(X_train, y_train)
train_time_dt = time.time() - start_time_dt

# Model 2: Random Forest
rf_classifier = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
start_time_rf = time.time()
rf_classifier.fit(X_train, y_train)
train_time_rf = time.time() - start_time_rf

# 4. Predictions & Evaluation
print("\n--- Calculating Results ---")
dt_predictions = dt_classifier.predict(X_test)
rf_predictions = rf_classifier.predict(X_test)

def print_metrics(model_name, y_true, y_pred, train_time):
    print(f"\n{model_name} Performance:")
    print(f"Accuracy : {accuracy_score(y_true, y_pred):.4f}")
    print(f"Precision: {precision_score(y_true, y_pred):.4f}")
    print(f"Recall   : {recall_score(y_true, y_pred):.4f}")
    print(f"F1-Score : {f1_score(y_true, y_pred):.4f}")
    print(f"Training Time: {train_time:.2f} seconds")

print_metrics("Decision Tree", y_test, dt_predictions, train_time_dt)
print_metrics("Random Forest", y_test, rf_predictions, train_time_rf)

# 5. Generating and Saving Plots (for the Word document)
print("\nGenerating and saving plots as PNG...")

# Confusion Matrix Function
def plot_confusion_matrix(y_true, y_pred, title, filename):
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Normal', 'Attack'], yticklabels=['Normal', 'Attack'])
    plt.title(title)
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()

plot_confusion_matrix(y_test, dt_predictions, 'Decision Tree Confusion Matrix', 'figure1_dt_matrix.png')
plot_confusion_matrix(y_test, rf_predictions, 'Random Forest Confusion Matrix', 'figure2_rf_matrix.png')

# Feature Importance Plot - for Random Forest
importances = rf_classifier.feature_importances_
indices = np.argsort(importances)[::-1]
features = train_df.drop('class', axis=1).columns

plt.figure(figsize=(10, 6))
plt.title("Random Forest - Feature Importance (Top 10)")
plt.bar(range(10), importances[indices][:10], align="center", color='darkred')
plt.xticks(range(10), [features[i] for i in indices[:10]], rotation=45, ha='right')
plt.xlim([-1, 10])
plt.ylabel('Importance Score')
plt.tight_layout()
plt.savefig('figure3_feature_importance.png', dpi=300)
plt.close()

print("Process complete! Plots (figure1_dt_matrix.png, figure2_rf_matrix.png, figure3_feature_importance.png) have been saved.")