import streamlit as st
import pandas as pd
import preprocessor, helper, machine_learning
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

st.set_page_config(page_title="Olympics Analysis", layout="wide")

df = pd.read_csv('athlete_events.csv')
region_df = pd.read_csv('noc_regions.csv')
df_2024 = pd.read_csv('paris_2024_olympics.csv')

df = preprocessor.preprocess(df, region_df)
df = pd.concat([df, df_2024], ignore_index=True)

st.sidebar.title("Olympics Analysis")
st.sidebar.image('https://e7.pngegg.com/pngimages/1020/402/png-clipart-2024-summer-olympics-brand-circle-area-olympic-rings-olympics-logo-text-sport.png')
user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally', 'Overall Analysis', 'Country-wise Analysis', 
     'Athlete wise Analysis', 'ML Predictions')
)

if user_menu == 'Medal Tally':
    st.sidebar.header("Medal Tally")
    years, country = helper.country_year_list(df)
    years.insert(0, 2024)
    years.sort()

    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", country)

    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    if selected_year == 'Overall' and selected_country == 'Overall':
        st.title("Overall Tally")
    if selected_year != 'Overall' and selected_country == 'Overall':
        st.title("Medal Tally in " + str(selected_year) + " Olympics")
    if selected_year == 'Overall' and selected_country != 'Overall':
        st.title(selected_country + " overall performance")
    if selected_year != 'Overall' and selected_country != 'Overall':
        st.title(selected_country + " performance in " + str(selected_year) + " Olympics")
    st.table(medal_tally)

