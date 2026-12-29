import os
import sys 
import json 
from dotenv import load_dotenv

load_dotenv()
mongo_uri = os.getenv("uri")

import certifi 
ca = certifi.where()

import pymongo
import pandas as pd
import numpy as np
from tools.exception import CustomException
from tools.logger import logging 

class MongoDBOperation:
    def __init__(self):
        try:
            pass
        except Exception as e :
            raise CustomException(e,sys)

    def csv_to_json(self,file_path:str)->list:
        """
        This function will convert csv file to json format
        """
        try:
            data = pd.read_csv(file_path)
            data = data.reset_index(drop=True)
            records = list(json.loads(data.T.to_json()).values())  
            return records     
        except Exception as e:
            raise CustomException(e,sys)
    
    def insert_data(self,records,collections,database):
        try:
            self.records = records
            self.collections = collections
            self.database = database
            self.client = pymongo.MongoClient(mongo_uri)
            self.database = self.client[self.database]
            self.collections = self.database[self.collections]
            self.collections.insert_many(self.records)
        except Exception as e :
            raise CustomException(e,sys)

if __name__ == "__main__":
    try:
        mongo = MongoDBOperation()
        records = mongo.csv_to_json(file_path = "network-data/phisingData.csv")
        mongo.insert_data(records=records,collections="NetworkData",database="MLOPS")
        logging.info("Data inserted successfully")
    except Exception as e:
        raise CustomException(e,sys)





