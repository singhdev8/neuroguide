"""Run from the Backend folder: python -m unittest"""
import sys
import unittest
from unittest.mock import MagicMock, patch

# These need a database and a large model, neither of which is used here.
with patch.dict(sys.modules, {"kg_engine": MagicMock(), "models": MagicMock()}):
    import fallback

REPLY = """SYMPTOM: grief
I am sorry for your loss.
1. **Memory Journaling**: write down a memory.
2. BoxBreathing: breathe in for four seconds.
3. Child's Pose: rest on your knees."""


class Fallback(unittest.TestCase):
    def test_parses_symptom_and_techniques(self):
        symptom, text = fallback.parse_reply(REPLY)
        self.assertEqual(symptom, "Grief")
        self.assertNotIn("SYMPTOM", text)
        self.assertEqual(fallback.technique_names(text),
                         ["Memory Journaling", "Box Breathing", "Child's Pose"])

    def test_accepts_bold_labels_and_dashes(self):
        symptom, text = fallback.parse_reply("**SYMPTOM:** Panic\n1. **Self-Compassion** – be kind.")
        self.assertEqual(symptom, "Panic")
        self.assertEqual(fallback.technique_names(text), ["Self-compassion"])

    def test_empty_reply_is_an_error(self):
        response = MagicMock()
        response.json.return_value = {"choices": [{"message": {"content": ""}}]}
        with patch.object(fallback.httpx, "post", return_value=response):
            with self.assertRaises(ValueError):
                fallback.ask_model("I feel odd")

    def test_saves_new_techniques(self):
        with patch.object(fallback, "ask_model", return_value=REPLY), \
             patch.object(fallback, "save_techniques") as save, \
             patch.object(fallback, "add_alias") as alias:
            fallback.answer("I miss my grandmother")
        save.assert_called_once()
        alias.assert_called_once_with("Grief", "I miss my grandmother")

    def test_crisis_reply_shows_contacts_and_saves_nothing(self):
        with patch.object(fallback, "ask_model", return_value="SYMPTOM: Crisis"), \
             patch.object(fallback, "save_techniques") as save:
            result = fallback.answer("a message the phrase check missed")
        self.assertTrue(result["crisis"])
        save.assert_not_called()

    def test_off_topic_words(self):
        self.assertTrue(fallback.OFF_TOPIC.search("suggest a movie"))
        for text in ["what is wrong with me", "suggest something for panic", "I can't show my feelings"]:
            self.assertFalse(fallback.OFF_TOPIC.search(text), text)


if __name__ == "__main__":
    unittest.main()
