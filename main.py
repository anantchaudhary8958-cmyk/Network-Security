import sys 
import os 

from networksecurity.entity.config_entity import DataIngestionConfig, TrainingPipelineConfig
from tools.exception import CustomException
from tools.logger import logging
from networksecurity.components.data_ingestion import DataIngestion

if __name__ == "__main__":
    try:
        training_pipeline_config = TrainingPipelineConfig()
        data_ingestion_config = DataIngestionConfig(training_pipeline_config=training_pipeline_config)
        data_ingestion = DataIngestion(data_ingestion_config=data_ingestion_config)
        logging.info("initiating Data")
        data_ingestion_artifacts = data_ingestion.initiate_data_ingestion()
        print(data_ingestion_artifacts)
    except Exception as e:
        raise CustomException(e,sys)