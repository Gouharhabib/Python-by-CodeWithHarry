marks = {
    "Md" : 20,
    "Gouhar" : 56,
    "Habib" : 34
}

print(marks, type(marks))
print(marks["Gouhar"])
marks["Md"]

# print(marks.items()) # Tuples ke form me Output ayega is trha
# print(marks.keys()) # Isko likhne se Keys item print hoti hai like maine jo likha wo ''dict_keys(['Md', 'Gouhar', 'Habib'])''
# print(marks.values()) # Isko likhne se Values item print hoyi hai like maine jo likha wo ''dict_values([20, 56, 34])''
# marks.update({"Gouhar": 99, "Shoaib": 78}) # Isme jis values ko update krna hai wo kr skte hai but koi or keys ko add krna hai to isse wo bhi kr skte hai.
# print(marks)

print(marks.get("Gouhar")) # Prints None
print(marks["Gouhar"]) # Returns an error



