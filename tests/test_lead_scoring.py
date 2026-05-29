import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from lead_scoring.batch import score_csv
from lead_scoring.models import Lead
from lead_scoring.scoring import score_lead


class LeadScoringTest(unittest.TestCase):
    def test_validates_required_email_and_company(self):
        with self.assertRaises(ValueError) as error:
            Lead(email="", company="", source="organic", budget=1000, urgency="high", engagement=8)

        self.assertIn("email is required", str(error.exception))

    def test_scores_lead_with_explainable_contributions(self):
        lead = Lead(
            email="ana@example.com",
            company="Acme",
            source="referral",
            budget=12000,
            urgency="high",
            engagement=9,
            company_size=80,
        )

        result = score_lead(lead)

        self.assertGreaterEqual(result.score, 80)
        self.assertEqual(result.priority, "hot")
        self.assertEqual(result.recommended_action, "call_now")
        self.assertIn("referral source", result.explanations)

    def test_recommends_nurture_for_medium_leads(self):
        lead = Lead(
            email="bruno@example.com",
            company="Small Co",
            source="organic",
            budget=2500,
            urgency="medium",
            engagement=4,
            company_size=10,
        )

        result = score_lead(lead)

        self.assertEqual(result.priority, "warm")
        self.assertEqual(result.recommended_action, "nurture")

    def test_scores_batch_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "leads.csv"
            path.write_text(
                "email,company,source,budget,urgency,engagement,company_size\n"
                "ana@example.com,Acme,referral,12000,high,9,80\n",
                encoding="utf-8",
            )

            results = score_csv(path)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].email, "ana@example.com")
        self.assertEqual(results[0].priority, "hot")


if __name__ == "__main__":
    unittest.main()
