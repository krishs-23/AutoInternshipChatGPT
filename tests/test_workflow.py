import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'internship-application' / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import fetch_posting
from openpyxl import load_workbook


class WorkflowTests(unittest.TestCase):
    def test_graduation_requirement_is_reviewed(self):
        state = fetch_posting.user_status({'classStanding': 'Freshman', 'expectedGraduation': 'December 2029', 'education': [{'degree': 'Bachelor of Science'}]})
        verdict, reasons = fetch_posting.screen({'role': 'Software Intern', 'description': 'Required: graduating between 2027 and 2028.', 'questions': []}, state)
        self.assertEqual(verdict, 'check')
        self.assertTrue(any('graduation window' in reason for reason in reasons))

    def test_sponsorship_is_reviewed_for_freshman(self):
        state = fetch_posting.user_status({'classStanding': 'Freshman', 'needsSponsorship': 'yes'})
        verdict, reasons = fetch_posting.screen({'role': 'Software Intern', 'description': 'We do not sponsor employment visas.', 'questions': []}, state)
        self.assertEqual(verdict, 'check')
        self.assertTrue(any('sponsorship' in reason for reason in reasons))

    def test_ordinary_posting_remains_ok(self):
        state = fetch_posting.user_status({})
        self.assertEqual(fetch_posting.screen({'role': 'Software Intern', 'description': 'Build Python services with our team.', 'questions': []}, state)[0], 'ok')

    def test_tracker_round_trip_duplicates_and_formula_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'tracker.xlsx'
            def run(*args):
                result = subprocess.run([sys.executable, str(SCRIPTS / 'tracker.py'), args[0], str(path), *args[1:]], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                return json.loads(result.stdout)
            args = ('add', '--set', 'company=Example Labs', '--set', 'role=Software Intern', '--set', 'term=Summer 2027', '--set', 'notes==1+1', '--set', 'status=Needs you')
            run(*args)
            run(*args)
            wb = load_workbook(path)
            ws = wb.active
            self.assertEqual(ws.max_row, 2)
            self.assertEqual(ws['P2'].value, '=1+1')
            self.assertEqual(ws['P2'].data_type, 's')
            run('update', '--id', 'A0001', '--set', 'status=Submitted')
            ws = load_workbook(path).active
            self.assertEqual(ws['H2'].value, 'Submitted')
            self.assertEqual(ws['P2'].value, '=1+1')
            result = run('find', '--company', 'Example Labs')
            self.assertIn('A0001', json.dumps(result))

    def test_shared_scripts_match(self):
        for name in ('tracker.py', 'check_resume.py'):
            self.assertEqual((SCRIPTS / name).read_bytes(), (ROOT / 'internship-tracker' / 'scripts' / name).read_bytes())

    def test_manifest_and_skill_links(self):
        manifest = json.loads((ROOT / 'plugin.json').read_text())
        self.assertEqual(manifest['name'], 'autointernship-chatgpt')
        for name in ('internship-application', 'internship-tracker'):
            self.assertTrue((ROOT / 'skills' / name / 'SKILL.md').is_file())
            self.assertTrue((ROOT / '.agents' / 'skills' / name / 'SKILL.md').is_file())


if __name__ == '__main__':
    unittest.main()
