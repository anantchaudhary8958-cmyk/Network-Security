import os , sys 
import pandas as pd
import numpy as np 
from scipy.stats import ks_2samp
from ..constant import training_pipeline
from tools.logger import logging 
from tools.exception import CustomException
from tools.utils import read_yaml_file , write_yaml_file
from ..entity.artifacts_config import DataValidationArtifacts , DataIngestionArtifacts
from ..entity.config_entity import DataValidationConfig 

class DataValidation:
    def __init__(self,dataingestionartifacts:DataIngestionArtifacts,datavalidationconfig:DataValidationConfig):
        try:
            self.dataingestionartifacts=dataingestionartifacts
            self.datavalidationconfig=datavalidationconfig
            self._schema_config=read_yaml_file(training_pipeline.SCHEMA_FILE_NAME)
        except Exception as e:
            raise CustomException(e,sys)

    @staticmethod
    def read_data(self,file_path:str)->pd.DataFrame:
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise CustomException(e,sys)

    def validate_number_of_columns(self,dataframe:pd.DataFrame)->bool:
        try:
            number_of_columns = self._schema_config["columns"]
            logging.info(f"required number of columns: {len(number_of_columns)}")
            logging.info(f"dataframe has columns:{len(dataframe.columns)}")
            res = len(dataframe.columns) == len(number_of_columns)
            logging.info(f"result of  column funcion is {res}")
            return res 
        except Exception as e:
            raise CustomException(e,sys)
    def validate_number_of_numeric_columns(self,dataframe:pd.DataFrame)->bool:
        try:
            number_of_numerical_columns = self._schema_config["numerical_columns"]
            logging.info(f"required number of numerical columns: {len(number_of_numerical_columns)}")
            logging.info(f"dataframe has numerical columns:{len(dataframe.select_dtypes(include=[np.number]).columns)}")
            res =  len(dataframe.select_dtypes(exclude="object").columns) == len(number_of_numerical_columns)
            logging.info(f"result of nmeric colum funcion is {res}")
            return res 
        except Exception as e:
            raise CustomException(e,sys)
    def check_drift_report(self,base_df,current_df,threshold=0.05)->bool:
        try:
            status = True 
            report = {}
            for column in base_df.columns:
                d1 = base_df[column]
                d2 = current_df[column]
                p_value = ks_2samp(d1,d2).pvalue
                if threshold <= p_value:
                    is_found = False
                else:
                    is_found = True
                    status = False
                report.update({column :{
                    "p_value":float(p_value),
                    "drift_status":is_found 

                    
                }})
            drift_report_path = self.datavalidationconfig.drift_report_file_path
            dir_path = os.path.dirname(drift_report_path)
            os.makedirs(dir_path,exist_ok= True)
            write_yaml_file(drift_report_path,report)
            return status
        except Exception as e :
            raise CustomException(e,sys)
    def initiate_data_validation(self)->DataValidationArtifacts:
        try:
            logging.info(f"initiating data validation")
            train_df = DataValidation.read_data(self,self.dataingestionartifacts.training_file_path)
            test_df = DataValidation.read_data(self,self.dataingestionartifacts.testing_file_path)
            logging.info(f"validating number of columns in train and test data")
            status_train_col = self.validate_number_of_columns(train_df)
            status_test_col = self.validate_number_of_columns(test_df)
            logging.info(f"validating number of numerical columns in train and test data")
            status_train_num_col = self.validate_number_of_numeric_columns(train_df)
            status_test_num_col = self.validate_number_of_numeric_columns(test_df)
            if status_train_col and status_test_col and status_train_num_col and status_test_num_col:
                logging.info(f"checking drift report between train and test data")
                drift_status = self.check_drift_report(train_df,test_df)
                logging.info(f"drift status is {drift_status}")
                if drift_status:
                    dir_path = os.path.dirname(self.datavalidationconfig.valid_train_file_path)
                    os.makedirs(dir_path,exist_ok= True)
                    train_df.to_csv(
                        self.datavalidationconfig.valid_train_file_path, index = False, header = True
                    )
                    test_df.to_csv(
                            self.datavalidationconfig.valid_test_file_path, index = False, header = True
                        )
                    logging.info(f"data validation completed successfully")
                    data_validation_artifacts = DataValidationArtifacts(
                        validation_status = True ,
                        valid_train_file_path=self.datavalidationconfig.valid_train_file_path,
                        valid_test_file_path=self.datavalidationconfig.valid_test_file_path,
                        invalid_train_file_path=None,
                        invalid_test_file_path=None,
                        drift_report_file_path=self.datavalidationconfig.drift_report_file_path
                    )
                    return data_validation_artifacts
                else:
                    raise Exception("Data Drift Found between Train and Test Data")
            else:
                raise Exception("Data Validation Failed due to column mismatch or numerical column mismatch")
        except Exception as e:
            raise CustomException(e,sys)