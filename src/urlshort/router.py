from fastapi import APIRouter,status,Depends
from src.urlshort.dtos import urlRes,urlReqBody,getRes
from src.urlshort import controller
from sqlalchemy.orm import Session
from src.utils.db import get_db





url_route = APIRouter(prefix="/url")




@url_route.post("/shorten",response_model=urlRes, status_code=status.HTTP_201_CREATED)
def create_url(req:urlReqBody,db:Session = Depends(get_db)):
    return controller.create_url(req,db)


@url_route.get("/shorten", response_model=list[getRes] , status_code=status.HTTP_200_OK)
def get_urls(db:Session = Depends(get_db)):
    return controller.get_url(db)


@url_route.get("/shorten/{short_code}")
def get_single_url(short_code:str,db:Session = Depends(get_db)):
    return controller.get_single_url(short_code, db)

@url_route.delete("/shorten/{short_code}")
def delete_single_url(short_code:str,db:Session = Depends(get_db)):
    return controller.delete_single_url(short_code,db)