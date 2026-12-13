from observabilityai.store import InMemoryStore

def test_store_add_and_get():
    s = InMemoryStore()
    s.add_point('m', 1, 0.1)
    s.add_point('m', 2, 0.2)
    data = s.get_series('m')
    assert len(data) == 2
    assert data[0] == (1, 0.1)

