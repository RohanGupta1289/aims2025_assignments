import pandas as pd
import numpy as np
def imputing_mean(data_fr,column):
    mean_value=data_fr[column].mean()
    data_fr[column]=data_fr[column].fillna(mean_value)
    return data_fr,mean_value
def imputing_mode(data_fr,column):
    mode_value=data_fr[column].mode()
    data_fr[column]=data_fr[column].fillna(mode_value)
    return data_fr,mode_value 