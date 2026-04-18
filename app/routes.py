from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from .auth import check_token
from .keyboard import run_action
import time, threading
from .config import DEBOUNCE_SECONDS

router = APIRouter()
templates = Jinja2Templates(directory='app/templates')
last_trigger = {}
lock = threading.Lock()

def debounce(action):
    now = time.time()
    with lock:
        prev = last_trigger.get(action, 0)
        if now - prev < DEBOUNCE_SECONDS:
            return False
        last_trigger[action] = now
        return True

@router.get('/', response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse('index.html', {'request': request})

@router.get('/health')
def health():
    return {'ok': True}

@router.post('/api/command/{action}')
def command(action:str, request: Request):
    check_token(request)
    if not debounce(action):
        return JSONResponse({'message':'Ignored duplicate tap'}, status_code=429)
    try:
        run_action(action)
        return {'message': f'{action} executed'}
    except Exception as e:
        return JSONResponse({'message': str(e) + str(request)}, status_code=400)