import random
import string
from sqlalchemy.orm import Session
from src.urlshort.dtos import urlReqBody, urlRes
from src.urlshort.model import URL
from fastapi import HTTPException
from src.utils.cache import url_cache
from src.utils.settings import settings


def generate_short_code(length: int = 6):
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))



def create_url(req: urlReqBody, db: Session) -> urlRes:
    original_url = str(req.originalUrl)

    existing_url = db.query(URL).filter(URL.original_url == original_url).first()
    if existing_url:
        return urlRes(
            id=existing_url.id,
            short_Url=f"{settings.BASE_URL}/{existing_url.short_code}",
            short_code=existing_url.short_code,
        )
 
    short_code = generate_short_code()
    while db.query(URL).filter(URL.short_code == short_code).first():
        short_code = generate_short_code()

    new_url = URL(original_url= original_url,short_code=short_code);
    db.add(new_url)
    db.commit()
    db.refresh(new_url);
    return urlRes(
          id=new_url.id,
        short_Url=f"{settings.BASE_URL}/{new_url.short_code}",
        short_code=new_url.short_code,
    )



def get_url(db:Session):
    urls = db.query(URL).all()
    return urls


def get_single_url(short_code:str,db:Session):
    cached = url_cache.get(short_code)
    if cached is not None:
        return cached

    is_data = db.query(URL).filter(URL.short_code == short_code).first()

    if not is_data:
        raise HTTPException(status_code=404, detail="data is not found")

    result = {
        "id": is_data.id,
        "original_url": is_data.original_url,
        "short_code": is_data.short_code,
    }
    url_cache.set(short_code, result)
    return result


def delete_single_url(short_code:str,db:Session):
    is_data = db.query(URL).filter(URL.short_code == short_code).first()
    if not is_data:
            raise HTTPException(status_code=404, detail="data is not found")
    db.delete(is_data);
    db.commit()
    url_cache.delete(short_code)
    return "deleted "