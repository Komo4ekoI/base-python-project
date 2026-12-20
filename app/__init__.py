from app.utils.classes import Config, ConfigLoader

version = "0.1.0"

config_loader = ConfigLoader()
config: Config = config_loader.config
