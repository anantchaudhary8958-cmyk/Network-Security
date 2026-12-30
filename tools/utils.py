import yaml 
import os , sys 
import pickle 
from .logger import logging
from .exception import CustomException

def read_yaml_file(file_path:str)->dict:
    try:
        with open(file_path,"rb") as yaml_file:
            return yaml.safe_load(yaml_file)
        
        logging.info(f"yaml file:{file_path} loaded successfully")
    except Exception as e:
        raise CustomException(e,sys) from e
    