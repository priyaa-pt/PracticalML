a={
   "north" : {"loc" :"delhi", "vals": [10,20] },
   "south" : {"loc" :"blr"  , "vals": [30,40] },
   "east"  : {"loc" :"mum"  , "vals": [50,60] },
   "west"  : {"loc" :"kols"  , "vals": [70,80] },
  }


# Which zone has the max value
# max_value=0
# max_zone=""

# for z in a:
#     value = max(a[z]["vals"])

#     if value > max_value:
#         max_value=value
#         max_zone=z

# print(f"{max_zone}: {max_value}")


# Which zone has the minimum value
# min_value=float('inf')
# min_zone=""

# for z in a:
#     value = min(a[z]["vals"])

#     if value < min_value:
#         min_value=value
#         min_zone=z

# print(f"{min_zone}: {min_value}")


# Find the sum of each zone
for z in a:
    print(z, sum(a[z]["vals"]))