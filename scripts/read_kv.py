def get(key):
    with open('data/kv.log', 'r') as f:
        for line in reversed(f.readlines()):
            k, v = line.strip().split(':', 1)
            if k == key:
                return v
    return None


print(get('name'))  # Should print 'Bob' since it's the latest value for 'name'