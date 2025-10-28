# from datetime import datetime
# import uuid
# from pydantic import BaseModel, Field

# class User(BaseModel):
#     id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
#     name: str
#     password: str
#     created_at: datetime = Field(default_factory=datetime.utcnow)
