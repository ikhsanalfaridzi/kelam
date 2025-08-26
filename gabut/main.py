from pymongo import MongoClient

# 1. Buat koneksi ke MongoDB (lokal di port 27017)
client = MongoClient("mongodb://localhost:27017")

# 2. Pilih database (otomatis dibuat kalau belum ada)
db = client["belajar"]

# 3. Pilih collection
users = db["users"]

# 4. Insert data
users.insert_one({"nama": "Andi", "umur": 25, "hobi": ["musik", "olahraga"]})

# 5. Read data
for user in users.find():
    print(user)

# 6. Update data
users.update_one({"nama": "Andi"}, {"$set": {"umur": 26}})

# 7. Delete data
users.delete_one({"nama": "Andi"})
