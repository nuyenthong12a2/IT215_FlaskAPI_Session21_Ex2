import jwt 
from datetime import datetime ,timedelta,timezone 

SECRET_KEY = "Rikkei_Sercet_Key_Super_Sercer_123!"
ALGORITHM = "HS256"

def create_access_token(data:dict,expires_minutes:int)->str:
    """ Tạo Access Token với dữ liệu Payload và thời gian hết hạn
    """    
    to_encode = data.copy()
    expire  = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    
    to_encode.update({"exp":expire})
    
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt
def decode_access_token(token:str)->dict:
    """ Giải mã và kiểm tra tính hợp lệ của Access Token
    """    
    try:
        decoded_data = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return decoded_data
    except jwt.ExpiredSignatureError:
        raise Exception("Token đã hết hạn . Vui lòng đăng nhập lại.")
    except jwt.InvalidTokenError: 
        raise Exception("Token không hợp lệ hoặc đã bị sửa đổi.")

if __name__ =="__main__":
    token = create_access_token(
        data = {
            "sub":"student01@gmail.com",
            "user_id":1,
            "role":"student"
        },
        expires_minutes=30
    )
    print("=== TOKEN ĐƯỢC TẠO RA")
    print(token)
    print("\n Kết quả giải mã")
    print(decode_access_token(token))
    