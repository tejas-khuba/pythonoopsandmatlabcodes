import shelve
cats=["zophie","pooka","simon"]
myshelf=shelve.open("my_file")
myshelf["cats"]=cats
myshelf.close()
