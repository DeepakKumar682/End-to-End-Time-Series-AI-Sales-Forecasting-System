from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error
import joblib


def train_xgboost(X_train, y_train):

    model = XGBRegressor(
        n_estimators=200,
        learning_rate=0.05,
        max_depth=5
    )

    model.fit(X_train, y_train)

    joblib.dump(model, 'models/xgboost_model.pkl')

    return model