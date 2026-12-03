from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
import numpy as np

from dataset import load_dataset

import joblib
from pathlib import Path

def train_model():
    X,y, groups = load_dataset()

    X_train, X_test, y_train, y_test = train_test_split(X, y,test_size=0.3,
                                       stratify=y, random_state=7)
    

    pipe = Pipeline([
        ('scaler', StandardScaler()),
        ('svm', SVC(kernel='rbf', C=1, gamma='scale'))
    ])

    pipe.fit(X_train, y_train)

    y_pred = pipe.predict(X_test)

    print("test accuracy:", accuracy_score(y_test, y_pred))
    print(confusion_matrix(y_test, y_pred))

    scores = cross_val_score(pipe, X, y, cv=5)
    print('scores:', scores)
    print("mean accuracy:", scores.mean())

    

   
    pipe.fit(X, y)

    Path("models").mkdir(exist_ok=True)
    joblib.dump(pipe, "models/leaf_svm.joblib")
    print("model saved:", pipe.classes_)

    return



if __name__ == "__main__":

    train_model()
