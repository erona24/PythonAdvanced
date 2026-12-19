from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message":"Hello Wordld"}


@app.get("/items/")

def read_items():
    return{"items":["items1" ,"item2","item3"]}


@app.put("/items/{item_id}")
def update_item(item_id:int,name:str,price:float):
    return{"item_id":item_id,"item_name":name,"item_price":price}

@app.post("/items/")
def create_item(name:str,price:float):
    return {"item_name":name,"item_price":price}

@app.delete("/items/{item_id}")
def delete_item(item_id:int)
    return {"message":}


