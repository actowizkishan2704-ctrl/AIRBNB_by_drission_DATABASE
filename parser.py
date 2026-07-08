from db import conn,cursor
from rich import print
import requests
import json
import jmespath

cursor.execute("select id,hotels_url from hotel_urls where status=0")
urls=cursor.fetchall()

all_hotel_urls=[]
for url in urls:
    print(url)
    hotel_link=url.get("hotels_url")
    all_hotel_urls.append(hotel_link)


    headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,gu;q=0.8,bho;q=0.7,so;q=0.6',
    'cache-control': 'no-cache',
    'ect': '4g',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'sec-ch-device-memory': '16',
    'sec-ch-dpr': '1.5',
    'sec-ch-ua': '"Not;A=Brand";v="8", "Chromium";v="150", "Google Chrome";v="150"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-ch-viewport-width': '611',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36',
    'Cookie': '_user_attributes=%7B%22curr%22%3A%22INR%22%7D; bev=1781513422_EANzY5N2NkZGRhMm; everest_cookie=1781513422.EAN2E2NmRlNzVhMmU1ZD.N2gNDh-JYczSEIC1AZWW_Uwhj9TCorB8l4ImHFlS-HQ; _cci=cban%3Aac-30974e6a-64f0-4bf9-a8de-4b4ceac80b15; _ccv=cban%3A0_183215%3D1%2C0_200000%3D1%2C0_183345%3D1%2C0_183243%3D1%2C0_183216%3D1%2C0_179751%3D1%2C0_200003%3D1%2C0_200005%3D1%2C0_179750%3D1%2C0_179737%3D1%2C0_179744%3D1%2C0_179739%3D1%2C0_179743%3D1%2C0_179749%3D1%2C0_200011%3D1%2C0_183217%3D1%2C0_183219%3D1%2C0_179747%3D1%2C0_179740%3D1%2C0_179752%3D1%2C0_183241%3D1%2C0_200007%3D1%2C0_210000%3D1%2C0_210001%3D1%2C0_210002%3D1%2C0_210003%3D1%2C0_210004%3D1%2C0_210010%3D1%2C0_210012%3D1%2C0_210008%3D1%2C0_210016%3D1%2C0_210017%3D1%2C0_210018%3D1%2C0_210020%3D1%2C0_210021%3D1%2C0_210022%3D1%2C0_210026%3D1%2C0_210027%3D1; tzo=330; ak_bmsc=F6B4C738D536CF7E3CFA25BE08E5A2E3~000000000000000000000000000000~YAAQLRzFF3qsSxifAQAAvn/KQQAkahTcO4iy07AnmhO5w15l0O8hot2m4SE6cuixmaoF1jyc27qEatxuL4r4WRkOzpSLDFbHCrBeXu+6Z+sluzkfYXbPrvaJXHJtFoyA1at3UpqPI4Z301zrr6WK2ERKGLpowXySnwreKYY91d9Egl+kxmK4Rpt5gLNxawm3wzBolL5A7fKebORuv7ws0AegC2xw5WxxTbN8dPEaIZHIRioRucp33VRE7CJ5Lh75URV4vceDvH5Wpt5iEM+JnopyIVSm0MmXS7SMRNfMc65XrrnHZMEOxlsKHCaLePDKPivcjlcd+Kum4a1e4cjWtdQF/qfvYAh2bwlSs2ub1/BRIdVMis5gvpugVgiN2107l0oS; jitney_client_session_id=5d6cd436-ce5f-4f2c-9705-c9bea37b0a3b; jitney_client_session_created_at=1783515418.368; previousTab=%7B%22id%22%3A%221061cfa5-4c90-4e0d-86c0-90e0caaa3250%22%7D; jitney_client_session_updated_at=1783515714.886; cfrmfctr=MOBILE; cbkp=1; frmfctr=compact; datadome=bXYOGXnbNcaDp1hKwucM92QivB~Y05s~OPX9Cfecl0a9s16YAjsuGy9SFOm5_wqKJjrn_H_vg2daLxm32R3mfcRhvg0Ch8kfLXvvl2MOpFURQ4tHPxD72S_W2jnmBRISsw8590tlFVCAZ3iT6htMVG; _user_attributes=%7B%22curr%22%3A%22INR%22%7D; bev=1781513422_EANzY5N2NkZGRhMm; everest_cookie=1781513422.EAN2E2NmRlNzVhMmU1ZD.N2gNDh-JYczSEIC1AZWW_Uwhj9TCorB8l4ImHFlS-HQ'
    }

    response = requests.request("GET", hotel_link, headers=headers)
    if response.status_code==200:
        filename=response.url.split("/")[-1]
        print(response.url)
        print(response.status_code)
        with open(f"urls_response/response{filename}.html",'w',encoding='utf-8')as f:
            f.write(response.text)    
        cursor.execute(f"UPDATE hotel_urls SET status=1 where id={url.get("id")}")  
        conn.commit()  
        
            
    else:
        print(response.status_code)
        print(response.url)
        print("check....")
        # print(response.content)
    # data=response.json()
    # with open("hotel_details.json",'w',encoding='utf-8')as f:
    #     json.dump(data,f,indent=4)
    
    


    
    
    
conn.commit()
conn.close()