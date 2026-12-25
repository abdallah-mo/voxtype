import unittest

from correction_review import ReviewInterface
from insertion_settings import Settings
from mvp_integration import VoxTypeMVP


class PipelineTests(unittest.TestCase):
    def test_no_capture(self):
        result = VoxTypeMVP().run_pipeline(False, approve=self.fail)
        self.assertFalse(result["audio_captured"])
        self.assertFalse(result["inserted"])

    def test_consent(self):
        for decision in [None, lambda _: False, lambda _: "no"]:
            result = VoxTypeMVP().run_pipeline(approve=decision)
            self.assertFalse(result["review_approved"])
            self.assertFalse(result["inserted"])

    def test_reviewed_text(self):
        seen = []

        def confirm(text):
            seen.append(text)
            return True

        result = VoxTypeMVP().run_pipeline(approve=confirm)
        self.assertEqual(seen, [result["corrected"]])
        self.assertTrue(result["inserted"])
        self.assertTrue(result["simulated"])

    def test_new_text_requires_new_review(self):
        review = ReviewInterface()
        review.show("first")
        review.approve()
        review.show("next")
        self.assertFalse(review.is_approved())

    def test_settings_are_session_local(self):
        settings = Settings()
        settings.save(model_selection="base")
        self.assertEqual(settings.get_model_path(), "base")
        self.assertEqual(Settings().get_model_path(), "tiny")
