import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_upstreams


class UpstreamCheckTest(unittest.TestCase):
    def check(self, head=None, failure=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = {'sources': [{'repository': 'example/provider', 'branch': 'main',
                                  'pinnedCommit': 'original', 'reviewedCommit': 'reviewed'}]}
            (root / 'upstreams.json').write_text(json.dumps(config), encoding='utf-8')
            summary = root / 'summary.md'
            response = io.BytesIO(json.dumps({'sha': head}).encode())
            with patch.dict(os.environ, {'GITHUB_STEP_SUMMARY': str(summary)}), \
                    patch.object(check_upstreams.urllib.request, 'urlopen',
                                 side_effect=failure, return_value=response), \
                    contextlib.redirect_stdout(io.StringIO()) as output:
                code = check_upstreams.main(root)
            report = json.loads((root / 'upstream-report.json').read_text())
            return code, report['results'][0], output.getvalue(), summary.read_text()

    def test_unchanged_is_success_without_warning(self):
        code, result, output, _ = self.check('reviewed')
        self.assertEqual(code, 0)
        self.assertEqual(result['status'], 'unchanged')
        self.assertNotIn('::warning', output)

    def test_drift_warns_and_preserves_unreviewed_comparison(self):
        code, result, output, summary = self.check('new')
        self.assertEqual(code, 0)
        self.assertEqual(result['status'], 'review_required')
        self.assertEqual(result['pinned'], 'original')
        self.assertEqual(result['reviewed'], 'reviewed')
        self.assertTrue(result['compareUrl'].endswith('reviewed...new'))
        self.assertIn('::warning', output)
        self.assertIn('review_required', summary)

    def test_network_failure_still_fails(self):
        code, result, output, summary = self.check(failure=TimeoutError())
        self.assertEqual(code, 1)
        self.assertEqual(result['status'], 'check_failed')
        self.assertNotIn('::warning', output)
        self.assertIn('check_failed', summary)


if __name__ == '__main__':
    unittest.main()
