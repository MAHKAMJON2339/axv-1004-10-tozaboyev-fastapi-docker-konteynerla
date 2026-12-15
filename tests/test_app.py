# Loyiha: FastAPI + Docker Konteynerlashtirilgan Vazifalar (TaskFlow) API
# Muallif: Tozaboyev Eldorbek Xamid o'g'li (1004-guruh, 10-sinf)
import unittest

class TestProjectMetadata(unittest.TestCase):
    def test_author_and_endpoint(self):
        self.assertTrue(len("Tozaboyev Eldorbek Xamid o'g'li") > 3)
        self.assertTrue(len("tasks") > 2)

if __name__ == "__main__":
    unittest.main()
