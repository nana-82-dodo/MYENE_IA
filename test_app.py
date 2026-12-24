import tempfile
import unittest
from pathlib import Path
from app import create_app

class MyeneAppTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        db_path = str(Path(self.tmp.name) / "test.sqlite3")
        self.app = create_app({"TESTING": True, "DATABASE": db_path, "SECRET_KEY": "test"})
        self.client = self.app.test_client()
        self.client.get("/")
    def tearDown(self):
        self.tmp.cleanup()
    def test_home_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("MYÈNÈ IA".encode(), response.data)
    def test_cannot_add_word_without_approved_source(self):
        response = self.client.post("/dictionary/add", data={
            "french": "bonjour", "galwa": "terme à vérifier", "source_id": "999"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Aucune source".encode(), response.data)
    def test_source_and_pending_expression_workflow(self):
        self.client.post("/sources/add", data={
            "title": "Source de test", "source_type": "written",
            "consent": "granted", "reference": "Référence de test"
        }, follow_redirects=True)
        response = self.client.post("/expressions/add", data={
            "french": "Expression française", "galwa": "proposition à vérifier",
            "source_id": "1"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        review = self.client.get("/expressions/review")
        self.assertIn("Expression française".encode(), review.data)
        response = self.client.post("/expressions/1/review", data={
            "decision": "published", "comment": "Validé par test"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        public = self.client.get("/expressions/")
        self.assertIn("Expression française".encode(), public.data)

if __name__ == "__main__":
    unittest.main()
