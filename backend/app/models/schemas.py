from pydantic import BaseModel, AnyHttpUrl


class FetchVideoRequest(BaseModel):
    url: AnyHttpUrl


class FetchVideoResponse(BaseModel):
    video_url: AnyHttpUrl
