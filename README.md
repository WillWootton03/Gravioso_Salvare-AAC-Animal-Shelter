CS 340 README – William Wootton

**About the Project/Project Title** <br/>
This project focuses on the backend of an animal shelter database and creating a comprehensive list and guide to all animals and their status within the shelter. You can find useful information about each animal and add or remove animals from the shelters database using simple remove, create, and find capabilities.

Motivation <br/>
This project exists to provide a service to anyone who wishes to search for an animal in our database. This can be potential owners looking for a new furry friend, employees at the shelter needing to remove a newly adopted animal, or adding any new animals entered in the shelter. This provides a much-needed service to any who would want to search and access all animals within our shelter.

Getting Started <br/>
This is an example of how you may give instructions on setting up your project locally: “To get a local copy up and running, follow these simple example steps.” 

Installation <br/>
Python <br/> 
MongoDB <br/>

**Code Examples** <br/>
********
Given a query set being {“key” : “value”} will return all animals found containing said query, for 	example to find all cats the query-set would be {“animal_type” : “Cat”}.
```python
    def read(self, query):
        # Use try as a safe way to query and raise exception if it fails
        try:
            # set cursor var which uses MongoDB cursor when searching on our query param
            cursor = self.database.animals.find(query)
            # returns the list of all items found when using query
            return list(cursor)
```
********
This code snippet is used when adding to the database, it gets the record number or what place 	in the database this record will be. Then using insert_one inserts the animal data you use when 	calling this function.
```python
   def create(self, data):
        # Checks to make sure there is data in create
        if data is not None:
            # Calls get next record to keep track of each record 
            data["rec_num"] = self.getNextRecord()
            # Inserts data in database
            self.database.animals.insert_one(data)  # data should be dictionary      
            return True
```
********
Utilizing pymongo’s functionality we can use the update_many we can use this to update a single item or multiple items. We can set this assignment equal to a variable then get the desired output of the length of the modified items by using pymongo’s modified_count which returns the number of rows we edited.
 ```python
     def update(self, query: {}, update: {}):
        """An update method based on a query search, that updates all items found"""
        """
            query: Queryset of key value pairs to search items to update
            update: Queryset of key value pairs that will be updated on query qs
        """
        res = self.database.animals.update_many(query, {'$set' : update})
                                                
        return res.modified_count
 ```                             
************
Using pymongo’s functionality of delete_many we can delete a single entry or multiple entries based on the declared parameter. Similar to the update function we use res to save this as a variable which is a DeleteResult, and using deleted_count we can count the amount of results to return the number of deleted rows.
```python
    def delete(self, query: {}):
        """A delete method to delete one or many objects from the animals database"""
        """
            query: Queryset of key value pairs to search and delete rows matching qs
        """                    
        res = self.database.animals.delete_many(query)
        
    
        return res.deleted_count
```                                   
************
**Functionality** <br/>
MongoDB was used as the database management system for this project, as with the inconsistency of data, from some animals not having names, to other forms of missing data. Using a NoSQL database fits better than a rigid relational database where we would need to be more strict in the data in our database. <br/> <br/>
**Tools Used** <br/>
Dash provides us a way to visually represent our data in a way that is digestible to our users, the ability to create a datatable, that allows for filtering, and selection fits the use for our database. We utilize the table to allow users to search and filter specific attributes of our animals, we display a pie chart of the distribution of data for a selected column. We also display a geolocation map which shows where in the Austin Texas area each animal is located. <br/> <br/>
**Steps Taken**<br/>
It is important for this project to allow quick and easy filtering for any animal that may be required, our interactive data table provides users with a simple and efficient way to find any animal they may wish within our database. It also allows for filtering so only specific animals appear in the table. The pie chart displays the distribution of attributes for our animals, and can be changed from column to column at the users will. Finally the geolocation map allows users to see exactly where these animals are located. <br/> <br/>
**Challenges** <br/>
Initially I was set on the idea of creating filtering dropdowns above the table to help filter the data in an easy way, but after messing around for 4-5 hours it wasn’t working as I wanted and working by just searching in the data table I found to be easier and more customizable for the user. <br/> <br/>

**How to write maintainable and adaptable code** <br/>
When writing code the most important thing is to think ahead, more than likely you or a team member will need to refactor, rewrite, or reuse this code and its important that the code can be readable, maintainable, and reusable in all cases. For example in this project in the delete method we use the delete_many function in MongoDB in case the queryset parameter returns more than a single row. This means when we want to delete all german shepherds this is easily done using MongoDB’s built in functions. These methods can easily be used when attempting to create a much more detailed website allowing for admin use of adding and removing animals, as well as a full website for users to interact with. <br/> <br/>

**How do you approach a problem as a computer scientist** <br/>
When approaching this assignment, I feel as though I am finally at a point where I am not so hung up by things like syntax and wondering how to make code do what I want it to do. Instead now I have gotten to the more enjoyable part of problem solving how can I represent stuff from an idea into an actual program. When working on this project I was able to question myself and I really began to use tests to a degree I haven’t got to yet to thoroughly test my code.<br/> <br/>

**What do computer scientists do and why does it matter** <br/>
Many people believe computer science is about mindless coding, but the more I learn and study and understand the profession the more I realise it almost entirely consists of problem solving and brainstorming ways to achieve an idea. I notice this when I am coding a website where the majority of the time I spent was trying to break down how different features worked together. I truly notice it when I am coding for game design and development in my free-time and how I can make everything interact together so it creates a seamless experience. <br/> <br/>


