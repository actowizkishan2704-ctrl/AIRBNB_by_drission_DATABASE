from DrissionPage import ChromiumPage, ChromiumOptions
from DrissionPage.common import Keys
import json
import time
import jmespath
from rich import print  
from db import conn,cursor


browser = ChromiumPage()
tab = browser.latest_tab
tab.listen.start(targets='https://www.airbnb.co.in/api/v3/StaysSearch')
tab.get("https://www.airbnb.co.in/")
# if tab.ele("xpath://div[@class='ctg01h7 atm_9s_1txwivl atm_ar_1bp4okc atm_h_1h6ojuz i1h71q1d f2v3hgb atm_2d_9rdmi7 atm_ks_15vqwwr dir dir-ltr']"):
#     tab.ele("xpath://div[@class='crxfja2 atm_mk_stnw88 atm_9s_1txwivl atm_tk_183y3yt atm_n3_1tcgj5g atm_wq_kb7nvz atm_tk_o7aogt__oggzyc atm_vy_1ylpe5n_1ttlabj atm_e2_1ylpe5n_1ttlabj dir dir-ltr']").click()
    
location=tab.ele("xpath://input[@placeholder='Search destinations']").input("Ahmedabad")
location.input(Keys.ENTER)

dates= tab.eles("xpath://div[@class='mjfhmhj atm_9s_11p5wf0 atm_dz_1u8mbql atm_n5_fvkkyg atm_84_hms6az atm_vy_1osqo2v atm_l8_1w78mzc atm_ks_zryt35 atm_fb_1cl4t0h atm_dg_my63lx_wwm54o m1sxtgte atm_gw_d4y9na dir dir-ltr']")
dates[0].ele("xpath://button[@data-state--date-string='2026-07-12']").click(by_js=True)
dates[1].ele("xpath://button[@data-state--date-string='2026-08-22']").click(by_js=True)

tab.ele("xpath://div[@class='f1izdi3g atm_c8_1h3mmnw atm_g3_1vnrj90 atm_fr_b3emyl atm_cs_1dh25pa atm_7l_1kkyeqd atm_vv_1q9ccgz atm_ks_zryt35 atm_sq_1l2sidv dir dir-ltr']").click()
guests=tab.eles("xpath://div[@class='cnhxj7b atm_7l_1dmvgf5 atm_9s_1txwivl atm_h_1h6ojuz atm_fc_1yb4nlp atm_be_1q9ccgz atm_cx_19bvopo atm_lb_vc8j1f atm_ll_z5c6c2 atm_40_1wsk2zt_1i0dyc0 atm_jb_p2n4d6__oggzyc atm_lb_1q5uunn__2ygr2h atm_lb_9miv1k__600n0r dir dir-ltr']")
guests[0].ele("xpath://button[@aria-label='Increase Adults']").click()
guests[1].ele("xpath://button[@aria-label='Increase Children']").click()
guests[2].ele("xpath://button[@aria-label='Increase Infants']").click()
guests[3].ele("xpath://button[@aria-label='Increase Pets']").click()

tab.ele("xpath://div[contains(text(),'Search')]").click()


all_urls=[]
for page in tab.listen.steps():
    print("utrl--",page.url)
    with open("first_page_res.json",'w',encoding='utf-8')as f:
        json.dump(page.response.body,f,indent=4)
    ids=jmespath.search("data.presentation.staysSearch.mapResults.staysInViewport[*].listingId",page.response.body)
    for id in ids:
        hotel_urls=f"https://www.airbnb.co.in/rooms/{id}"
        all_urls.append(hotel_urls) 
        cursor.execute("""INSERT INTO hotel_urls(hotels_url,status) VALUES(%s,%s)""",
                           (hotel_urls,0))   
    break
        

while tab.ele("xpath://a[@aria-label='Next']"):
    print("url--",tab.url)
    tab.listen.start(targets="https://www.airbnb.co.in/api/v3/StaysSearch")
    tab.ele("xpath://a[@aria-label='Next']").click()
    time.sleep(1)
    for pages in tab.listen.steps():
        file_name=tab.url.split("=")[-1]
        with open(f"nexts_pages/response{file_name}.json",'w',encoding='utf-8')as f:
            json.dump(pages.response.body,f,indent=4)
        ids=jmespath.search("data.presentation.staysSearch.mapResults.staysInViewport[*].listingId",pages.response.body)
        for id in ids:
            hotel_urls=f"https://www.airbnb.co.in/rooms/{id}"
            all_urls.append(hotel_urls)
            cursor.execute("""INSERT INTO hotel_urls(hotels_url,status) VALUES(%s,%s)""",
                           (hotel_urls,0))
        break
conn.commit()   
conn.close()
with open("hotel_urls.json",'w',encoding='utf-8')as f:
    json.dump(all_urls,f,indent=4)

browser.close()