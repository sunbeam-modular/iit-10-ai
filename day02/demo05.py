import requests
# get novels from given url and display it

try:
    books_url = "https://nilesh-g.github.io/learn-web/data/novels.json"
    resp = requests.get(books_url)
    resp.raise_for_status() # check if req is successful, if not throw the exception
    # result = resp.text # retrieve raw text data
    # print(result)
    result = resp.json()
    print("result type:", type(result))
    for item in result:
        print(item)
except Exception as err:
    print("ERROR:", err)
