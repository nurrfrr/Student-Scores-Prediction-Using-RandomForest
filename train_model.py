import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
from preprocessing import load_and_preprocess_data

def train_and_evaluate(file_path):
    df = load_and_preprocess_data(file_path)

    X = df.drop(columns=['math_score'])
    y = df['math_score']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    
    with open('model_rf.pkl', 'wb') as f:
        pickle.dump(model, f)


    print("Model Trained Successfully")
    print(f"MAE: {mae:.2f}")
    print(f"MSE: {mse:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R2 Score: {r2:.2f}")

if __name__ == '__main__':
    train_and_evaluate('student-scores.csv')