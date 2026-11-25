import unittest
from unittest.mock import patch
from apfs_snapshot_auditor import APFSSnapshotAuditor

class TestAPFSSnapshotAuditor(unittest.TestCase):
    @patch('subprocess.check_output')
    def test_list_snapshots(self, mock_check_output):
        mock_check_output.return_value = b'com.apple.TimeMachine.2023-01-01-000000\ncom.apple.TimeMachine.2023-01-02-000000'
        auditor = APFSSnapshotAuditor()
        auditor.list_snapshots()
        self.assertEqual(auditor.snapshots, ['com.apple.TimeMachine.2023-01-01-000000', 'com.apple.TimeMachine.2023-01-02-000000'])

    @patch('subprocess.check_output')
    def test_list_clones(self, mock_check_output):
        mock_check_output.return_value = b'Clone of disk1s1\nClone of disk2s1'
        auditor = APFSSnapshotAuditor()
        auditor.list_clones()
        self.assertEqual(auditor.clones, ['Clone of disk1s1', 'Clone of disk2s1'])

    @patch('subprocess.check_output')
    def test_get_snapshot_details(self, mock_check_output):
        mock_check_output.return_value = b'Snapshot details'
        auditor = APFSSnapshotAuditor()
        details = auditor.get_snapshot_details('com.apple.TimeMachine.2023-01-01-000000')
        self.assertEqual(details, 'Snapshot details')

    @patch('subprocess.check_output')
    def test_get_clone_details(self, mock_check_output):
        mock_check_output.return_value = b'Clone details'
        auditor = APFSSnapshotAuditor()
        details = auditor.get_clone_details('Clone of disk1s1')
        self.assertEqual(details, 'Clone details')

    @patch('subprocess.check_output')
    def test_audit(self, mock_check_output):
        mock_check_output.side_effect = [
            b'com.apple.TimeMachine.2023-01-01-000000\ncom.apple.TimeMachine.2023-01-02-000000',
            b'Clone of disk1s1\nClone of disk2s1',
            b'Snapshot details 1',
            b'Snapshot details 2',
            b'Clone details 1',
            b'Clone details 2'
        ]
        auditor = APFSSnapshotAuditor()
        results = auditor.audit()
        expected_results = {
            'snapshots': [
                {'name': 'com.apple.TimeMachine.2023-01-01-000000', 'details': 'Snapshot details 1'},
                {'name': 'com.apple.TimeMachine.2023-01-02-000000', 'details': 'Snapshot details 2'}
            ],
            'clones': [
                {'name': 'Clone of disk1s1', 'details': 'Clone details 1'},
                {'name': 'Clone of disk2s1', 'details': 'Clone details 2'}
            ]
        }
        self.assertEqual(results, expected_results)

    @patch('subprocess.check_output')
    def test_generate_xml_report(self, mock_check_output):
        mock_check_output.side_effect = [
            b'com.apple.TimeMachine.2023-01-01-000000\ncom.apple.TimeMachine.2023-01-02-000000',
            b'Clone of disk1s1\nClone of disk2s1',
            b'Snapshot details 1',
            b'Snapshot details 2',
            b'Clone details 1',
            b'Clone details 2'
        ]
        auditor = APFSSnapshotAuditor()
        results = auditor.audit()
        xml_report = auditor.generate_xml_report(results)
        expected_xml_report = b'<AuditReport><Snapshots><Snapshot><Name>com.apple.TimeMachine.2023-01-01-000000</Name><Details>Snapshot details 1</Details></Snapshot><Snapshot><Name>com.apple.TimeMachine.2023-01-02-000000</Name><Details>Snapshot details 2</Details></Snapshot></Snapshots><Clones><Clone><Name>Clone of disk1s1</Name><Details>Clone details 1</Details></Clone><Clone><Name>Clone of disk2s1</Name><Details>Clone details 2</Details></Clone></Clones></AuditReport>'
        self.assertEqual(xml_report, expected_xml_report.decode('utf-8'))

if __name__ == '__main__':
    unittest.main()