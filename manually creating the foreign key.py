from pymongo import MongoClient


try:
    #Connected to the MongoDb server, using the connection string
    client = MongoClient("mongodb+srv://pawanvikasitha2001:pawan123@cluster0.h3bn3.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

    #Creating databas and tables(collections)
    mydb = client["TestMongoDB"]
    book_collection = mydb["book"]
    author_collection = mydb["author"]

    #Parse some values to the tables ()If we do not pass any data to the tables they won't create.)
    #values = [  { "book_id": 2, "book_name": "Kusumsara", "author_id": 1},
    #            { "book_id": 3, "book_name": "Gamperaliya", "author_id": 2},
    #            { "book_id": 4, "book_name": "Chithratya", "author_id": 1}]
    #book_collection.insert_many(values)


    #values = [  { "author_id": 1, "author": "Sibil Weththasingha"}, {"author_id": 2, "author": "Martin Wikramasigha"}]
    #author_collection.insert_many(values)


    #Reading all values from "book"" table
    for book in book_collection.find(): #1st Query : SELECT * FROM book

        autor_id_in_book_collection = book['author_id'] #2nd Query : SELECT author_id FROM book
        authors_of_book = author_collection.find_one({ "author_id" : autor_id_in_book_collection }) #3nd Query : SELECT author_id FROM authors WHERE author.author_id IN {autor_id_in_book_collection}
                                                                                                    #Manually creating the forign key

        print(book['book_name'], ": ",authors_of_book['author'])





    client.close()

except Exception as e:
    raise Exception("The following error occurred:", e)
