import pandas as pd
from main import countAge, addBMI

def test_countAge():
    df = pd.DataFrame({'Age': [30,40,30,20]})
    assert countAge(df) == 30

def test_addBMI():
    df = pd.DataFrame({'Weight':[80, 60], 'Height':[180, 165]})
    df = addBMI(df)
    assert 'BMI' in df.columns
    assert round(df.loc[0,'BMI'],2) == 24.69

