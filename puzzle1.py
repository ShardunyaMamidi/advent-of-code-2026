from functools import reduce
import math

list_of_ids = []
mapp = {}

while True:
    line = input().strip()
    if not line:
        break
    list_of_ids.append(int(line))

for item_id in list_of_ids:
    mapp[item_id] = mapp.get(item_id, 0) + 1

top_three_ids = sorted(mapp.keys(), key=lambda item: mapp[item], reverse=True)

# answer = math.prod(top_three_ids)
# print(answer)


# part two
last_three_ids = top_three_ids[-3:]

print(last_three_ids)
