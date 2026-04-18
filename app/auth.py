
    
from fastapi import HTTPException, Request
from .config import API_TOKEN

def check_token(request: Request):
    auth = request.headers.get('authorization')

    print("=== REQUEST DEBUG ===")

    print("Method:", request.method)

    print("URL:", request.url)

    print("Base URL:", request.base_url)

    print("Path:", request.url.path)

    print("Headers:", dict(request.headers))

    print("Query Params:", dict(request.query_params))

    print("Path Params:", request.path_params)

    print("Cookies:", request.cookies)

    print("Client:", request.client)

    print("Client IP:", request.client.host if request.client else None)

    print("State:", request.state.__dict__)

    print("=====================")    

    if not auth or not auth.startswith('Bearer '):
        raise HTTPException(status_code=401, detail='Missing bearer token')
    token = auth.split(' ',1)[1].strip()

    print ("Extracted Token:", token)
    print ("Expected Token:", API_TOKEN)
    
    if token != API_TOKEN:
        raise HTTPException(status_code=401, detail='Unauthorized')