if user_menu == 'Overall Analysis':
    editions = df['Year'].unique().shape[0] - 1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    st.title("Top Statistics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.header("Editions")
        st.title(editions)
    with col2:
        st.header("Hosts")
        st.title(cities)
    with col3:
        st.header("Sports")
        st.title(sports)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.header("Events")
        st.title(events)
    with col2:
        st.header("Nations")
        st.title(nations)
    with col3:
        st.header("Athletes")
        st.title(athletes)

    nations_over_time = helper.data_over_time(df, 'region')
    fig = px.line(nations_over_time, x="Edition", y="region")
    st.title("Participating Nations over the years")
    st.plotly_chart(fig)

    events_over_time = helper.data_over_time(df, 'Event')
    fig = px.line(events_over_time, x="Edition", y="Event")
    st.title("Events over the years")
    st.plotly_chart(fig)

    athlete_over_time = helper.data_over_time(df, 'Name')
    fig = px.line(athlete_over_time, x="Edition", y="Name")
    st.title("Athletes over the years")
    st.plotly_chart(fig)

    st.title("2024 Paris Olympics Top Countries")
    medal_2024 = helper.fetch_medal_tally(df, 2024, 'Overall').head(15)
    fig = px.bar(medal_2024, x='region', y=['Gold', 'Silver', 'Bronze'], 
                 title="Top 15 Countries - 2024 Olympics")
    st.plotly_chart(fig)

    nations_over_time = helper.data_over_time(df, 'region')
    fig = px.line(nations_over_time, x="Edition", y="region")
    st.title("No. of Events over time(Every Sport)")
    fig, ax = plt.subplots(figsize=(20, 20))
    x = df.drop_duplicates(['Year', 'Sport', 'Event'])
    ax = sns.heatmap(x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int'),
                annot=True)
    st.pyplot(fig)

    st.title("Most successful Athletes")
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    selected_sport = st.selectbox('Select a Sport', sport_list)
    x = helper.most_successful(df, selected_sport)
    st.table(x)

if user_menu == 'Country-wise Analysis':
    st.sidebar.title('Country-wise Analysis')

    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()

    selected_country = st.sidebar.selectbox('Select a Country', country_list)

    country_df = helper.yearwise_medal_tally(df, selected_country)
    fig = px.line(country_df, x="Year", y="Medal")
    st.title(selected_country + " Medal Tally over the years")
    st.plotly_chart(fig)

    st.title(selected_country + " excels in the following sports")
    pt = helper.country_event_heatmap(df, selected_country)
    fig, ax = plt.subplots(figsize=(20, 20))
    ax = sns.heatmap(pt, annot=True)
    st.pyplot(fig)

    st.title("Top 10 athletes of " + selected_country)
    top10_df = helper.most_successful_countrywise(df, selected_country)
    st.table(top10_df)

    st.title("Country Comparison")
    countries = st.multiselect("Select Countries to Compare", country_list[:20], default=['USA', 'China', 'UK'])
    if countries:
        comparison = machine_learning.get_country_comparison(df, countries)
        st.table(comparison)

if user_menu == 'Athlete wise Analysis':
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    fig = ff.create_distplot([x1, x2, x3, x4], ['Overall Age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist'], show_hist=False, show_rug=False)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.title("Distribution of Age")
    st.plotly_chart(fig)

    x = []
    name = []
    famous_sports = ['Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
                     'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
                     'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
                     'Water Polo', 'Hockey', 'Rowing', 'Fencing',
                     'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving', 'Canoes',
                     'Tennis', 'Golf', 'Softball', 'Archery',
                     'Volleyball', 'Synchronized Swimming', 'Table Tennis', 'Baseball',
                     'Rhythmic Gymnastics', 'Rugby Sevens',
                     'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo', 'Ice Hockey']
    for sport in famous_sports:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        if len(temp_df) > 0:
            x.append(temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna())
            name.append(sport)

    if x:
        fig = ff.create_distplot(x, name, show_hist=False, show_rug=False)
        fig.update_layout(autosize=False, width=1000, height=600)
        st.title("Distribution of Age wrt Sports(Gold Medalist)")
        st.plotly_chart(fig)

    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    st.title('Height Vs Weight')
    selected_sport = st.selectbox('Select a Sport', sport_list)
    temp_df = helper.weight_v_height(df, selected_sport)
    fig, ax = plt.subplots()
    ax = sns.scatterplot(temp_df['Weight'], temp_df['Height'], hue=temp_df['Medal'], style=temp_df['Sex'], s=60)
    st.pyplot(fig)

    st.title("Men Vs Women Participation Over the Years")
    final = helper.men_vs_women(df)
    fig = px.line(final, x="Year", y=["Male", "Female"])
    fig.update_layout(autosize=False, width=1000, height=600)
    st.plotly_chart(fig)

if user_menu == 'ML Predictions':
    st.title("Machine Learning Predictions & Analysis")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Medal Predictor", "Country Analysis", "Future Predictions", "Age Analysis"])
    
    with tab1:
        st.header("Predict Medal Chance")
        col1, col2 = st.columns(2)
        with col1:
            age = st.slider("Age", 16, 50, 25)
            height = st.slider("Height (cm)", 140, 220, 175)
        with col2:
            weight = st.slider("Weight (kg)", 40, 120, 70)
            sex = st.selectbox("Sex", ["M", "F"])
        
        sport_list = df['Sport'].dropna().unique().tolist()
        sport_list.sort()
        sport = st.selectbox("Sport", sport_list)
        
        if st.button("Predict"):
            with st.spinner("Calculating..."):
                prob = machine_learning.predict_medal_chance(df, age, height, weight, sex, sport)
                st.success(f"Medal Chance: {prob:.1f}%")
                
                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=prob,
                    domain={'x': [0, 1], 'y': [0, 1]},
                    gauge={'axis': {'range': [0, 100]},
                           'bar': {'color': "darkblue"},
                           'steps': [
                               {'range': [0, 30], 'color': "red"},
                               {'range': [30, 60], 'color': "yellow"},
                               {'range': [60, 100], 'color': "green"}]}))
                st.plotly_chart(fig)
    
    with tab2:
        st.header("Country Performance Analysis")
        country_list = df['region'].dropna().unique().tolist()
        country_list.sort()
        selected = st.selectbox("Select Country", country_list)
        
        if st.button("Analyze"):
            result = machine_learning.analyze_country_performance(df, selected)
            if result:
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Total Medals", result['total_medals'])
                with col2:
                    st.metric("Gold Medals", result['gold_medals'])
                with col3:
                    st.metric("Silver Medals", result['total_medals'] - result['gold_medals'])
                with col4:
                    st.metric("Trend", result['trend'])
                
                st.subheader("Top Sports")
                sports_df = pd.DataFrame(list(result['top_sports'].items()), columns=['Sport', 'Medals'])
                st.table(sports_df)
    
    with tab3:
        st.header("Predict Future Medals (2028 LA Olympics)")
        country_list = df['region'].dropna().unique().tolist()
        country_list.sort()
        selected_countries = st.multiselect("Select Countries", country_list, default=['USA', 'China', 'India'])
        
        if st.button("Predict 2028") and selected_countries:
            predictions = []
            for country in selected_countries:
                pred = machine_learning.predict_future_medals(df, country, 2028)
                if pred:
                    predictions.append({'Country': country, 'Predicted Medals': round(pred)})
            
            if predictions:
                pred_df = pd.DataFrame(predictions)
                st.table(pred_df)
                
                fig = px.bar(pred_df, x='Country', y='Predicted Medals', color='Country')
                st.plotly_chart(fig)
    
    with tab4:
        st.header("Age Performance Analysis")
        
        age_perf = machine_learning.analyze_age_performance(df)
        fig = px.pie(age_perf, values='Medal_Count', names='Age_Group', 
                    title='Medal Distribution by Age Group')
        st.plotly_chart(fig)
        
        st.subheader("Best Age for Gold Medals")
        gold_age = df[df['Medal'] == 'Gold']['Age'].dropna()
        fig = px.histogram(gold_age, nbins=20, title='Age Distribution of Gold Medalists')
        st.plotly_chart(fig)
        
        st.subheader("Model Performance")
        rf, accuracy, _ = machine_learning.train_medal_predictor(df)
        st.metric("Medal Predictor Accuracy", f"{accuracy*100:.1f}%")
