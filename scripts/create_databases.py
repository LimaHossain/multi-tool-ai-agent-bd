from datasets import load_dataset

import sqlite3

inst_dataset = load_dataset("Mahadih534/Institutional-Information-of-Bangladesh")
hosp_dataset = load_dataset("Mahadih534/all-bangladeshi-hospitals")
rest_dataset = load_dataset("Mahadih534/Bangladeshi-Restaurant-Data")

import pandas as pd

inst_df = inst_dataset["train"].to_pandas()
hosp_df = hosp_dataset["train"].to_pandas()
rest_df = rest_dataset["train"].to_pandas()

conn1 = sqlite3.connect("data/institutions.db")
conn2 = sqlite3.connect("data/hospitals.db")
conn3 = sqlite3.connect("data/restaurants.db")

inst_df.to_sql("institutions", conn1, if_exists="replace", index=False)
hosp_df.to_sql("hospitals", conn2, if_exists="replace", index=False)
rest_df.to_sql("restaurants", conn3, if_exists="replace", index=False)

conn1.close()
conn2.close()
conn3.close()