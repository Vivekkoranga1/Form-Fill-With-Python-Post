#First i make a webform from flask framework
#Then i am hosting it to replit now i am using using post method to fill form 
#Data is used to send data into body ,like json  



import requests



URL_ = "https://barren-shameless-trust--vivekkorangacse.replit.app/submit"



my_data = {"name":"vivek","email":"vivekxx@gmail.com"}
response = requests.post(url = URL_,data = my_data)


print(response.text)


