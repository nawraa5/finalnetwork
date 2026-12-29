from urllib.parse import urlparse


url= "https://www.google.com/"

t=urlparse(url)



print(t,"\n")


for i in t:
    if i !="":
        print(i)
    else:
        print(">empty<")

