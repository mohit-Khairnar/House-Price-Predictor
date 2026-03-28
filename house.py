import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder


dataset=pd.read_csv("C:/Users/mohit_zswpgpr/OneDrive/Desktop/Mini Desk/house_data.csv")

print(dataset)

le=LabelEncoder()
dataset['Country']=le.fit_transform(dataset['Country'])
le1=LabelEncoder()
dataset['City']=le1.fit_transform(dataset['City'])

X=dataset.iloc[:,2:12].values
y=dataset.iloc[:,1].values

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=0)

regressor=LinearRegression()
regressor.fit(X_train,y_train)

st.title("HOUSE PRICE PREDICTOR")

st.subheader("Enter Values and get Prediction")

country=st.sidebar.selectbox("Choose Country",['India','USA','China','Russia','Japan','UK','UAE','Netherland','Brasil','South Africa','France','Germany'])
country_encoded=le.transform([country])[0]
city=st.sidebar.radio("City",['Tier-1','Tier-2','Tier-3'])
city_encoded=le1.transform([city])[0]

bed=st.number_input("Bedrooms",min_value=1)
bath=st.number_input("Bathrooms",min_value=1)
sqrft=st.number_input("Area (sqrft)",min_value=0,step=1000)
floors=st.number_input("Floors",min_value=1)
condition=st.number_input("Condition (1-5)",min_value=1,max_value=5)
lift=st.radio("Lift Available?",['yes','no'])
if lift=='yes':
    lift=1
else:
    lift=0

gymm=st.radio("Gym Available?",['yes','no'])
if gymm=='yes':
    gymm=1
else:
    gymm=0

sec=st.radio("Security Available?",['yes','no'])
if sec=='yes':
    sec=1
else:
    sec=0

predicted=regressor.predict([[bed,bath,sqrft,floors,condition,lift,gymm,sec,country_encoded,city_encoded]])


if st.button('Predict'):
    st.success(round(predicted[0],2))
    st.markdown(">Price may vary according to location")
   
    