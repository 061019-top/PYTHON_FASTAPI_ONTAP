from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from datetime import datetime
from fastapi import FastAPI, Depends
from database import  get_db

app=FastAPI()

@app.get("/test-connecion")
def start_connect_db(db:Session=Depends(get_db)):
        db.execute(text('select 1'))
        
        return{
            "message":"Success"
        }