import pandas as pd

data = {"name":['john', 'lulli', 'mivhale'],
        "age":[34, 12, 78]}
df = pd.DataFrame(data, index=['A','B','C'])
print(df)
print(df.loc['A'])

# add a new column
df["job"] = ['nigger', 'student', 'gandu']
print(df)

# add a new row
New_row = pd.DataFrame([{"name": "bob", "age": 405, "job": "worker"},
                        {"name": "alice", "age": 320, "job": "engineer"}], index=['D', 'E'])
df = pd.concat([df, New_row])
print(df)