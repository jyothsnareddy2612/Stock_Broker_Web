from pydantic import BaseModel, HttpUrl


class WebhookRegistration(BaseModel):
    url: HttpUrl
