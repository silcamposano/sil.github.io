import pandas as pd
import streamlit as st

ODs = pd.read_excel("data/2023_ODs_masterfile.xlsx")

ODs.shape[0]                                    # number of rows

ODs.dtypes                                      # datatypes of each column

# ODs.count(0)                                  # number of non-null values in each column

ODs4 = ODs.dropna(subset=["Barcode"])        # dropping the rows where OD_barcode is null

ODs4.shape

ODs4.dtypes
                  
# st.write(ODs4)

# ODs5 = ODs[ODs["OD_barcode"].astype(str).str.strip().str.lower() != "none"]

# # ODs6 = ODs[
# #     ODs["OD_barcode"].astype(str).str.strip() != ""]

# ODs4.shape

# ODs4.count(0)
# ODs4.dtypes

# # converting the datatype of barcode colulmn to integer
# ODs4['OD_barcode'] = ODs4['OD_barcode'].astype('Int64')