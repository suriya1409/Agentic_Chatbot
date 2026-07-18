from configparser import ConfigParser
from pathlib import Path


class Config:
    def __init__(self, config_file=None):
        self.config = ConfigParser()
        if config_file is None:
            config_file = Path(__file__).with_name("uiconfigfile.ini")
        self.config.read(config_file)

    def _get_value(self, key, default=""):
        return self.config["DEFAULT"].get(key, default)

    def get_llm_options(self):
        value = self._get_value("LLM_OPTIONS")
        return [item.strip() for item in value.split(",") if item.strip()] if value else []

    def get_usecase_options(self):
        value = self._get_value("USECASE_OPTIONS")
        return [item.strip() for item in value.split(",") if item.strip()] if value else []

    def get_groq_model_options(self):
        value = self._get_value("GROQ_MODEL_OPTIONS")
        return [item.strip() for item in value.split(",") if item.strip()] if value else []

    def get_page_title(self):
        return self._get_value("PAGE_TITLE", "Agentic AI Chatbot")
    
