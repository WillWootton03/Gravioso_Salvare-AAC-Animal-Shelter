# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, user, password, host = 'localhost', port = 27017, db = 'aac', col = 'animals'): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = user 
        PASS = password
        HOST = host 
        PORT = port 
        DB = db 
        COL = col 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # a method to return the next available record number for use in the create method
    def getNextRecord(self):
        # sets the current last record to the last record number in the db
        last = self.collection.find_one(sort=[("rec_num", -1)])
        # last should be the last row / entry in the db 
        if last and "rec_num" in last:
            # return the last records record number plus one to increment record number
            return last["rec_num"] + 1
        # if there are no records then record number is the first record
        return 1
    
   # Method to create a new row in the db
    def create(self, data):
        # Checks to make sure there is data in create
        if data is not None:
            # Calls get next record to keep track of each record 
            data["rec_num"] = self.getNextRecord()
            # Inserts data in database
            self.database.animals.insert_one(data)  # data should be dictionary      
            return True
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 
        
    def create_many(self,  data: [{}]):
        """A create method that takes in a list of new animals and attempts to add them all to the database

            data: A list of new animals to be added to the dataset
        """
        if data is not None:
            for animal in data:
                animal['rec_num'] = self.getNextRecord()
            try: 
                self.database.insert_many(data)
            except Exception as e:
                print("failed creating multiple animals", e)

        
    # Create method to implement the R in CRUD.
    def read(self, query):
        # Use try as a safe way to query and raise exception if it fails
        try:
            # set cursor var which uses MongoDB cursor when searching on our query param
            cursor = self.database.animals.find(query)
            # returns the list of all items found when using query
            return list(cursor)
        # if something goes wrong instead of crashing with error just print fail and why it failed
        except Exception as e:
            print("fail", e)
            
    def update(self, query: {}, update: {}):
        """An update method based on a query search, that updates all items found"""
        """
            query: Queryset of key value pairs to search items to update
            update: Queryset of key value pairs that will be updated on query qs
        """
        res = self.database.animals.update_many(query, {'$set' : update})
                                                
        return res.modified_count
                                                
    
    def delete(self, query: {}):
        """A delete method to delete one or many objects from the animals database"""
        """
            query: Queryset of key value pairs to search and delete rows matching qs
        """                    
        res = self.database.animals.delete_many(query)
        
    
        return res.deleted_count
                                        