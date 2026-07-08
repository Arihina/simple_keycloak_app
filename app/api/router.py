from urllib.parse import urlencode
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from loguru import logger
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.schemas import AddNote, AddNoteWithUserId, AddUser, SUserId
from app.config import settings
from app.models.base import NotesDAO, UsersDAO
from app.services.auth_dep import get_current_user, get_keycloak_client
from app.services.db_dep import (
    get_session_with_commit,
    get_session_without_commit,
)
from app.services.keycloak_client import KeycloakClient


router = APIRouter(prefix="/api", tags=["API"])
