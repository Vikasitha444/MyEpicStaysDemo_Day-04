from pymongo import MongoClient

try:

    client = MongoClient("mongodb+srv://pawanvikasitha2001:pawan123@cluster0.h3bn3.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

    database = client["Reserve_DB"]
    collection = database["Booking"]

    #CREATE
    mydb = client["TestMongoDB"]
    collection = mydb["customers"]
    values = { "name": "John", "address": "Highway 37" }
    x = collection.insert_one(values)
    print(x.inserted_id)


    #READ
    results = collection.find_one({ "lectureName" : "Kavindu Dhananjaya" })
    #print(results)


    myquery = { "address": "Highway 37" }
    mydoc = collection.find(myquery)

    for x in mydoc:
        print(x)



    #delete
    myquery = { "address": "Mountain 21" }
    collection.delete_one(myquery)


    #drop collection
    #collection.drop()

    #Update
    myquery = { "address": "Valley 345" }
    newvalues = { "$set": { "address": "Canyon 123" } }

    collection.update_one(myquery, newvalues)

    #print "customers" after the update:
    for x in collection.find():
      print(x)

    client.close()

except Exception as e:
    raise Exception("The following error occurred:", e)
