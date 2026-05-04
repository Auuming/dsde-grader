import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

class MushroomClassifier:
    COLS_TO_DROP = [
        'id', 'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color-rate',
        'stalk-root', 'stalk-surface-above-ring', 'stalk-surface-below-ring',
        'stalk-color-above-ring-rate', 'stalk-color-below-ring-rate',
        'veil-color-rate', 'veil-type'
    ]

    def __init__(self, data_path): # DO NOT modify this line
        self.data_path = data_path
        self.df = pd.read_csv(data_path)

    def Q1(self): # DO NOT modify this line
        """
            1. (From step 1) Before doing the data prep., how many "na" are there in "gill-size" variables?
        """
        return int(self.df['gill-size'].isna().sum())

    def _prep_Q2(self):
        df = self.df.copy()
        df = df.dropna(subset=['label'])
        df = df.drop(columns=[c for c in self.COLS_TO_DROP if c in df.columns])
        return df

    def Q2(self): # DO NOT modify this line
        """
            2. (From step 2-4) How many rows of data, how many variables?
            - Drop rows where the target (label) variable is missing.
            - Drop the following variables:
            'id','gill-attachment', 'gill-spacing', 'gill-size','gill-color-rate','stalk-root', 'stalk-surface-above-ring',
            'stalk-surface-below-ring', 'stalk-color-above-ring-rate','stalk-color-below-ring-rate','veil-color-rate','veil-type'
            - Examine the number of rows, the number of digits, and whether any are missing.
        """
        df = self._prep_Q2()
        return (df.shape[0], df.shape[1])

    def _prep_Q3(self):
        df = self._prep_Q2()
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        nominal_cols = df.select_dtypes(include=['object']).columns.tolist()
        if 'label' in nominal_cols:
            nominal_cols.remove('label')
        for c in numeric_cols:
            if c in df.columns and df[c].isna().any():
                df[c] = df[c].fillna(df[c].mean())
        for c in nominal_cols:
            if c in df.columns and df[c].isna().any():
                df[c] = df[c].fillna(df[c].mode().iloc[0])
        df['label'] = df['label'].map({'e': 1, 'p': 0})
        return df

    def Q3(self): # DO NOT modify this line
        """
            3. (From step 5-6) Answer the quantity class0:class1
            - Fill missing values by adding the mean for numeric variables and the mode for nominal variables.
            - Convert the label variable e (edible) to 1 and p (poisonous) to 0 and check the quantity. class0: class1
            - Note: You need to reproduce the process (code) from Q2 to obtain the correct result.
        """
        df = self._prep_Q3()
        class0 = int((df['label'] == 0).sum())
        class1 = int((df['label'] == 1).sum())
        return (class0, class1)

    def _prep_Q4(self):
        df = self._prep_Q3()
        nominal_cols = df.select_dtypes(include=['object']).columns.tolist()
        if nominal_cols:
            df = pd.get_dummies(df, columns=nominal_cols, drop_first=True)
        X = df.drop(columns=['label'])
        y = df['label']
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, stratify=y, random_state=2020
        )
        return X_train, X_test, y_train, y_test

    def Q4(self): # DO NOT modify this line
        """
            4. (From step 7-8) How much is each training and testing sets
            - Convert the nominal variable to numeric using a dummy code with drop_first = True.
            - Split train/test with 20% test, stratify, and seed = 2020.
            - Note: You need to reproduce the process (code) from Q2, Q3 to obtain the correct result.
        """
        X_train, X_test, _, _ = self._prep_Q4()
        return (X_train.shape, X_test.shape)

    def Q5(self):
        """
            5. (From step 9) Best params after doing random forest grid search.
            Create a Random Forest with GridSearch on training data with 5 CV.
            - 'criterion':['gini','entropy']
            - 'max_depth': [2,3]
            - 'min_samples_leaf':[2,5]
            - 'N_estimators':[100]
            - 'random_state': 2020
            - Note: You need to reproduce the process (code) from Q2, Q3, Q4 to obtain the correct result.
        """
        X_train, X_test, y_train, y_test = self._prep_Q4()
        param_grid = {
            'criterion': ['gini', 'entropy'],
            'max_depth': [2, 3],
            'min_samples_leaf': [2, 5],
            'n_estimators': [100],
            'random_state': [2020],
        }
        grid = GridSearchCV(
            RandomForestClassifier(),
            param_grid, cv=5, n_jobs=-1, scoring='f1_weighted'
        )
        grid.fit(X_train, y_train)
        bp = grid.best_params_
        return (bp['criterion'], bp['max_depth'], bp['min_samples_leaf'],
                bp['n_estimators'], bp['random_state'])

    def Q6(self):
        """
            5. (From step 10) What is the value of macro f1 (2 digits)?
            Predict the testing data set with confusion_matrix and classification_report,
            using scientific rounding (less than 0.5 dropped, more than 0.5 then increased)
            - Note: You need to reproduce the process (code) from Q2, Q3, Q4, Q5 to obtain the correct result.
        """
        X_train, X_test, y_train, y_test = self._prep_Q4()
        param_grid = {
            'criterion': ['gini', 'entropy'],
            'max_depth': [2, 3],
            'min_samples_leaf': [2, 5],
            'n_estimators': [100],
            'random_state': [2020],
        }
        grid = GridSearchCV(
            RandomForestClassifier(),
            param_grid, cv=5, n_jobs=-1, scoring='f1_weighted'
        )
        grid.fit(X_train, y_train)
        y_pred = grid.predict(X_test)
        report = classification_report(y_test, y_pred, output_dict=True)
        f1_0 = round(report['0']['f1-score'], 2)
        f1_1 = round(report['1']['f1-score'], 2)
        return (f1_0, f1_1)
