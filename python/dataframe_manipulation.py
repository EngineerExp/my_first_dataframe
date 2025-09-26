import pandas as pd
from pathlib import Path # this helps us with path reorienting so we can keep data seperate from python file
import copy as cp
import numpy as np


my_file_name = "my data.csv"
other_file_name = "other data.csv"

def file_open(f_name):
    data_folder = f"{Path(__file__).parent.parent.absolute()}" # gets the path of the parent and then the previous parent folder
    return data_folder + r"\data\\" + f_name # we want to access the folder "data" which is a sibling to the <current.py> file and then add the file name of the file we want to work with

mydf = pd.read_csv(file_open(my_file_name))
other_df = pd.read_csv(file_open(other_file_name))
print(f"my original data head is... \n {mydf.head()}")
print(f"other original data head is... \n {other_df.head()}")


#  print(mydf.head()) # prints header and first four rows (or first rows)
#  print(mydf.tail()) # prints tail which is the last 5 rows 

# for c in mydf.columns: Gets column header information
#     print(c)

# c = list(mydf.columns) # makes a list of column headers
# print(c)

# data_cols = [
#             'item', #from the print function ^^^^,
#             'quantity', #... it is possible to grab the column data for reorganizing columns (this is the easy way)
#             'item desc', 
#             'totals', 
#             'price'
#             ]

### working with a single dataframe manually
# data_cols_reordered = [ # reorganize and removed information for "totals", let's pretend it is broken in the file 
#             'item',
#             'price', 
#             'quantity',
#             'item desc'
#             ]

# new_df = mydf.reindex(columns=data_cols_reordered) # basically reorders the the columns by reindexing based on the new column layout

# new_df['price'] = new_df["price"].str.replace(r"$","").astype(float) # for all "price" access strings and replace # with nothin then make the type float


# print(f"the new data... \n {new_df.head()}")

con_df = pd.concat([mydf,other_df])

print(f"my dataframe length is {len(mydf.index)}")
print(f"other dataframe length is {len(other_df.index)}")
print(f"the combined data frame length is {len(con_df.index)}")
print(f"the combined data frame information is... \n {con_df}")

new_con_df = cp.deepcopy(con_df) # with the copy library, we can do a deep copy to not affect the con_df
new_con_df['price'] = new_con_df["price"].str.replace(r"$","").astype(float)
print("'price' adjusted to be float")
print(f"the new frame information is... \n {new_con_df}")

pivot = pd.pivot_table(new_con_df, index=["item","price"], values=['quantity'],aggfunc=sum)
print(pivot)