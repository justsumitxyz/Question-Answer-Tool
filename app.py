import requests
import json
import os

API_KEY = os.getenv('API_KEY')
MODEL = "gemini-3.5-flash-lite"


headers = {'x-goog-api-key' : API_KEY, 'Content-Type' : 'application/json'}

url = f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:streamGenerateContent?alt=sse'

print('Hello!, I can answer all your Question. Just drop it below! \n \n ')
print('Just type "E" when you want to exit the session. \n')

while True:
    
    Q = input("Type :  ")
    if Q == 'E':
        print('We are quiting the session for now...\n')
        break
  
    
    body = { 'contents':[{'role' : 'user', 'parts' : [{'text': 'Answer the following Question in simply and briefly. \n \n'+ Q}]}]}
     
    r = requests.post(url,headers=headers,json= body ,timeout = 30,stream=True)
    print(r.status_code)
    r.raise_for_status()
    
    for line in r.iter_lines(decode_unicode = True):
        if line and line.startswith('data: '):
            chunk = json.loads(line[6:])
            parts = chunk['candidates'][0]['content'].get('parts',[])
            for p in parts:
                print(p.get('text',''), end = '',flush = True)
    print()          
              
