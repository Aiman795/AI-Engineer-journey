import asyncio
import time
import httpx
import requests

#coroutines
# async def work(name,seconds):
#     print("start",name)
#     await asyncio.sleep(seconds)
#     print("end",name)
# async def main():
#     coro=work("printing",2) #coroutine waits until awiat
#     result=await coro
# asyncio.run(main())

#t1 will take 6 seconds
# def work_sync(name,seconds):
#     print("start",name)
#     time.sleep(seconds)
#     print("end",name)
#     return name
# start = time.perf_counter()
# results = [work_sync("A", 3), work_sync("B", 1), work_sync("C", 2)]
# print(results)
# print(f"total: {time.perf_counter() - start:.2f}s")

#t2,t3,t4 will take 3 seconds
# async def work(name,seconds):
#     print("start",name)
#     await asyncio.sleep(seconds)
#     print("end",name)
#     return name

# async def main():
#     start = time.perf_counter()
#     results=await asyncio.gather(work("A",2),work("B",1),work("C",3)) #gather is list but it does not handle errors so its better to use create_task
#     # task1=asyncio.create_task(work("printing",2))
#     # task2=asyncio.create_task(work("printing",2))
#     # task3=asyncio.create_task(work("printing",2))
#     # result1=await task1
#     # result2=await task2
#     # result3=await task3
#     print(f"total: {time.perf_counter() - start:.2f}s")
# asyncio.run(main())

#t5



# async def main():
#     async with httpx.AsyncClient(timeout=10) as client:
#         r = await client.get("https://jsonplaceholder.typicode.com/posts/9")
#         print(r.json()["title"])

# asyncio.run(main())

#t6
# async def get_post(client, post_id):
#     r = await client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
#     r.raise_for_status()
#     return r.json()["title"]

# async def main():
#     start = time.perf_counter()
#     async with httpx.AsyncClient(timeout=10) as client:
#         coros = [get_post(client, i) for i in range(1, 21)]
#         titles = await asyncio.gather(*coros)
#     print(len(titles))
#     print(titles[:3])
#     print(f"total: {time.perf_counter() - start:.2f}s")

# asyncio.run(main())


#t7
# start = time.perf_counter()
# titles = []
# with requests.Session() as s:
#     for i in range(1, 21):
#         r = s.get(f"https://jsonplaceholder.typicode.com/posts/{i}", timeout=10)
#         titles.append(r.json()["title"])
# print(len(titles))
# print(f"total: {time.perf_counter() - start:.2f}s")

#t8 the semaphore: limiting how many requests run at the same time
async def get_post(client, sem, post_id):
    async with sem:
        r = await client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
        r.raise_for_status()
        return r.json()["title"]

async def main():
    start = time.perf_counter()
    sem = asyncio.Semaphore(50)      # created inside main
    async with httpx.AsyncClient(timeout=10) as client:
        coros = [get_post(client, sem, i) for i in range(1, 101)]
        titles = await asyncio.gather(*coros)
    print(len(titles))
    print(f"total: {time.perf_counter() - start:.2f}s")

asyncio.run(main())
