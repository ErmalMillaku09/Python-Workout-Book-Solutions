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
                timer[stack[-1][0]] = stack[-1][1]
            stack.append([f_id, time])

        if status == 'end':
            stack.pop()
            if stack:
                timer[stack[-1][0]] += time - prev_time + 1

        prev_time = time + 1
    return timer

n = 2
logs = ["0:start:0","1:start:2","1:end:5","0:end:6"]

# prev timer = 2
# timer = {0:2, 1:4}
# stack = [x[0,2], x[1,2]]




# keep stack storing only fuction IDs
# dictionary will keep time elapsed times


def exclusiveTime3(n,logs):
    stack = []
    timer = {}
    prevTime = None

    for i in range(len(logs)):
        new_input = logs[i].split(':')
        fid = int(new_input[0])
        status = new_input[1]
        time = int(new_input[2])

        if fid not in timer:
            timer[fid] = 0

        if status == 'start':

            if stack:
                timer[stack[-1]] += time - prevTime
            stack.append(fid)
            prevTime = time

        if status == 'end':
            timer[fid] += time - prevTime + 1
            stack.pop()
            prevTime = time + 1

    return timer

print(exclusiveTime3(n, logs))