from core.workflow import run_workflow
from core.logger import logger

def main():
    logger.info("====================================")
    logger.info("   AUTO AIRDROP TOOL STARTING       ")
    logger.info("====================================")
    run_workflow()

if __name__ == "__main__":
    main()
