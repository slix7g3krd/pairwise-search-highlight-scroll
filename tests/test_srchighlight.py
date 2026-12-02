import pytest
import web.srchighlight as mod

CASES = [
    ("shr_chunk_append", (1,)),
    ("shr_offset_merge", (1,)),
    ("shr_count_dedupe", (1,)),
    ("shr_nav_ring", (1,)),
    ("shr_fold_recheck", (1,)),
    ("shr_drop_stale", (1,)),
    ("load_srchighlight", (1,)),
    ("build_srchighlight", (1,)),
    ("render_srchighlight", (1,)),
    ("validate_srchighlight", (1,)),
    ("metrics_srchighlight", (1,)),
    ("audit_srchighlight", (1,)),
    ("fallback_srchighlight", (1,)),
    ("determinism_srchighlight", (1,)),
    ("replay_srchighlight", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
