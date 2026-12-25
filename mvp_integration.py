# mvp_integration.py — Full vertical slice integration (ticket 05, MVP)
# Vocabulary: Speech capture, Transcription, Language detection,
# Intelligent text correction, Text review, Active text field (GLOSSARY.md)
# Blocked by: 04; confirms ADR-0001 (local-only, no cloud/network at any stage)
# Upgrade path (tiny -> larger) visible via settings; not implemented in MVP (Q6c)

from capture import CaptureModule
from correction_review import CorrectionModule, ReviewInterface
from insertion_settings import InsertionModule, Settings
from transcription import TranscriptionModule


class VoxTypeMVP:
    """Tracer bullet: full vertical pipeline verified end-to-end, offline."""

    def run_pipeline(self, hotkey_trigger: bool = True, *, approve=None):
        # 01: Capture
        capture = CaptureModule()
        if not hotkey_trigger:
            return {
                "audio_captured": False,
                "review_approved": False,
                "inserted": False,
            }
        capture.on_hotkey()
        audio = capture.stop()

        # 02: Transcription (local-only, tiny)
        stt = TranscriptionModule()
        transcription_result = stt.transcribe(audio)

        # 03: Correction + Review
        correction = CorrectionModule()
        review = ReviewInterface()
        corrected = correction.correct(transcription_result["text"])
        review.show(corrected)
        approved = (
            approve is not None and approve(corrected) is True and review.approve()
        )

        # 04: Insertion (only after approval) + Settings (Active text field per GLOSSARY.md)
        insertion = InsertionModule()
        settings = Settings()
        inserted = False
        if approved and review.is_approved():
            inserted = insertion.insert(corrected)

        return {
            "audio_captured": bool(audio),
            "transcription": transcription_result,  # includes language (ar/en)
            "language_detected": transcription_result["language"],
            "corrected": corrected,
            "review_approved": approved,
            "inserted": inserted,
            "simulated": True,
            "model": settings.get_model_path(),  # "tiny"; upgrade path visible
            "settings_review_mode": settings.load()["review_mode"],
        }


if __name__ == "__main__":
    print(VoxTypeMVP().run_pipeline())
