from pydantic import BaseModel, ConfigDict, HttpUrl



class urlReqBody(BaseModel):
    originalUrl:HttpUrl


class urlRes(BaseModel):
    short_Url : str
    short_code :str
    id:int



class getRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    original_url : str
    short_code :str
    id:int
