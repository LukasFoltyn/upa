import pymongo
from db_constants import DB_LOCATION, COLLECTION_NAME, DATABASE_NAME

# initialize MongoDB client, load database and collection
client = pymongo.MongoClient(DB_LOCATION)
db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]

print("\n#------------------------- QUERY EXAMPLE - 1 -------------------------#")
# Query 1: count all territories that have price for each year and where the price increased each year
count = collection.count_documents({
    "$and": [
        { "properties.PRICE_2018": { "$exists": True, "$ne": "" } },
        { "properties.PRICE_2019": { "$exists": True, "$ne": "" } },
        { "properties.PRICE_2020": { "$exists": True, "$ne": "" } },
        { "properties.PRICE_2018": { "$ne": "neoceněno" } },
        { "properties.PRICE_2019": { "$ne": "neoceněno" } },
        { "properties.PRICE_2020": { "$ne": "neoceněno" } },
        {
            "$expr": {
                "$and": [
                    { "$lt": [{ "$toInt": "$properties.PRICE_2018" }, { "$toInt": "$properties.PRICE_2019" }] },
                    { "$lt": [{ "$toInt": "$properties.PRICE_2019" }, { "$toInt": "$properties.PRICE_2020" }] }
                ]
            }
        }
    ]
})
print(f"Price increased each year in {count} territories.")

print("\n#------------------------- QUERY EXAMPLE - 2 -------------------------#")
# Query 2: find all territories in a 1 km radius from a specific location within the price range 800-900 in 2020
territories = collection.find({
    "$and": [
        {
            "geometry": {
                "$nearSphere": {
                    "$geometry": {
                        "type": "Point",
                        "coordinates": [18.268118, 49.829706]
                    },
                    "$maxDistance": 1000  # distance in meters
                }
            }
        },
        { "properties.PRICE_2020": { "$exists": True, "$ne": "" } },
        { "properties.PRICE_2020": { "$ne": "neoceněno" } },
        {
            "$expr": {
                "$and": [
                    { "$gte": [{ "$toInt": "$properties.PRICE_2020" }, 800] },
                    { "$lte": [{ "$toInt": "$properties.PRICE_2020" }, 900] }
                ]
            }
        }
    ]
})

print("Territories in a 1 km radius from the location (49.829706, 18.268118) with price between 800-900 in 2020:")
for territory in territories:
    print(f"  _id: {territory['_id']}, properties: {territory['properties']}")