import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from playfair_ui import Ui_MainWindow


class PlayfairApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Connect button
        self.ui.btnEncrypt.clicked.connect(self.encrypt)
        self.ui.btnDecrypt.clicked.connect(self.decrypt)
        self.ui.btnClear.clicked.connect(self.clear_text)

    # ===== Playfair Logic =====
    def generate_matrix(self, key):
        key = key.upper().replace("J", "I")
        matrix = []
        used = set()

        for char in key:
            if char.isalpha() and char not in used:
                matrix.append(char)
                used.add(char)

        for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
            if char not in used:
                matrix.append(char)

        return [matrix[i:i+5] for i in range(0, 25, 5)]

    def find_position(self, matrix, char):
        for i in range(5):
            for j in range(5):
                if matrix[i][j] == char:
                    return i, j

    def process_text(self, text):
        text = text.upper().replace("J", "I").replace(" ", "")
        i = 0
        pairs = []

        while i < len(text):
            a = text[i]
            b = ''
            if i + 1 < len(text):
                b = text[i+1]
                if a == b:
                    b = 'X'
                    i += 1
                else:
                    i += 2
            else:
                b = 'X'
                i += 1
            pairs.append((a, b))
        return pairs

    def encrypt(self):
        key = self.ui.txtKey.text()
        text = self.ui.txtPlain.toPlainText()

        matrix = self.generate_matrix(key)
        pairs = self.process_text(text)

        result = ""

        for a, b in pairs:
            r1, c1 = self.find_position(matrix, a)
            r2, c2 = self.find_position(matrix, b)

            if r1 == r2:
                result += matrix[r1][(c1+1)%5]
                result += matrix[r2][(c2+1)%5]
            elif c1 == c2:
                result += matrix[(r1+1)%5][c1]
                result += matrix[(r2+1)%5][c2]
            else:
                result += matrix[r1][c2]
                result += matrix[r2][c1]

        self.ui.txtCipher.setPlainText(result)

    def decrypt(self):
        key = self.ui.txtKey.text()
        text = self.ui.txtCipher.toPlainText()

        matrix = self.generate_matrix(key)
        pairs = self.process_text(text)

        result = ""

        for a, b in pairs:
            r1, c1 = self.find_position(matrix, a)
            r2, c2 = self.find_position(matrix, b)

            if r1 == r2:
                result += matrix[r1][(c1-1)%5]
                result += matrix[r2][(c2-1)%5]
            elif c1 == c2:
                result += matrix[(r1-1)%5][c1]
                result += matrix[(r2-1)%5][c2]
            else:
                result += matrix[r1][c2]
                result += matrix[r2][c1]

        self.ui.txtPlain.setPlainText(result)

    def clear_text(self):
        self.ui.txtPlain.clear()
        self.ui.txtCipher.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlayfairApp()
    window.show()
    sys.exit(app.exec_())