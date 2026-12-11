from seleniumbase import BaseCase
BaseCase.main(__name__, __file__)


class RecorderTest(BaseCase):
    def test_recording(self):
        self.goto("https://www.alphatest.it/simulazioni?srsltid=AY6E963SacVWpwjS5Ej97EnPlEPDaSR8ccN0LuDhVKrJVmUPHmmg-gHM")
        self.click("button#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll")
        self.type('input[name="name"]', "antonio")
        self.type('input[name="lastname"]', "russo")
        self.type('input[name="email"]', "email@test.it")
        self.type('input[name="phone"]', "326465454854")
        self.click('label[for=":Rjad1j9t6:-0"] span')
        self.check_if_unchecked('input[name="is_anonymous"]')
        self.js_click('label[for=":Rpad1j9t6:-0"] span i svg')
        self.click('button[aria-label="Invia la richiesta"]')
