#in main branch we have seen we can fill with request.post method
#now i am filling the file upload with this 


import requests
from bs4 import BeautifulSoup

URL_ ="https://cgi-lib.berkeley.edu/ex/fup.cgi"

#currently only text file

with open("file.txt","r") as file_:
    content = file_.read()


data_ = {"upfile": content , "note":"This file i will upload to github :)"}

req = requests.post(url = URL_ , data = data_ , verify = False)

data = req.text

soup = BeautifulSoup(data,"html.parser")

note = soup.blockquote.text
upfile_content = soup.pre.getText()

print(note)
print(upfile_content)
