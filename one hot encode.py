import pandas as pd
import numpy as np
def one_hot_en(data_fr,column):
    unique_=list(data_fr[column].dropna().unique())
    for value in unique_:
        data_fr[column+'_'+ str(value)]=np.where(data_fr[column]==value ,1,0)
    return data_fr,unique_