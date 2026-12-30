
# Import essential libraries
import sys
import pymongo
import pandas
import numpy as np
import os

from sklearn.model_selection import train_test_split
from dotenv import load_dotenv

load_dotenv()
mongo_url = os.getenv("uri")

# Importing essential classes
from networksecurity.entity.config_entity import DataIngestionConfig
from tools.exception import CustomException
from tools.logger import logging
from networksecurity.entity.artifacts_config import DataIngestionArtifacts


# Initiating the class for data ingestion
class DataIngestion:

    def __init__(self, data_ingestion_config: DataIngestionConfig):
        try:
            self.data_ingestion_config = data_ingestion_config
            logging.info(f"{'>>'*20} Data Ingestion {'<<'*20}")

        except Exception as e:
            raise CustomException(e, sys)

    def export_collection_as_dataframe(
        self,
        collection_name: str,
        database_name: str
    ) -> pandas.DataFrame:

        try:
            logging.info(
                f"Exporting collection {collection_name} "
                f"from database {database_name} as dataframe"
            )

            # Creating MongoDB client
            mongo_client = pymongo.MongoClient(mongo_url)

            # Getting database
            db = mongo_client[database_name]

            # Getting collection
            collection = db[collection_name]

            # Getting data from collection
            data = collection.find()

            # Converting data into dataframe
            df = pandas.DataFrame(list(data))

            logging.info(f"Dataframe shape: {df.shape}")

            if "_id" in df.columns:
                logging.info("Dropping column _id")
                df = df.drop(columns=["_id"])

            return df

        except Exception as e:
            raise CustomException(e, sys)

    def export_data_into_feature_store(
        self,
        df: pandas.DataFrame
    ) -> str:

        try:
            logging.info("Exporting data into feature store")

            feature_store_file_path = (
                self.data_ingestion_config.feature_store_file_path
            )

            dir_path = os.path.dirname(feature_store_file_path)
            os.makedirs(dir_path, exist_ok=True)

            df.to_csv(feature_store_file_path, index=False)

            logging.info(
                f"Data exported to feature store: {feature_store_file_path}"
            )

            return feature_store_file_path

        except Exception as e:
            raise CustomException(e, sys)

    def sourcedata_into_train_test_split(
        self,
        df: pandas.DataFrame
    ) -> tuple:

        try:
            logging.info("Splitting data into train and test")

            train_data, test_data = train_test_split(
                df,
                test_size=self.data_ingestion_config.train_test_split_ratio,
                random_state=42
            )

            logging.info("Data split into train and test")

            dir_path = os.path.dirname(
                self.data_ingestion_config.training_file_path
            )

            os.makedirs(dir_path, exist_ok=True)

            logging.info(
                f"Exporting train data to "
                f"{self.data_ingestion_config.training_file_path}"
            )

            train_data.to_csv(
                self.data_ingestion_config.training_file_path,
                index=False
            )

            logging.info(
                f"Exporting test data to "
                f"{self.data_ingestion_config.testing_file_path}"
            )

            test_data.to_csv(
                self.data_ingestion_config.testing_file_path,
                index=False
            )

            return train_data, test_data

        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_ingestion(self):

        try:
            logging.info("Initiating data ingestion")

            df = self.export_collection_as_dataframe(
                collection_name=self.data_ingestion_config.collection_name,
                database_name=self.data_ingestion_config.database_name
            )

            # Exporting data into feature store
            # Important: Do not overwrite df with the file path
            self.export_data_into_feature_store(df)

            # Splitting original dataframe into train and test
            train_data, test_data = self.sourcedata_into_train_test_split(df)

            logging.info("Data ingestion completed")

            data_ingestion_artifacts = DataIngestionArtifacts(
                feature_store_file_path=self.data_ingestion_config.feature_store_file_path,
                training_file_path=self.data_ingestion_config.training_file_path,
                testing_file_path=self.data_ingestion_config.testing_file_path
            )

            return data_ingestion_artifacts

        except Exception as e:
            raise CustomException(e, sys)
