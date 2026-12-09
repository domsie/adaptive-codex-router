import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from route_policy import route_policy


class PolicyTests(unittest.TestCase):
    def test_fixtures(self):
        cases = json.loads((ROOT / 'evals' / 'cases.json').read_text(encoding='utf-8'))
        self.assertEqual(len(cases), len({case['id'] for case in cases}))
        for case in cases:
            with self.subTest(case=case['id']):
                result = route_policy(case['input'])
                for field, expected in case['expected'].items():
                    self.assertEqual(result[field], expected, field)
                self.assertIn('Advisory only', result['note'])
                self.assertNotEqual(result['completion_gate'], 'COMPLETE')

    def test_quality_floor_invariant(self):
        for risk in ('low', 'medium', 'high', 'critical'):
            for profile in ('AUTO', 'QUALITY', 'ECONOMY', 'DIRECT'):
                base = {'risk': risk, 'profile': profile, 'mandatory_review': True,
                        'delegation_authorized': True, 'delegation_available': True,
                        'reviewer_available': True}
                off = route_policy(base)
                for consumed in (0, 59, 60, 84, 85, 95, 100):
                    with self.subTest(risk=risk, profile=profile, consumed=consumed):
                        on = route_policy({**base, 'limits_enabled': True,
                                           'quota_verified': True, 'used_percent': consumed})
                        self.assertEqual(off['quality_floor'], on['quality_floor'])
                        self.assertEqual(off['review'], on['review'])
                        self.assertEqual(off['completion_gate'], on['completion_gate'])

    def test_invalid_inputs(self):
        for data in ([], {'root_fit': 'false'}, {'independent_units': True},
                     {'profile': 'INVALID'}, {'risk': []}, {'made_up': True},
                     {'limits_enabled': True, 'quota_verified': True, 'used_percent': -1},
                     {'limits_enabled': True, 'quota_verified': True, 'used_percent': 101},
                     {'limits_enabled': True, 'quota_verified': True, 'used_percent': float('nan')}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                route_policy(data)

    def test_disabled_ignores_limit_data(self):
        self.assertEqual(route_policy({}), route_policy({'used_percent': 'untrusted'}))

    def test_cli(self):
        cmd = [sys.executable, str(ROOT / 'scripts' / 'route_policy.py')]
        ok = subprocess.run(cmd, input='{}', text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(ok.stdout)['route'], 'DIRECT')
        bad = subprocess.run(cmd, input='{"profile":"bogus"}', text=True, capture_output=True)
        self.assertEqual(bad.returncode, 2)
        self.assertIn('error', json.loads(bad.stderr))


if __name__ == '__main__':
    unittest.main()
