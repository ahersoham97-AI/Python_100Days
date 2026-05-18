capitals={
    "France":"Paris",
    "Germany":"Berlin",
}#nested list in dictionary
# travel_log={
#     "France":["Paris","Bunny","Dijon"],
#     "Germany":["stuttgart","Berlin"],
# }

# nested_list=["A","B",["C","D"]]
# print(nested_list[2][1])
# travel_log={
#     "France":{
#         "num_times_visited":8,
#         "cities_visited":["paris","lille","dijon"]
#     },
#     "Germany":["Hitler","Berlin"],
# }
travel_log = {
  "France": {
    "cities_visited": ["Paris", "Lille", "Dijon"],
    "total_visits": 12
   },
  "Germany": {
    "cities_visited": ["Berlin", "Hamburg", "Stuttgart"],
    "total_visits": 5
   },
}
print(travel_log["Germany"]["cities_visited"])