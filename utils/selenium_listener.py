import logging
from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

class SeleniumEventListener(AbstractEventListener):
    logger = logging.getLogger(__name__)

    def before_find(self, by, value, driver) -> None:
        self.logger.debug("Webdriver find: by=%s, value=%s", by, value)
        super().before_find(by, value, driver)

    def before_click(self, element, driver) -> None:
        self.logger.debug("Webdriver click")
        super().before_click(element, driver)

    def before_change_value_of(self, element, driver) -> None:
        self.logger.debug("Webdriver change_value")
        super().before_change_value_of(element, driver)

    def on_exception(self, exception, driver) -> None:
        self.logger.debug("Webdriver exception")
        super().on_exception(exception, driver)
