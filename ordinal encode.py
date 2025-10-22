import pandas as pd
import numpy as np
def ordinal_en(data_fr,column):
    unique_=list(data_fr[column].dropna().unique())
    order_={}
    index_=0
    for value in unique_:
        order_[value]=index_
        index_= index_ +1
    data_fr["encoded_"+ column]=data_fr[column].map(order_)
    return data_fr , order_

