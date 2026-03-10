# import requests
# import json

# url = "https://jsonplaceholder.typicode.com/posts"

# response = requests.get(url)

# data = response.json()

# print(len(data))

# with open("posts.json", "w") as file:
#     json.dump(data, file)

# # print(data[0]["title"])

# with open("posts.json", "r") as file:
#     saved_data = json.load(file)

# # print("Loaded posts:", len(saved_data))

# # for post in saved_data[:5]:
# #     print(post["title"])

# # keyword = input("Enter a word to search in titles: ")

# # for post in saved_data:
# #     if keyword.lower() in post["title"].lower():
# #         print(post["title"])


# for post in saved_data[:3]:
#     print(post["title"])
#     print(post["body"])
#     print("------")

numbers = [1,2,3,4,5]

print(numbers[0:4])