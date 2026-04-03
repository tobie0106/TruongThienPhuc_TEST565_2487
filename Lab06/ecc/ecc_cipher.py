import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ecc_ui import Ui_MainWindow

class ECCApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btnGenKey.clicked.connect(self.generate_key)
        self.ui.btnEncrypt.clicked.connect(self.encrypt)
        self.ui.btnDecrypt.clicked.connect(self.decrypt)
        self.ui.btnClear.clicked.connect(self.clear_text)

    def generate_key(self):
        self.ui.txtPublicKey.setText("PublicKey123")
        self.ui.txtPrivateKey.setText("PrivateKey456")

    def encrypt(self):
        plain = self.ui.txtPlain.toPlainText()
        self.ui.txtCipher.setPlainText("Encrypted: " + plain)

    def decrypt(self):
        cipher = self.ui.txtCipher.toPlainText()
        self.ui.txtPlain.setPlainText("Decrypted: " + cipher)

    def clear_text(self):
        self.ui.txtPlain.clear()
        self.ui.txtCipher.clear()
        self.ui.txtPublicKey.clear()
        self.ui.txtPrivateKey.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ECCApp()
    window.show()
    sys.exit(app.exec_())