import numpy as np 
import pandas as pd 
import os 
import sys 
from sklearn.impute import KNNImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from tools.utils import save_numpy_array_data,save_object
from tools.exception import CustomException
from tools.logger import logging
from networksecurity.entity.artifacts_config import DataValidationArtifacts,DataTransformationArtifacts
from networksecurity.entity.config_entity import DataTransformtaionConfig
from networksecurity.constant.training_pipeline import TARGET_COLUMN , DATA_TRANSFORMATION_IMPUTER_PARAMS

class DataTransformation():
    def __init__(self,data_transformation_config:DataTransformtaionConfig,data_validation_artifacts:DataValidationArtifacts):
        try:
            self.data_transformation_config : DataTransformtaionConfig = data_transformation_config
            self.data_validation_artifacts : DataValidationArtifacts = data_validation_artifacts
        except Exception as e:
            raise CustomException(e,sys)
    @staticmethod
    def read_data(self,file_path:str)->pd.DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise CustomException(e,sys)
    def get_transformed_object(cls)->Pipeline:
        logging.info("Enter The Work for To initializing Object from Function")
        try:
            Imputer:KNNImputer = KNNImputer(**DATA_TRANSFORMATION_IMPUTER_PARAMS)
            scaler:StandardScaler = StandardScaler()
            logging.info("Making PIpeline...")
            pipeline:Pipeline = Pipeline(steps=[
                ('Imputer',Imputer),
                ('Scaler',scaler)
            ])
            logging.info("Pipeline Creayed Successfully")
            return pipeline
        except Exception as e:
            raise CustomException(e,sys)
    def initiate_data_transformation(self)->DataTransformationArtifacts:
        logging.info(f"{'>>'*20} Data Transformation {'<<'*20}")
        try:
            train_df:pd.DataFrame = DataTransformation.read_data(self,self.data_validation_artifacts.valid_train_file_path)
            test_df:pd.DataFrame = DataTransformation.read_data(self,self.data_validation_artifacts.valid_test_file_path)
            logging.info("Train and Test Data Read Successfully")
            logging.info("Getting Transformed Object")
            transformation_pipeline:Pipeline = self.get_transformed_object()
            target_column:str = TARGET_COLUMN
            input_feature_train_df:pd.DataFrame = train_df.drop(columns=[target_column])
            target_feature_train_df:pd.DataFrame = train_df[target_column]
            input_feature_test_df:pd.DataFrame = test_df.drop(columns=[target_column])
            target_feature_test_df:pd.DataFrame = test_df[target_column]
            logging.info("Applying Transformation on Train and Test Data")
            transformed_input_train_arr = transformation_pipeline.fit_transform(input_feature_train_df)
            transformed_input_test_arr = transformation_pipeline.transform(input_feature_test_df)
            train_arr = np.c_[transformed_input_train_arr,np.array(target_feature_train_df)]
            test_arr = np.c_[transformed_input_test_arr,np.array(target_feature_test_df)]
            save_numpy_array_data(self.data_transformation_config.transformed_train_file_path,train_arr)
            save_numpy_array_data(self.data_transformation_config.transformed_test_file_path,test_arr)
            save_object(self.data_transformation_config.transformed_object_file_path,transformation_pipeline)
            data_transformation_artifact:DataTransformationArtifacts = DataTransformationArtifacts(
                transformed_train_file_path=self.data_transformation_config.transformed_train_file_path,
                transformed_test_file_path=self.data_transformation_config.transformed_test_file_path,
                transformed_object_file_path=self.data_transformation_config.transformed_object_file_path
            )
            logging.info(f"Data Transformation Artifact : {data_transformation_artifact}")
            return data_transformation_artifact
        except Exception as e :
            raise CustomException(e,sys)