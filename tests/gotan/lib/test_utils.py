import os

from gotan.lib import utils


def test_dist_file():
    path = utils.dist_file('path', 'to', 'example.txt')
    assert path.endswith('gotan/path/to/example.txt')


class TestReadEnvFile(object):
    def test_read_env(self, data_dir):
        utils.read_env('{"FOO": "BAR"}')

        assert os.getenv('FOO') == 'BAR'

    def test_read_env_empty(self):
        del os.environ['FOO']

        utils.read_env('')
        assert os.getenv('FOO') is None
