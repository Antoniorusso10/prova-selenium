from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)


class RecorderTest(BaseCase):
    def test_recording(self):
        self.goto("https://antoniorusso10.github.io/prova-selenium/")
        self.click("button#login-button")
