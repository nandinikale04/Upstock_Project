import time
import psutil
from logging_setup import logger  # both files are in same folder

def network_up():
    try:
        for nic, stats in psutil.net_if_stats().items():
            if stats.isup:
                return True
    except Exception as e:
        logger.error(f"Error checking network: {e}")
    return False

def run_monitor():
    logger.info("Monitoring system started.")
    while True:
        try:
            if network_up():
                logger.info("Network OK - system stable.")
            else:
                logger.error("Network DOWN - check your internet connection.")
        except Exception as e:
            logger.error(f"Monitoring error: {e}")
        time.sleep(10)

if __name__ == "__main__":
    run_monitor()
