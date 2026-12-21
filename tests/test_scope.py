from aihuman.policies.scope import ScopePolicy


def test_scope_is_deny_by_default() -> None:
    assert not ScopePolicy().permits_host("example.com")


def test_scope_matches_exact_and_subdomains() -> None:
    policy = ScopePolicy(authorized=True, allowed_hosts=("example.com",))
    assert policy.permits_host("example.com")
    assert policy.permits_host("app.example.com")
    assert not policy.permits_host("notexample.com")
