import os
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL","")

def getEnv(envName:str,nullEnv:str=""):
    return os.getenv(envName, nullEnv)


