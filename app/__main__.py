from app import log, version
from app.utils.custom_logger import CustomLogger

log.setup()


async def main():
    logger = CustomLogger("Main")
    logger.info("Hello from the main function! Version: " + version)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
