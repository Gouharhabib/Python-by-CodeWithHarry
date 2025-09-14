friends = ["Apple", "Orrange", 5, 345.06, False, "Akash", "Rohan"]

print(friends)

friends.append("Gouhar") # append means chipka dena last me list ke andr (At the end krta hai)
print(friends)

l1 = [1, 76, 64, 4, 35, 6]
# l1.sort() # Ye .sort list ko accending order me arrange/sort kr deta hai
# l1.reverse()  # Ye .reverse list ko decending order me arrange/reverse kr deta hai
# l1.insert(3, 444444) # .insert list ke beech me insert krta hai like (3, 4444) likhaiska matlab 3rd index pr 44444 no paste/insert hoga 
l1.pop(3) # ye .pop() list me se jitna number dalege utnanumber waleindex ke number ko delete kr dega isliye .pop(3) dale to [1, 76, 64, 4, 35, 6] '4' ko delete kr dega uske baad
print(l1.pop(3)) # agar  print(l1.pop(3)) likhe to [1, 76, 64, 35, 6] isme  3rd index wale number ko list me se pop/delete kr dega uske baad jo no delete kiya ahi usko print krega Like 35 print kr dega

print(l1)