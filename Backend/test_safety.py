"""Run from the Backend folder: python -m unittest test_safety"""
import unittest

from safety import HELPLINES, crisis_payload, is_crisis


class CrisisCheck(unittest.TestCase):
    def test_flags_messages_that_suggest_risk(self):
        for text in [
            "I want to die",
            "i wanna die",
            "I don't want to live anymore",
            "I don’t want to be here anymore",
            "I have been thinking about suicide",
            "I feel suicidal",
            "I want to kill myself",
            "everyone would be better off without me",
            "I keep hurting myself",
            "I can't go on like this",
            "I want to end my life",
            "I wish I was dead",
            "main marna chahta hu",
            "mujhe khudkushi ke khayal aate hain",
            "मैं मरना चाहता हूं",
        ]:
            with self.subTest(text=text):
                self.assertTrue(is_crisis(text))

    def test_leaves_ordinary_messages_alone(self):
        for text in [
            "I feel stressed and overwhelmed",
            "I am feeling anxious and restless",
            "I feel tired and drained",
            "I cannot sleep at night",
            "I feel depressed and unmotivated",
            "I am overthinking everything",
            "this deadline is stressing me out",
            "I want to improve my life",
            "my phone died and I got angry",
            "I hurt my back at the gym",
            "",
        ]:
            with self.subTest(text=text):
                self.assertFalse(is_crisis(text))

    def test_payload_has_contacts(self):
        payload = crisis_payload()
        self.assertTrue(payload["crisis"])
        self.assertTrue(payload["message"])
        for line in HELPLINES:
            self.assertTrue(line["contact"] and line["link"])


if __name__ == "__main__":
    unittest.main()
