import os 
import sys 
import numpy as np 
import pandas as pd 

#for usecaase :
TARGET_COLUMN = "Result"
PIPELINE_NAME = "NetworkSecurity"
ARTIFACT_DIR = "Artifcats"
FILE_NAME = "phisingData.csv"
TEST_FILE_NAME = "test.csv"
TRAIN_FILE_NAME = "train.csv"


#for Database
DATA_INGESTION_COLLECTION_NAME :str = "NetworkData"
DATA_INGESTION_DATABASE_NAME :str = "MLOPS"
DATA_INGESTION_DIR_NAME :str = "data_ingestion"
DATA_INGESTION_FEATURE_STORE_DIR :str = "feature_store"
DATA_INGESTION_INGESTED_DIR :str = "ingested"
DATA_INGESTION_TRAIN_TEST_SPLIT_RATIO :float = 0.2