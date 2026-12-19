
import pytest

from chacractl.api.repos import Repo
from chacractl.main import ChacraCtl


class TestRepo(object):

    def test_invalid_repository_operation(self):
        repo = Repo([
            'chacractl',
            'repo',
            'eggs',
            'yo/say/something'
        ])

        with pytest.raises(RuntimeError, match='Invalid repository operation'):
            repo.main()

    def test_invalid_repository_operation_exits_nonzero(self, monkeypatch):
        cli = ChacraCtl(parse=False)

        # Avoid loading real API credentials.
        monkeypatch.setattr(cli, 'api_credentials', lambda: None)

        with pytest.raises(SystemExit) as exc:
            cli.main([
                'chacractl',
                '--log',
                'debug',
                'repo',
                'eggs',
                'yo/say/something'
            ])

        assert exc.value.code == 1
