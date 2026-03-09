index = {}
def put(key, value):
    with open('data/kv.log', 'a') as f:
        pos = f.tell()
        f.write(f'{key}:{value}\n')
    
    index[key] = pos


put('name', 'Alice')
put('age', '30')
put("name", "Bob")
put('city', 'New York')
put('age', '31')