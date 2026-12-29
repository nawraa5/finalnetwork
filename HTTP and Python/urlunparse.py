from urllib.parse import urlunparse


scheme='http'
loc='www.w3schools.com'
path='/python/default.asp'
parms=''
qry=''
frgment=''


url_parts=(scheme,loc,path,parms,qry,frgment)


my_url=urlunparse(url_parts)


print("\nthe type of the output:",type(my_url))
print("the output value",my_url)
