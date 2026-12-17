import io
import json
import unittest
from unittest.mock import patch
from trials import search

class TrialTests(unittest.TestCase):
    @patch('trials.urlopen')
    def test_extract(self, request):
        payload = {'studies': [{'protocolSection': {'identificationModule': {'nctId': 'NCT00000000', 'briefTitle': 'Synthetic test'}, 'statusModule': {'overallStatus': 'RECRUITING'}, 'designModule': {'phases': ['PHASE2']}}}]}
        request.return_value.__enter__.return_value = io.BytesIO(json.dumps(payload).encode())
        row = list(search('lung cancer', 1))[0]
        self.assertEqual(row['nct_id'], 'NCT00000000')
        self.assertEqual(row['phases'], 'PHASE2')
        self.assertEqual(row['status'], 'RECRUITING')
        self.assertIn('lung+cancer', request.call_args.args[0])
    @patch('trials.urlopen')
    def test_empty(self, request):
        request.return_value.__enter__.return_value = io.BytesIO(b'{}')
        self.assertEqual(list(search('cancer')), [])

if __name__ == '__main__':
    unittest.main()
