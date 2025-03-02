import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_and_preprocess_data(file_path):
    df = pd.read_csv(file_path)

    df = df.drop(columns=['id', 'first_name', 'last_name', 'email'])

    label_cols = ['gender', 'career_aspiration']
    encoder = LabelEncoder()
    for col in label_cols:
        df[col] = encoder.fit_transform(df[col])

    df['part_time_job'] = df['part_time_job'].astype(int)
    df['extracurricular_activities'] = df['extracurricular_activities'].astype(int)

    return df