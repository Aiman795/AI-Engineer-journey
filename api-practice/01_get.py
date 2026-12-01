import requests
#t1
# r=requests.get("https://jsonplaceholder.typicode.com/posts/1")
# # print(dir(r))
# print(r.status_code)
# data = r.json()
# print(type(data))
# print(data["title"])

#t2
# r=requests.get("https://jsonplaceholder.typicode.com/posts")
# print(r.status_code)
# print(type(r.json()))
# print(len(r.json()))
# for post in r.json()[:5]:
#     print(post["title"])

#t3 creating url 
# user = {"userId": 3}
# r = requests.get("https://jsonplaceholder.typicode.com/posts", params=user)
# print(r.url)
# posts=r.json()
# print(len(posts))
# print(all(post["userId"] == 3 for post in posts))

#t4
# for code in [200, 404, 500]:
#     r = requests.get(f"https://httpbin.org/status/{code}")
#     print(code, r.status_code, r.ok)

#t5
# try:
#     r = requests.get("https://httpbin.org/status/404")
#     r.raise_for_status()
# except requests.exceptions.HTTPError as e:
#     print("Request failed:", e)
# else:
#     print("ok")

#t6
# try:
#     r = requests.get("https://httpbin.org/delay/5", timeout=15)
#     print(r.status_code)
#     print(r.elapsed)
# except requests.exceptions.Timeout:
#     print("The server took too long")

#t7
# r = requests.get("https://httpbin.org/headers", headers={"X-Practice": "hello"})
# print(r.json())
# print(r.headers["Content-Type"])


#t8
# payload = {"title": "test", "body": "hi", "userId": 1}

# r1 = requests.post("https://httpbin.org/post", json=payload)
# r2 = requests.post("https://httpbin.org/post", data=payload)

# print(r1.json()["headers"]["Content-Type"])
# print(r2.json()["headers"]["Content-Type"])
# print(r1.json()["json"])
# print(r2.json()["form"])

#t9
# import json
# params = {
#     "latitude": 33.68,       # Islamabad, or any city you like
#     "longitude": 73.05,
#     "current": "temperature_2m,wind_speed_10m",
# }
# r = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
# print(r.status_code)
# print(r.url)
# print(json.dumps(r.json(), indent=2))

#t10
# def fetch_json(url: str, params: dict | None = None) -> dict:
#     try:
#         r = requests.get("https://httpbin.org/delay/5", timeout=2)
#         print(r.status_code)
#         print(r.elapsed)
#     except requests.exceptions.Timeout:
#         print("The server took too long")
# fetch_json()


#image download
# i=requests.get("https://imgs.xkcd.com/comics/python.png")
# with open("comic.png","wb") as f:
#     f.write(i.content)

