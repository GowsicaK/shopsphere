import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

data={
"user":[1,1,2,2,3],
"product":[101,102,101,103,102]
}

df=pd.DataFrame(data)

matrix=pd.crosstab(df.user,df.product)

similarity=cosine_similarity(matrix)

print(similarity)