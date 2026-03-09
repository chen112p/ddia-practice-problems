Implement a storage engine with put(key, value), get(key)


Step 1 Append only log

Step 2 Read by scanning backwards

Step 3 Add an in-memory index

Step 4 Restart problem - if the program restarts, the index disappears

Step 5 Compaction - After many updates, the log becomes huge

Step 6 extend kv store - delete(key)

