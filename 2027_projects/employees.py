import pandas as pd
import streamlit as st

ODs = pd.read_excel("data/employees.xlsx")

ODs.shape[0]                                    # number of rows

ODs.dtypes                                      # datatypes of each column

# ODs.count(0)                                  # number of non-null values in each column

ODs.shape

ODs.dtypes
                  
