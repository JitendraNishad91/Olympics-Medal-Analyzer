import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, mean_squared_error, classification_report
import warnings
warnings.filterwarnings('ignore')

def prepare_data_for_ml(df):
    ml_df = df.dropna(subset=['Age', 'Height', 'Weight', 'Medal'])
    ml_df = ml_df.copy()
    ml_df['Medal_numeric'] = ml_df['Medal'].map({'Gold': 3, 'Silver': 2, 'Bronze': 1})
    ml_df['Sex_encoded'] = LabelEncoder().fit_transform(ml_df['Sex'])
    ml_df['Sport_encoded'] = LabelEncoder().fit_transform(ml_df['Sport'].fillna('Unknown'))
    return ml_df

def train_medal_predictor(df):
    ml_df = prepare_data_for_ml(df)
    
    features = ['Age', 'Height', 'Weight', 'Sex_encoded', 'Sport_encoded']
    X = ml_df[features].dropna()
    y_medal = (ml_df.loc[X.index, 'Medal_numeric'] > 0).astype(int)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y_medal, test_size=0.2, random_state=42)
    
    rf = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    rf.fit(X_train, y_train)
    
    y_pred = rf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    return rf, accuracy, features

def predict_medal_chance(df, age, height, weight, sex, sport):
    ml_df = prepare_data_for_ml(df)
    
    sex_encoded = 1 if sex == 'M' else 0
    sport_encoder = LabelEncoder()
    sport_encoder.fit(ml_df['Sport'].fillna('Unknown'))
    
    try:
        sport_enc = sport_encoder.transform([sport])[0]
    except:
        sport_enc = 0
    
    rf, _, features = train_medal_predictor(df)
    
    X_new = np.array([[age, height, weight, sex_encoded, sport_enc]])
    
    prob = rf.predict_proba(X_new)[0]
    return prob[1] * 100

def analyze_country_performance(df, country):
    country_df = df[df['region'] == country]
    
    if country_df.empty:
        return None
    
    total_medals = country_df['Medal'].notna().sum()
    gold_medals = (country_df['Medal'] == 'Gold').sum()
    
    yearly_perf = country_df.groupby('Year').agg({
        'Medal': lambda x: x.notna().sum(),
        'Name': 'count'
    }).rename(columns={'Medal': 'Total_Medals', 'Name': 'Athletes'})
    
    if len(yearly_perf) > 1:
        trend = 'Improving' if yearly_perf['Total_Medals'].iloc[-1] > yearly_perf['Total_Medals'].iloc[0] else 'Declining'
    else:
        trend = 'Stable'
    
    top_sports = country_df[country_df['Medal'].notna()].groupby('Sport').size().sort_values(ascending=False).head(5)
    
    return {
        'total_medals': total_medals,
        'gold_medals': gold_medals,
        'trend': trend,
        'top_sports': top_sports.to_dict(),
        'yearly_performance': yearly_perf.to_dict()
    }

def predict_future_medals(df, country, future_year=2028):
    country_df = df[df['region'] == country]
    
    if country_df.empty:
        return None
    
    yearly = country_df.groupby('Year').size().reset_index(name='medals')
    
    if len(yearly) < 2:
        return yearly['medals'].mean() if len(yearly) == 1 else 0
    
    X = yearly['Year'].values.reshape(-1, 1)
    y = yearly['medals'].values
    
    gb = GradientBoostingRegressor(n_estimators=50, random_state=42, max_depth=3)
    gb.fit(X, y)
    
    predicted = gb.predict([[future_year]])[0]
    return max(0, predicted)

def get_athlete_similarity(df, athlete_name, top_n=5):
    athlete_df = df[df['Name'] == athlete_name]
    
    if athlete_df.empty:
        return None
    
    sport = athlete_df['Sport'].iloc[0]
    similar = df[(df['Sport'] == sport) & (df['Name'] != athlete_name)]
    
    similar_athletes = similar.groupby('Name').agg({
        'Age': 'first',
        'Height': 'first',
        'Weight': 'first',
        'Medal': lambda x: x.notna().sum()
    }).reset_index()
    
    similar_athletes = similar_athletes.sort_values('Medal', ascending=False).head(top_n)
    
    return similar_athletes

def analyze_age_performance(df):
    age_groups = pd.cut(df['Age'], bins=[15, 22, 27, 32, 45], labels=['Teen', 'Young', 'Prime', 'Veteran'])
    
    age_perf = df.groupby(age_groups)['Medal'].apply(lambda x: x.notna().sum()).reset_index()
    age_perf.columns = ['Age_Group', 'Medal_Count']
    
    return age_perf

def get_country_comparison(df, countries):
    comparison = []
    for country in countries:
        country_df = df[df['region'] == country]
        if not country_df.empty:
            comparison.append({
                'Country': country,
                'Total_Medals': country_df['Medal'].notna().sum(),
                'Gold': (country_df['Medal'] == 'Gold').sum(),
                'Silver': (country_df['Medal'] == 'Silver').sum(),
                'Bronze': (country_df['Medal'] == 'Bronze').sum(),
                'Athletes': country_df['Name'].nunique()
            })
    return pd.DataFrame(comparison)
