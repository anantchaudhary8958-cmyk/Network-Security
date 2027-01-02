import sys 
import os 

from networksecurity.entity.artifacts_config import DataIngestionArtifacts, DataValidationArtifacts 
from networksecurity.entity.artifacts_config import DataTransformationArtifacts
from networksecurity.entity.config_entity import DataIngestionConfig, TrainingPipelineConfig , DataValidationConfig , DataTransformtaionConfig
from tools.exception import CustomException
from tools.logger import logging
from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_validation import DataValidation
from networksecurity.components.data_transformation import DataTransformation
if __name__ == "__main__":
    try:
        training_pipeline_config = TrainingPipelineConfig()
        data_ingestion_config = DataIngestionConfig(training_pipeline_config=training_pipeline_config)
        data_ingestion = DataIngestion(data_ingestion_config=data_ingestion_config)
        logging.info("initiating Data")
        data_ingestion_artifacts = data_ingestion.initiate_data_ingestion()
        data_validation_config = DataValidationConfig(training_pipeline_config=training_pipeline_config)
        data_validation= DataValidation(data_ingestion_config,data_validation_config)
        logging.info("validating Data")
        data_validation_artifacts = data_validation.initiate_data_validation()
        
        data_transformation_config = DataTransformtaionConfig(training_pipeline_config=training_pipeline_config)
        data_transformation = DataTransformation(data_transformation_config=data_transformation_config,data_validation_artifacts=data_validation_artifacts)
        logging.info("transfromingData")
        data_transformation_artifacts = data_transformation.initiate_data_transformation()
        print(data_transformation_artifacts)
    except Exception as e:
        raise CustomException(e,sys)