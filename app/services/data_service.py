import pandas as pd
from app.utils.config import DATA_PATH

class DataService:
    def __init__(self):
        self.df = pd.read_csv(str(DATA_PATH))

    def get_data(self):
        return self.df