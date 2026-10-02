from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# CORS Ayarları
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- VERİTABANI & MODELLER ---
# Kullanıcılar (username: password)
app_users = {
    "test@example.com": "123456",
    "admin": "password"
}

# Hatırlatıcılar (tarih ve saat eklendi)
fake_events_db = [
    {
        "id": 1, 
        "owner": "test@example.com", 
        "title": "Örnek Hatırlatıcı", 
        "description": "Bu bir test hatırlatıcıdır.", 
        "reminder_time": "2026-10-02T15:30"
    },
]

class UserRegister(BaseModel):
    username: str
    password: str

class EventCreate(BaseModel):
    title: str
    description: Optional[str] = None
    reminder_time: str  # Yıl-Ay-Gün Saat:Dakika

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# --- KULLANICI KAYIT ENDPOINT'İ ---
@app.post("/register")
async def register(user: UserRegister):
    if user.username in app_users:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bu kullanıcı adı zaten alınmış!"
        )
    app_users[user.username] = user.password
    return {"message": "Kayıt başarıyla oluşturuldu!", "username": user.username}

# --- GİRİŞ (LOGIN) ENDPOINT'İ ---
@app.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user_password = app_users.get(form_data.username)
    if not user_password or user_password != form_data.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Hatalı kullanıcı adı veya şifre"
        )
    return {"access_token": form_data.username, "token_type": "bearer"}

# --- HATIRLATICI LİSTELEME ---
@app.get("/events/")
async def get_events(token: str = Depends(oauth2_scheme)):
    user_events = [e for e in fake_events_db if e["owner"] == token]
    return user_events

# --- YENİ HATIRLATICI EKLEME (ZAMANLI) ---
@app.post("/events/")
async def create_event(event: EventCreate, token: str = Depends(oauth2_scheme)):
    new_event = {
        "id": len(fake_events_db) + 1,
        "owner": token,
        "title": event.title,
        "description": event.description,
        "reminder_time": event.reminder_time
    }
    fake_events_db.append(new_event)
    return new_event