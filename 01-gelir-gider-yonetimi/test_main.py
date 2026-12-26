import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class HarcamaTest(unittest.TestCase):
    def test_demo_anahtar_istemez(self):
        with patch.object(main, "api_istemcisi", side_effect=AssertionError), \
                patch("sys.argv", ["main.py", "--demo"]), redirect_stdout(io.StringIO()) as cikti:
            main.main()
        self.assertIn("API kullanılmadı", cikti.getvalue())
        self.assertIn("613.49 TL", cikti.getvalue())

    def test_ornek_sonuclar(self):
        satirlar = main.ornek_sonuclar()
        self.assertEqual(len(satirlar), 5)
        self.assertEqual(satirlar[0]["tarih"], "2024-01-15")
        self.assertEqual(main.kategori_ozeti(satirlar), {
            "market": 156.5, "ulasim": 45, "eglence": 99.99, "saglik": 234, "restoran": 78
        })

    def test_varsayilan_yol_istemciyi_kullanir(self):
        with patch.object(main, "api_istemcisi") as istemci:
            yanit = istemci.return_value.messages.create.return_value
            yanit.content = [unittest.mock.Mock(text='{"kategori":"diger"}')]
            self.assertEqual(main.harcama_analiz_et("örnek"), {"kategori": "diger"})
            istemci.return_value.messages.create.assert_called_once()
