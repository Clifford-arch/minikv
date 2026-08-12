from store import KVStore


def test_set_then_get():
    store = KVStore()

    store.set("name", "Clifford")

    assert store.get("name") == "Clifford"


def test_get_missing_key():
    store = KVStore()
    
    assert store.get("missing") is None

def test_delete():
    store = KVStore()

    store.set("name", "Clifford")
    store.delete("name")

    assert store.get("name") is None   



def test_overwrite_existing_key():
    store = KVStore()

    store.set("age", 20)
    store.set("age", 25)

    assert store.get("age") == 25