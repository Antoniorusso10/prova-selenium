from seleniumbase import BaseCase

URL = "https://antoniorusso10.github.io/prova-selenium/"


class TestLogin(BaseCase):

    def test_login_corretto(self):
        self.open(URL)
        self.type("#username", "admin")
        self.type("#password", "1234")
        self.click("#login-button")
        self.assert_text("Benvenuto admin", "#messaggio")

    def test_login_errato(self):
        self.open(URL)
        self.type("#username", "admin")
        self.type("#password", "sbagliata")
        self.click("#login-button")
        self.assert_text("Credenziali errate", "#messaggio")