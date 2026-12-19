
import pytest

import chacractl
from chacractl.api.binaries import Binary


@pytest.fixture
def binary():
    chacractl.config['url'] = 'https://chacra.ceph.com/'
    return Binary(['chacractl', 'binary', 'delete'])


def test_sanitize_full_url(binary):
    full_url = (
        'https://chacra.ceph.com/binaries/'
        'calamari/1.4.0-rc15/centos/7/x86_64/'
        'calamari-server.rpm'
    )

    assert binary.sanitize_url(full_url) == full_url + '/'


def test_sanitize_relative_path(binary):
    relative_path = (
        'calamari/1.4.0-rc15/centos/7/x86_64/'
        'calamari-server.rpm'
    )

    assert binary.sanitize_url(relative_path) == relative_path + '/'


def test_build_delete_url_from_full_url(binary):
    full_url = (
        'https://chacra.ceph.com/binaries/'
        'calamari/1.4.0-rc15/centos/7/x86_64/'
        'calamari-server.rpm'
    )

    assert binary.build_delete_url(full_url) == full_url + '/'


def test_build_delete_url_from_relative_path(binary):
    relative_path = (
        'calamari/1.4.0-rc15/centos/7/x86_64/'
        'calamari-server.rpm'
    )

    expected = (
        'https://chacra.ceph.com/binaries/'
        'calamari/1.4.0-rc15/centos/7/x86_64/'
        'calamari-server.rpm/'
    )

    assert binary.build_delete_url(relative_path) == expected


def test_build_delete_url_rejects_different_host(binary):
    malicious_url = (
        'https://example.com/binaries/calamari/server.rpm'
    )

    with pytest.raises(ValueError):
        binary.build_delete_url(malicious_url)


def test_build_delete_url_rejects_query_string(binary):
    url = (
        'https://chacra.ceph.com/binaries/'
        'calamari/server.rpm?download=true'
    )

    with pytest.raises(ValueError):
        binary.build_delete_url(url)


def test_build_delete_url_rejects_wrong_endpoint(binary):
    url = 'https://chacra.ceph.com/other/server.rpm'

    with pytest.raises(ValueError):
        binary.build_delete_url(url)


def test_build_delete_url_rejects_relative_path_traversal(binary):
    path = '../admin/server.rpm'

    with pytest.raises(ValueError):
        binary.build_delete_url(path)

def test_main_deletes_full_url(monkeypatch):
    chacractl.config['url'] = 'https://chacra.ceph.com/'

    full_url = (
        'https://chacra.ceph.com/binaries/'
        'calamari/1.4.0-rc15/centos/7/x86_64/'
        'calamari-server.rpm'
    )

    binary = Binary([
        'chacractl', 'binary', 'delete', full_url
    ])

    deleted_urls = []
    monkeypatch.setattr(
        binary, 'delete', deleted_urls.append
    )

    binary.main()

    assert deleted_urls == [full_url + '/']