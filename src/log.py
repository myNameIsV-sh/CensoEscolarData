import logging
from logging.handlers import RotatingFileHandler
from logging import StreamHandler

logger = logging.getLogger(__name__)

logger.setLevel(logging.INFO)

# Definindo o formato do log
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

streamHandler = StreamHandler()
streamHandler.setFormatter(formatter)
logger.addHandler(streamHandler)

# Define o nome do arquivo de saída e quantas versões do log serão salvas
fileHandler = RotatingFileHandler('app.log', maxBytes=10000, backupCount=3)
fileHandler.setFormatter(formatter)
logger.addHandler(fileHandler)