import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

#load data set
df = pd.read_csv("reviews.csv")

#convert Text into Numbers
vectorizer =TfidfVectorizer()
X=vectorizer.fit_transform(df['review'])

#Lables

y=df["label"]

#Train Model
model=LogisticRegression()
model.fit(X,y)

#Save Model
pickle.dump(model,open("model.pkl","wb"))
pickle.dump(vectorizer,open("vectorizer.pkl","wb"))

print("model trained suceesfully")