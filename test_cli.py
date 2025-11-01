import unittest
from unittest import mock
import io
from doveadm.cli import DoveAdmCli

class TestDoveAdmCli(unittest.TestCase):
    def setUp(self):
        self.cli = DoveAdmCli()
        self.cli.doveadm = mock.Mock()
        self.cli.doveadm.commands = {'test_command': {'param1': 'string'}}

    def test_default_no_value(self):
        with mock.patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli.default('test_command param1')
            self.assertIn("Syntax error: parameter has no value: param1", mock_stdout.getvalue())

    def test_default_empty_value(self):
        with mock.patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli.default('test_command param1=')
            self.assertIn("Syntax error: parameter has empty value: param1", mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()
