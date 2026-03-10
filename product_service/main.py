from fastapi import FastAPI
from elastic import es, INDEX_NAME
from models import Product

app = FastAPI()

@app.post("/add-product")

def add_product(product:Product):

    es.index(index=INDEX_NAME,id=product.id,body=product.dict())

    return {"message":"product added"}


@app.get("/search")

def search(q:str):

    body={
        "query":{
            "match":{
                "name":q
            }
        }
    }

    res=es.search(index=INDEX_NAME,body=body)

    return res["hits"]["hits"]