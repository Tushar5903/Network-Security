import os
import sys
import json
from dotenv import load_dotenv
import certifi
import pandas as pd
import pymongo
import numpy as np
from networksecurity.logging.logger import logging
from networksecurity.exception.exception import NetworkSecurityException
load_dotenv()

MongoDB_URL = os.getenv("URL")
ca = certifi.where()

class NetworkDataExtract():
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e, sys)

    def csv_to_json_convertor(self,file_path):
        try:
            data = pd.read_csv(file_path)
            data = data.reset_index(drop=True)
            records=list(json.loads(data.T.to_json()).values())
            return records
        except Exception as e:
            raise NetworkSecurityException(e, sys)

    def insert_data_to_mongodb(self,records,database,collection):
        try:
            self.database = database
            self.collection = collection
            self.records = records
            self.mongo_client = pymongo.MongoClient(MongoDB_URL)
            self.database = self.mongo_client[self.database]

            self.collection = self.database[self.collection]
            self.collection.insert_many(self.records)
            return (len(self.records))
        except Exception as e:
            raise NetworkSecurityException(e, sys)


if __name__ == "__main__":
    FILE_PATH = "Network_Data/phisingData.csv"
    DATABASE="NetworkSecurity"
    COLLECTION="NetworkData"
    networkobj=NetworkDataExtract()
    networkobj.csv_to_json_convertor(file_path=FILE_PATH)
    records=networkobj.csv_to_json_convertor(file_path=FILE_PATH)
    no_of_records=networkobj.insert_data_to_mongodb(records,DATABASE,COLLECTION)