import logging

def setup_logging():
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    
    fh = logging.FileHandler("bot_activity.log")
    fh.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    
   
    ch = logging.StreamHandler()
    ch.setLevel(logging.ERROR) 

    logger.addHandler(fh)
    logger.addHandler(ch)