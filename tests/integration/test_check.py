import textwrap

import pytest


@pytest.mark.parametrize('testenv', [{
    'Procfile': textwrap.dedent("""
        foo: python web.py
        bar: ruby worker.rb
        baz: node socket.js
    """)
}], indirect=True)
def test_check(testenv):
    ret, out, err = testenv.run_honcho(['check'])

    assert ret == 0
    assert 'Valid procfile detected' in err
    assert 'foo, bar, baz' in err


@pytest.mark.parametrize('testenv', [{
    'Procfile': 'foo: python web.py\n',
    'Procfile.extra': 'bar: ruby worker.rb\n',
}], indirect=True)
def test_check_multiple_procfiles(testenv):
    ret, out, err = testenv.run_honcho(['-f', 'Procfile', '-f', 'Procfile.extra', 'check'])

    assert ret == 0
    assert 'Valid procfile detected' in err
    assert 'foo, bar' in err
