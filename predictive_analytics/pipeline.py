import numpy as np
import pandas as pd
import joblib
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error

rng = np.random.default_rng(42)
t = np.arange(60)
y = 100000 + 900*t + 12000*np.sin(2*np.pi*t/12) + rng.normal(0,5000,len(t))
def features(t):
    return pd.DataFrame({"trend":t,"sin":np.sin(2*np.pi*t/12),"cos":np.cos(2*np.pi*t/12)})
X = features(t)
X.assign(sales=y,month=pd.date_range("2020-01-01",periods=len(t),freq="MS")).to_csv("synthetic_data.csv",index=False)
# Last 12 months are held out; no random shuffling.
model = make_pipeline(StandardScaler(),Ridge(alpha=1))
model.fit(X.iloc[:-12],y[:-12])
for name,pred in [("seasonal_naive",y[-24:-12]),("model",model.predict(X.iloc[-12:]))]:
    print(name,{"MAE":mean_absolute_error(y[-12:],pred),"RMSE":np.sqrt(mean_squared_error(y[-12:],pred))})
model.fit(X,y)
joblib.dump(model,"model.joblib")
print(pd.DataFrame({"month":pd.date_range("2025-01-01",periods=6,freq="MS"),"forecast":model.predict(features(np.arange(60,66)))}))
