from pydantic import BaseModel, ConfigDict, Field

# * Fields that are not required have default values

class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    author: str = Field(min_length=1, max_length=50)

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    
    # * Will be used when we add database and will
    # * need to access attributes of the model 
    # * using dot notation (post.id instead of post["id"])
    model_config = ConfigDict(from_attributes=True)

    id: int
    date_posted: str