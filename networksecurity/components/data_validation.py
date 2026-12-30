import os , sys 
from scipy.stats import ks_2samp
from ..constant import training_pipeline
from tools.logger import logging 
from tools.exception import CustomException
from tools.utils import read_yaml_file
from ..entity.artifacts_config import DataValidationArtifacts

class DataValidation:
    def __init__(self,dataingestionartifacts:DataValidationArtifacts,datavalidationconfig:DataValidationArtifacts):
        try:
            self.dataingestionartifacts=dataingestionartifacts
            self.datavalidationconfig=datavalidationconfig
            self._schema_config=read_yaml_file(training_pipeline.SCHEMA_FILE_NAME)
        except Exception as e:
            raise CustomException(e,sys)

    