import os
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.environ.get("MYENE_DATABASE", os.path.join(BASE_DIR, "instance", "myene_ia.sqlite3"))
SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-secret-key")
