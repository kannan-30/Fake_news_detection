<<<<<<< HEAD
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_and_clean_data(file_path):
    df = pd.read_csv(file_path, sep='\t', header=None)
    df.columns = ['id', 'label', 'statement', 'subject', 'speaker', 'job_title',
                  'state_info', 'party_affiliation', 'barely_true_counts', 'false_counts',
                  'half_true_counts', 'mostly_true_counts', 'pants_on_fire_counts', 'context']
    
    df = df[['label', 'statement']].dropna()
    return df

def encode_labels(df):
    encoder = LabelEncoder()
    df['label_encoded'] = encoder.fit_transform(df['label'])
    return df, encoder
=======
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_and_clean_data(file_path):
    df = pd.read_csv(file_path, sep='\t', header=None)
    df.columns = ['id', 'label', 'statement', 'subject', 'speaker', 'job_title',
                  'state_info', 'party_affiliation', 'barely_true_counts', 'false_counts',
                  'half_true_counts', 'mostly_true_counts', 'pants_on_fire_counts', 'context']
    
    df = df[['label', 'statement']].dropna()
    return df

def encode_labels(df):
    encoder = LabelEncoder()
    df['label_encoded'] = encoder.fit_transform(df['label'])
    return df, encoder
>>>>>>> 1b9b8ee823f3ecd6263a63cb91af4e8b50f1ad2a
