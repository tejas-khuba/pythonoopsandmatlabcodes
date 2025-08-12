import shelve
newshelf=shelve.open("my_file")
print(newshelf["cats"])