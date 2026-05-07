from sklearn.model_selection import TimeSeriesSplit


def time_series_split(X, y):

    tscv = TimeSeriesSplit(n_splits=5)

    for train_index, test_index in tscv.split(X):

        X_train, X_test = X.iloc[train_index], X.iloc[test_index]
        y_train, y_test = y.iloc[train_index], y.iloc[test_index]

    return X_train, X_test, y_train, y_test