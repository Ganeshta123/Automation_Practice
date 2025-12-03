from PytestE2E_project.utilites.ScreenShot import take_screenshot
from PytestE2E_project.utilites.report_helper import attach_to_report


class BasePage:
    def __init__(self, driver, extras):
        self.driver = driver
        self.extras = extras

    def capture(self, name):
        img = take_screenshot(self.driver, name)
        attach_to_report(self.extras, img)
