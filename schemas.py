from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookmarks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    collection_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookmarks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    collection_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    parent_comment_id: Optional[Union[int, float]]=None
    body: str
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    parent_comment_id: Optional[Union[int, float]]=None
    body: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IdeaTags(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None


class ReadIdeaTags(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class IdeaVotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None


class ReadIdeaVotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Ideas(BaseModel):
    author_id: Optional[Union[int, float]]=None
    title: str
    one_liner: Optional[str]=None
    description: str
    category: Optional[str]=None
    stage: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadIdeas(BaseModel):
    author_id: Optional[Union[int, float]]=None
    title: str
    one_liner: Optional[str]=None
    description: str
    category: Optional[str]=None
    stage: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    name: str


class ReadTags(BaseModel):
    name: str
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: str
    email: str
    password: str
    avatar_url: Optional[str]=None
    reputation_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password: str
    avatar_url: Optional[str]=None
    reputation_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostIdeaTags(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    name: str = Field(..., max_length=50)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookmarks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    collection_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIdeas(BaseModel):
    author_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    one_liner: Optional[str]=None
    description: str = Field(..., max_length=100)
    category: Optional[str]=None
    stage: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeasId(BaseModel):
    id: str = Field(..., max_length=100)
    author_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    one_liner: Optional[str]=None
    description: str = Field(..., max_length=100)
    category: Optional[str]=None
    stage: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostIdeaVotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutIdeaVotesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    value: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutBookmarksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    collection_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: str = Field(..., max_length=50)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    avatar_url: Optional[str]=None
    reputation_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    username: str = Field(..., max_length=50)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    avatar_url: Optional[str]=None
    reputation_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    parent_comment_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    parent_comment_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeaTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeasIdQueryParams(BaseModel):
    """Query parameter validation for get_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookmarksIdQueryParams(BaseModel):
    """Query parameter validation for get_bookmarks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeasIdQueryParams(BaseModel):
    """Query parameter validation for delete_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeaVotesIdQueryParams(BaseModel):
    """Query parameter validation for get_idea_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeaVotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_idea_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookmarksIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookmarks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
