from src.genome_project.utils.constants import LOGGER_FILE_PATH
from datetime import datetime
from src.genome_project.utils.constants import (
    INFO,
    ERROR,
    WARNING,
    DEBUG
)
import os
class SingletonLogger:
    _instance=None
    
    def __new__(cls,filename=LOGGER_FILE_PATH):
        if cls._instance is None:
            cls._instance=super(SingletonLogger,cls).__new__(cls)
            cls._instance.filename=filename
        return cls._instance
    
    def _add_log(self,level,message):
        os.makedirs(os.path.dirname(self.filename),exist_ok=True)

        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.filename,"a") as f:
            f.write(f"{timestamp} [{level}]-{message}\n")
    
    def info(self,message):
        self._add_log(INFO,message)
    
    def debug(self,message):
        self._add_log(DEBUG,message)
    
    def error(self,message):
        self._add_log(ERROR,message)
    
    def warning(self,message):
        self._add_log(WARNING,message)