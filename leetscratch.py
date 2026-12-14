import operator
from asyncio.windows_events import NULL
from collections import defaultdict


def exclusiveTime2(n: int, logs: list[str]):
    stack = []
    timer = {}
    prev_time = None
    for i in range(len(logs)):
        new_inp = logs[i].split(':')
        f_id = new_inp[0] = int(new_inp[0])
        time = new_inp[2] = int(new_inp[2])
        status = new_inp[1]

        if f_id not in timer:
            timer[f_id] = 0

        if status == 'start':
            if stack:
                stack[-1][1] += time - prev_time
                timer[stack[-1][0]] = stack[-1][1]
            stack.append([f_id, time])

        if status == 'end':
            timer[f_id] += time - prev_time + 1
            if stack:
                stack[-1][1] = time
        prev_time = time


n = 2
logs = ["0:start:0","1:start:2","1:end:5","0:end:6"]


exclusiveTime2(n,logs)













def exclusiveTime2(n: int, logs: list[str]):
    stack = []
    timer = {}
    prev_time = None
    for i in range(len(logs)):
        new_inp = logs[i].split(':')
        f_id = new_inp[0] = int(new_inp[0])
        time = new_inp[2] = int(new_inp[2])
        status = new_inp[1]


        if status == 'start':
            stack[-1][1] += time - prev_time
            stack.append([f_id,time])





        if status == 'end':
            timer[f_id] += time - prev_time
            if stack:
                stack[-1][1] = time - 1
        prev_time = time









n = 2
logs = ["0:start:0","1:start:2","1:end:5","0:end:6"]


exclusiveTime2(n,logs)









# new_inp[0] = int(new_inp[0])
# new_inp[2] = int(new_inp[2])
# call_stack.append(new_inp)
#
# if new_inp[0] not in timer:
#     timer[new_inp[0]] = new_inp[2]
#
# if new_inp[1] == 'end':
#     timer[new_inp[0]] += new_inp[1]
# current_time = new_inp[2]
# print(timer)