from contextlib import asynccontextmanager
from fastapi import FastAPI, File, HTTPException, UploadFile
import uvicorn
import pandas as pd
from models import risk_level, unknown, create_table


app = FastAPI()

@asynccontextmanager
async def lifespan():
    create_table()
    yield

@app.post("/upload")
def create_file(file: UploadFile = File(...)):
    if not file:
        raise HTTPException(detail="The file not provided",status_code=400)
    df = pd.read_csv("weapons_list.csv")
    df = risk_level(df)
    df = unknown(df)
    return {"status": "success", "inserted_records":20}
 

    
if __name__ == '__main__':
    uvicorn.run(app, host="localhost" , port= 8003)
    
