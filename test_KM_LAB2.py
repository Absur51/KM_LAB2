import unittest
import KM_LAB2

class TestDateSearching(unittest.TestCase):

    def test_correct_date(self):
        result = KM_LAB2.find_dates("Сегодня 15.03.2025")
        self.assertEqual(result, ["15.03.2025"])

    def test_multiple_dates(self):
        text = "15.03.2025 и 20.12.2026"
        result = KM_LAB2.find_dates(text)
        self.assertEqual(result, ["15.03.2025", "20.12.2026"])

    def test_no_dates(self):
        result = KM_LAB2.find_dates("Сегодня хорошая погода")
        self.assertEqual(result, [])

    def test_negative_dates(self):
        result = KM_LAB2.find_dates("-25.07.1872")
        self.assertEqual(result, ["25.07.1872"])
        
    def test_wrong_day(self):
        result = KM_LAB2.find_dates("32.03.2025")
        self.assertEqual(result, [])

    def test_wrong_month(self):
        result = KM_LAB2.find_dates("15.13.2003")
        self.assertEqual(result, [])

    def test_wrong_format(self):
        result = KM_LAB2.find_dates("15/03/1995")
        self.assertEqual(result, [])

    def test_fake_date(self):
        result = KM_LAB2.find_dates("31.11.2026")
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()
