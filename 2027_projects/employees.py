import streamlit as st
import pandas as pd
from pathlib import Path

# Identify the application directory
BASE_DIR = Path(__file__).resolve().parent

# Locate the Excel file
file_path = BASE_DIR / "data" / "employees.xlsx"

# Read Excel file
ODs = pd.read_excel(file_path)


ODs.shape[0]                                    # number of rows

ODs.dtypes                                      # datatypes of each column

# ODs.count(0)                                  # number of non-null values in each column

ODs.shape

ODs.dtypes
                  
